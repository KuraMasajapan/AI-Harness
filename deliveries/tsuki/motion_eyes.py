"""Fit recessed eyes and embedded catchlights to the canonical motion rig."""
import io
import json
import struct
from math import cos, radians, sin

import numpy as np
from PIL import Image

from build_tsuki import eye_frame
from feathers import smooth

IRIS = "Amber iris proposal"
CATCHLIGHT = "Corneal catchlight only"


def eye_textures():
    coord = (np.arange(384) + .5) / 192 - 1
    x, y = np.meshgrid(coord, coord)
    r, a = np.hypot(x, y), np.arctan2(y, x)
    warp = r + .015 * np.sin(13*a) + .010 * np.sin(29*a)
    iris_ring = smooth(.408, .79, warp)[..., None]
    fibers = (.083 * np.sin(41*a + 16*r + np.sin(21*r))
              + .061 * np.sin(89*a - 19*r + .6*np.sin(9*a))
              + .042 * np.sin(121*a + 31*r))
    relief = .95 + .19*smooth(-.6, .6, y) + fibers + .11*np.exp(-((warp-.59)/.12)**2)
    iris = (np.array([131, 70, 24]) * (1 - iris_ring) +
            np.array([216, 141, 54]) * iris_ring) * relief[..., None]
    rim = smooth(.82, .97, warp)[..., None]
    iris = iris * (1 - rim) + np.array([27, 16, 11]) * rim
    pupil = smooth(.410, .429, np.hypot(x + .009, y + .012))[..., None]
    base = np.array([8, 6, 5]) * (1 - pupil) + iris * pupil
    light_x = x + .235
    light_y = y + .250 + .36 * light_x
    key = np.exp(-((light_x/.126)**4 + (light_y/.078)**2))
    fill = np.exp(-(((x-.235)/.070)**2 + ((y-.184)/.039)**2))
    light = np.clip(key + .46 * fill, 0, 1)
    sheen = (.47 * light)[..., None]
    base = base * (1 - sheen) + np.array([235, 236, 229]) * sheen
    emission = np.repeat((240 * light**.7)[..., None], 3, axis=2)
    for array in (base, emission):
        with io.BytesIO() as buffer:
            Image.fromarray(np.uint8(array.clip(0, 255))).save(buffer, format="PNG", optimize=True)
            yield buffer.getvalue()


def glb_parts(data):
    size, tag = struct.unpack_from("<I4s", data, 12)
    assert tag == b"JSON"
    bin_size, bin_tag = struct.unpack_from("<I4s", data, 20 + size)
    assert bin_tag == b"BIN\0"
    return json.loads(data[20:20 + size]), data[28 + size:28 + size + bin_size]


def align(data, fill=b"\0"):
    return data + fill * (-len(data) % 4)


def glb_chunk(tag, data):
    return struct.pack("<I4s", len(data), tag) + data


def accessor_data(document, binary, index):
    accessor = document["accessors"][index]
    view = document["bufferViews"][accessor["bufferView"]]
    assert accessor["componentType"] == 5126 and accessor["type"] == "VEC3"
    assert "byteStride" not in view
    data = np.frombuffer(binary, dtype="<f4", count=3*accessor["count"],
                         offset=view.get("byteOffset", 0) + accessor.get("byteOffset", 0))
    return data.reshape(-1, 3)


def surface(document, binary, name):
    node, = (node for node in document["nodes"] if node.get("name") == name)
    primitive, = document["meshes"][node["mesh"]]["primitives"]
    attrs = primitive["attributes"]
    assert "TANGENT" not in attrs
    xyz = accessor_data(document, binary, attrs["POSITION"])
    normals = accessor_data(document, binary, attrs["NORMAL"])
    return xyz, normals, document["accessors"][attrs["POSITION"]]


def update_bounds(xyz, accessor):
    accessor["min"], accessor["max"] = xyz.min(axis=0).tolist(), xyz.max(axis=0).tolist()


def rotate(vectors, axis, angle):
    return (vectors*cos(angle) + np.cross(axis, vectors)*sin(angle)
            + ((vectors @ axis)*(1 - cos(angle)))[:, None]*axis)


def recess_eyes(document, binary):
    for sign, suffix in ((1, "L"), (-1, "R")):
        rest, normal, horizontal, _ = eye_frame(sign)
        axis = np.asarray((normal.x, normal.z, -normal.y))
        hinge = np.asarray((horizontal.x, horizontal.z, -horizontal.y))

        xyz, normals, accessor = surface(document, binary, f"Amber eye.{suffix}")
        center_x, center_y, _ = .5 * (xyz.min(axis=0) + xyz.max(axis=0))
        center = np.array([center_x, center_y, -rest.y * center_x / rest.x])
        depth = (xyz - center) @ axis
        depth_scale = .62
        xyz -= ((1 - depth_scale) * depth + .00085)[:, None] * axis
        normals += ((1 / depth_scale - 1) * (normals @ axis))[:, None] * axis
        normals /= np.linalg.norm(normals, axis=1)[:, None]
        update_bounds(xyz, accessor)

        for name in ("Upper lid", "Upper lid edge"):
            xyz, normals, accessor = surface(document, binary, f"{name}.{suffix}")
            xyz[:] = center + rotate(xyz - center, hinge, radians(11))
            normals[:] = rotate(normals, hinge, radians(11))
            update_bounds(xyz, accessor)


def embedded_images(glb):
    document, binary = glb_parts(glb)
    images = {}
    for image in document["images"]:
        view = document["bufferViews"][image["bufferView"]]
        offset = view.get("byteOffset", 0)
        images[image["name"]] = binary[offset:offset + view["byteLength"]]
    return images


def add_texture(document, binary, sampler, name, image):
    view, source, index = (len(document[key]) for key in ("bufferViews", "images", "textures"))
    document["bufferViews"].append({"buffer": 0, "byteOffset": len(binary), "byteLength": len(image)})
    binary.extend(align(image))
    document["images"].append({"name": name, "bufferView": view, "mimeType": "image/png"})
    document["textures"].append({"source": source, "sampler": sampler})
    return {"index": index}


def fit_motion_eyes(glb):
    document, original_bin = glb_parts(glb)
    binary = bytearray(original_bin)
    recess_eyes(document, binary)
    eye, = (mat for mat in document["materials"] if mat["name"].startswith("Amber iris,"))
    pbr = eye["pbrMetallicRoughness"]
    sampler = document["textures"][pbr["baseColorTexture"]["index"]]["sampler"]
    iris, catchlight = eye_textures()
    pbr["baseColorTexture"] = add_texture(document, binary, sampler, IRIS, iris)
    pbr["roughnessFactor"] = .24
    eye["emissiveTexture"] = add_texture(document, binary, sampler, CATCHLIGHT, catchlight)
    eye["emissiveFactor"] = [.73, .74, .72]
    eye["extensions"]["KHR_materials_clearcoat"] = {
        "clearcoatFactor": .32, "clearcoatRoughnessFactor": .17,
    }
    eye["extensions"]["KHR_materials_specular"]["specularFactor"] = .39
    document["buffers"][0]["byteLength"] = len(binary)
    metadata = align(json.dumps(document, separators=(",", ":")).encode(), b" ")
    chunks = glb_chunk(b"JSON", metadata) + glb_chunk(b"BIN\0", binary)
    return struct.pack("<4sII", b"glTF", 2, 12 + len(chunks)) + chunks
