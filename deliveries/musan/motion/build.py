"""Add the v12 motion rig in glTF space without retopologizing the source."""
import argparse
import json
import struct
from math import cos, radians, sin
from pathlib import Path

import numpy as np


MODELS = Path(__file__).resolve().parents[1] / "latest" / "models"
SOURCE = MODELS / "musan-butler-detail-v12.glb"
OUTPUT = MODELS / "musan-butler-motion.glb"
JOINTS = (
    ("Root", (0, 0, 0), None),
    ("Chest", (0, .30, 0), "Root"),
    ("Head", (0, .62, 0), "Chest"),
    ("Arm.L", (.28, .51, .045), "Chest"),
    ("Arm.R", (-.28, .51, .045), "Chest"),
)
HEAD_PARTS = ("Black ear unit port", "Inset silver ear unit",
              "Integral silver microphone boom", "Silver microphone tip", "Small smile")
EYES = ("Black button eye L", "Black button eye R")
TYPES = {5121: "u1", 5126: "<f4"}
WIDTH = {"SCALAR": 1, "VEC3": 3, "VEC4": 4, "MAT4": 16}


class Glb:
    def __init__(self, path):
        data = path.read_bytes()
        magic, version, size, json_size, json_kind = struct.unpack_from("<4sIIII", data)
        if (magic, version, size, json_kind) != (b"glTF", 2, len(data), 0x4E4F534A):
            raise ValueError(f"Expected a glTF 2 binary: {path}")
        end = 20 + json_size
        self.doc = json.loads(data[20:end])
        self.bin = bytearray(data[end + 8:])

    def floats(self, index):
        accessor = self.doc["accessors"][index]
        view = self.doc["bufferViews"][accessor["bufferView"]]
        if accessor["componentType"] != 5126 or "byteStride" in view:
            raise ValueError("Expected packed float geometry in the source GLB")
        offset = view.get("byteOffset", 0) + accessor.get("byteOffset", 0)
        shape = (accessor["count"], WIDTH[accessor["type"]])
        return np.frombuffer(self.bin, "<f4", count=np.prod(shape), offset=offset).reshape(shape).copy()

    def add(self, values, kind, component=5126, *, normalized=False, target=None, bounds=False):
        values = np.asarray(values, dtype=TYPES[component]).reshape(-1, WIDTH[kind])
        self.bin.extend(b"\0" * (-len(self.bin) % 4))
        view = {"buffer": 0, "byteOffset": len(self.bin), "byteLength": values.nbytes}
        if target is not None:
            view["target"] = target
        self.bin.extend(values.tobytes())
        accessor = {"bufferView": len(self.doc["bufferViews"]), "componentType": component,
                    "count": len(values), "type": kind}
        if normalized:
            accessor["normalized"] = True
        if bounds:
            accessor.update(min=values.min(axis=0).tolist(), max=values.max(axis=0).tolist())
        self.doc["bufferViews"].append(view)
        self.doc["accessors"].append(accessor)
        return len(self.doc["accessors"]) - 1

    def write(self, path):
        self.bin.extend(b"\0" * (-len(self.bin) % 4))
        self.doc["buffers"][0]["byteLength"] = len(self.bin)
        raw = json.dumps(self.doc, separators=(",", ":")).encode()
        raw += b" " * (-len(raw) % 4)
        total = 28 + len(raw) + len(self.bin)
        if total > 10_000_000:
            raise ValueError(f"Space budget exceeded: {total:,} bytes")
        with path.open("wb") as stream:
            stream.write(struct.pack("<4sIIII", b"glTF", 2, total, len(raw), 0x4E4F534A))
            stream.write(raw)
            stream.write(struct.pack("<I4s", len(self.bin), b"BIN\0"))
            stream.write(self.bin)
        print(f"Wrote {path.name}: {total:,} bytes")


def smooth(low, high, value):
    t = np.clip((value - low) / (high - low), 0, 1)
    return t * t * (3 - 2 * t)


def skin_weights(positions):
    x, height, _ = positions.T
    head = smooth(.59, .68, height)
    chest = smooth(.17, .54, height)
    arm = (smooth(.22, .35, np.abs(x)) * smooth(.16, .27, height)
           * (1 - smooth(.48, .62, height)))
    remaining = 1 - head - arm
    return np.column_stack(((1 - chest) * remaining, chest * remaining, head,
                            arm * (x > 0), arm * (x < 0)))


def pack_weights(weights):
    joints = np.argsort(-weights, axis=1, kind="stable")[:, :4]
    values = np.take_along_axis(weights, joints, axis=1)
    packed = np.rint(255 * values / values.sum(axis=1, keepdims=True)).astype(np.int16)
    packed[:, 0] += 255 - packed.sum(axis=1)
    return joints, packed


def node(doc, name, translation, parent=None):
    index = len(doc["nodes"])
    doc["nodes"].append({"name": name, "translation": np.asarray(translation).tolist()})
    if parent is not None:
        doc["nodes"][parent].setdefault("children", []).append(index)
    return index


def bind_mesh(glb, item):
    # The small button meshes use local scale and translation; glTF skins use bind space.
    location = np.asarray(item.pop("translation", (0, 0, 0)))
    scale = np.asarray(item.pop("scale", (1, 1, 1)))
    if "rotation" in item or "matrix" in item:
        raise ValueError(f"Unexpected transform on {item['name']}")
    for primitive in glb.doc["meshes"][item["mesh"]]["primitives"]:
        attrs = primitive["attributes"]
        positions = glb.floats(attrs["POSITION"])
        if np.any(location != 0) or np.any(scale != 1):
            positions = positions * scale + location
            normals = glb.floats(attrs["NORMAL"]) / scale
            normals /= np.linalg.norm(normals, axis=1, keepdims=True)
            attrs["POSITION"] = glb.add(positions, "VEC3", target=34962, bounds=True)
            attrs["NORMAL"] = glb.add(normals, "VEC3", target=34962)
            weights = np.broadcast_to(skin_weights(location[None, :]), (len(positions), len(JOINTS)))
        elif item["name"].startswith(("White towel", "Towel ")):
            weights = np.broadcast_to((0, 0, 0, 0, 1), (len(positions), len(JOINTS)))
        else:
            weights = skin_weights(positions)
        joints, weights = pack_weights(weights)
        attrs["JOINTS_0"] = glb.add(joints, "VEC4", 5121, target=34962)
        attrs["WEIGHTS_0"] = glb.add(weights, "VEC4", 5121, normalized=True, target=34962)
    item["skin"] = 0


def action(glb, name, time, channels):
    clip = {"name": name, "samplers": [], "channels": []}
    clock = glb.add(time, "SCALAR", bounds=True)
    for target, path, values in channels:
        output = glb.add(values, "VEC4" if path == "rotation" else "VEC3")
        clip["channels"].append({"sampler": len(clip["samplers"]), "target": {"node": target, "path": path}})
        clip["samplers"].append({"input": clock, "output": output, "interpolation": "LINEAR"})
    glb.doc.setdefault("animations", []).append(clip)


def pitch(degrees, progress):
    return [(sin(radians(degrees * t) / 2), 0, 0, cos(radians(degrees * t) / 2)) for t in progress]


def build(source, output):
    glb = Glb(source)
    doc = glb.doc
    scene = doc["scenes"][doc["scene"]]
    original = scene["nodes"][:]
    names = {doc["nodes"][index]["name"] for index in original}
    if sum(name.startswith("tripo") for name in names) != 1 or not set(HEAD_PARTS + EYES) <= names:
        raise ValueError("Expected the original worn v12 with its Tripo body and face accessories")
    ids, offsets, inverse = {}, {}, []
    for name, position, parent in JOINTS:
        offset = np.asarray(position)
        ids[name] = node(doc, name, offset - offsets.get(parent, 0), ids.get(parent))
        offsets[name] = offset
        mat = np.eye(4)
        mat[3, :3] = -offset
        inverse.append(mat.reshape(16))
    doc["skins"] = [{"name": "Musan", "joints": list(ids.values()), "skeleton": ids["Root"],
                     "inverseBindMatrices": glb.add(inverse, "MAT4")}]
    scene["nodes"] = [ids["Root"]]
    lids = {}
    for index in original:
        item = doc["nodes"][index]
        name = item["name"]
        if name in EYES:
            offset = np.asarray(item.pop("translation")) - offsets["Head"]
            lids[name] = node(doc, "Blink." + name[-1], offset, ids["Head"])
            doc["nodes"][lids[name]]["children"] = [index]
        elif name in HEAD_PARTS:
            item["translation"] = (np.asarray(item.get("translation", (0, 0, 0))) - offsets["Head"]).tolist()
            doc["nodes"][ids["Head"]]["children"].append(index)
        else:
            bind_mesh(glb, item)
            scene["nodes"].append(index)

    time = np.linspace(0, 2.5, 61)
    bow = smooth(.16, 1.0, time) * (1 - smooth(1.30, 2.32, time))
    nod = smooth(.24, 1.06, time) * (1 - smooth(1.22, 2.11, time))
    action(glb, "Bow", time, [(ids["Chest"], "rotation", pitch(30, bow)),
                              (ids["Head"], "rotation", pitch(8, nod))])
    time = np.linspace(0, 4, 49)
    inhale = .5 - .5 * np.cos(2 * np.pi * time / 4)
    action(glb, "Idle_Breath", time, [(ids["Chest"], "scale",
                                      [(1 + .009*t, 1 + .012*t, 1 + .018*t) for t in inhale])])
    time = [0, .11, .145, .175, .25, .33]
    blink = [(1, 1, 1), (1, 1, 1), (.98, .10, 1), (.98, .10, 1), (1, 1, 1), (1, 1, 1)]
    action(glb, "Blink", time, [(lids[name], "scale", blink) for name in EYES])
    glb.write(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    build(args.source, args.output)
