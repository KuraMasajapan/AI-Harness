"""Export new garment palettes without re-encoding the canonical v12 geometry."""

from copy import deepcopy
import json
from pathlib import Path
import struct

MODELS = Path(__file__).resolve().parents[1] / "latest" / "models"
SOURCE = MODELS / "musan-butler-detail-v12.glb"
MAX_BYTES = 10_000_000

PALETTES = {
    "midnight-service": {
        "Coat wool": "294B73",
        "Tailoring seams": "213952",
        "Satin lapels": "172C47",
        "Satin bow": "D7BF94",
        "Uniform buttons": "CCD8E6",
    },
    "garden-reception": {
        "Coat wool": "366555",
        "Tailoring seams": "284D42",
        "Satin lapels": "1E3B34",
        "Satin bow": "E6A94D",
        "Uniform buttons": "D4AA63",
    },
    "ivory-gala": {
        "Coat wool": "E0D1B7",
        "Tailoring seams": "BCAD96",
        "Satin lapels": "30343B",
        "Satin bow": "852C47",
        "Uniform buttons": "B88D54",
    },
}

BY_MATERIAL = {
    "Midnight black wool": "Coat wool",
    "Black tailoring seams": "Tailoring seams",
    "Black satin lapels and bow": "Satin lapels",
    "Brushed warm gold buttons": "Uniform buttons",
}


def model_path(slug):
    return MODELS / f"musan-butler-{slug}.glb"


def read_glb(path):
    raw = path.read_bytes()
    signature, version, length, json_size, json_tag = struct.unpack_from("<4sIII4s", raw)
    if (signature, version, length, json_tag) != (b"glTF", 2, len(raw), b"JSON"):
        raise ValueError(f"Invalid GLB header: {path}")
    end = 20 + json_size
    bin_size, bin_tag = struct.unpack_from("<I4s", raw, end)
    if bin_tag != b"BIN\0" or end + 8 + bin_size != length:
        raise ValueError(f"Invalid GLB BIN chunk: {path}")
    return json.loads(raw[20:end]), raw[end:]


def write_glb(path, document, binary):
    payload = json.dumps(document, ensure_ascii=False, separators=(",", ":")).encode()
    payload += b" " * (-len(payload) % 4)
    size = 20 + len(payload) + len(binary)
    if size > MAX_BYTES:
        raise ValueError(f"{path.name} exceeds {MAX_BYTES:,} bytes")
    path.write_bytes(struct.pack("<4sIII4s", b"glTF", 2, size, len(payload), b"JSON") + payload + binary)


def linear_rgba(hex_color):
    srgb = [channel / 255 for channel in bytes.fromhex(hex_color)]
    return [(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4) for c in srgb] + [1]


def recolor(source, slug, palette):
    document = deepcopy(source)
    materials = document["materials"]
    replaced = {}
    for node in document["nodes"]:
        for primitive in document["meshes"][node["mesh"]]["primitives"]:
            original = materials[primitive["material"]]
            part = BY_MATERIAL.get(original["name"])
            if node["name"].startswith(("Pinched satin bow wing", "Wrapped satin knot")):
                part = "Satin bow"
            if part is None:
                continue
            key = (primitive["material"], part)
            if key not in replaced:
                material = deepcopy(original)
                material["name"] = f"{slug}: {part}"
                material["pbrMetallicRoughness"]["baseColorFactor"] = linear_rgba(palette[part])
                replaced[key] = len(materials)
                materials.append(material)
            primitive["material"] = replaced[key]
    # v12's towel and hem primitives have no UVs; their normal maps point to texCoord -1.
    for material in materials:
        if material.get("normalTexture", {}).get("texCoord") == -1:
            del material["normalTexture"]
    return document


def main():
    source, binary = read_glb(SOURCE)
    for slug, palette in PALETTES.items():
        path = model_path(slug)
        write_glb(path, recolor(source, slug, palette), binary)
        print(f"{path.name}: {path.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
