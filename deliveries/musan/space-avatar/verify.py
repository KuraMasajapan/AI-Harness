"""Verify the shipped static avatar and its delivery manifest."""
import argparse
import hashlib
import json
from pathlib import Path
import struct
from zipfile import ZipFile

import bpy

from build import LATEST, OUTPUT, PILE_COUNT, SOURCE, face_depth, world_vertices
from review import ARCHIVE, FRONT_REFERENCE, PREVIEWS

MANIFEST = LATEST / "manifest.json"


def read_glb(path):
    data = path.read_bytes()
    magic, version, length, chunk_size, kind = struct.unpack_from("<4sIII4s", data)
    assert (magic, version, length, kind) == (b"glTF", 2, len(data), b"JSON")
    return json.loads(data[20:20 + chunk_size])


def find_material(doc, name):
    return next(material for material in doc["materials"] if material["name"] == name)


def primitives(doc, prefix):
    node, = [n for n in doc["nodes"] if n.get("name", "").startswith(prefix)]
    return doc["meshes"][node["mesh"]]["primitives"]


def triangle_count(doc, mesh):
    return sum(doc["accessors"][part["indices"]]["count"] // 3 for part in mesh)


def receipt(path, **fields):
    return {"bytes": path.stat().st_size, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), **fields}


def verify_eye_seating():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(OUTPUT))
    body, = [obj for obj in bpy.context.scene.objects if obj.name.startswith("tripo")]
    for suffix in ("L", "R"):
        eye = bpy.data.objects[f"Black button eye {suffix}"]
        relief = [face_depth(body, x, z) - y for x, y, z in world_vertices(eye)]
        assert .0002 <= min(relief) <= .001 and .003 <= max(relief) <= .005, suffix
        print(f"PASS: eye {suffix} sits {min(relief)*1000:.2f}–{max(relief)*1000:.2f} mm above the face.")


def verify(update):
    old, new = read_glb(SOURCE), read_glb(OUTPUT)
    assert OUTPUT.stat().st_size <= 10_000_000
    assert not new.get("skins") and not new.get("animations")
    assert all("uri" not in entry for key in ("buffers", "images") for entry in new[key])
    body = primitives(new, "tripo")
    original = primitives(old, "tripo")
    assert triangle_count(new, body) == triangle_count(old, original)
    assert all({"POSITION", "NORMAL", "COLOR_0", "TEXCOORD_0"} <= part["attributes"].keys() for part in body)
    rim = primitives(new, "Sealed Tripo face rim")
    assert all({"POSITION", "NORMAL", "COLOR_0"} <= part["attributes"].keys() for part in rim)
    fibres = primitives(new, "Short plush silhouette fibres")
    assert triangle_count(new, fibres) == PILE_COUNT
    wool = find_material(new, "Midnight black wool")
    assert "normalTexture" in wool and "baseColorTexture" in wool["pbrMetallicRoughness"]
    assert all(primitives(new, name) for name in (
        "Fitted wool coat half -1", "Fitted wool coat half +1", "Folded shawl collar",
        "Draped swallowtail -1", "Draped swallowtail +1", "Jacquard vest at back vent",
        "Draped service towel",
    ))
    assert not any(n.get("name", "").startswith(("Bound tail edge", "Collar turned edge"))
                   for n in new["nodes"])
    eyes = find_material(new, "Glossy black round eyes")
    assert eyes["pbrMetallicRoughness"]["roughnessFactor"] < .08
    assert eyes["extensions"]["KHR_materials_clearcoat"]["clearcoatFactor"] >= .75
    assert sum(n.get("name", "").startswith("Black shirt placket button") for n in new["nodes"]) == 2
    assert sum(n.get("name", "").startswith("Waistcoat button") for n in new["nodes"]) == 2
    assert "KHR_materials_sheen" in find_material(new, "Burgundy velvet bow")["extensions"]
    verify_eye_seating()
    placement_path = LATEST / "scene-placement.json"
    placed = json.loads(placement_path.read_text())
    assert LATEST / placed["avatar"]["file"] == OUTPUT
    manifest = json.loads(MANIFEST.read_text())
    previous = manifest["files"]["scene-placement.json"]
    with ZipFile(LATEST.parent / previous["source_zip"]) as source:
        original_placement = json.loads(source.read(previous["source_entry"]))
    assert all(placed["avatar"][key] == original_placement["avatar"][key]
               for key in ("position", "rotation_y_radians", "scale"))
    with ZipFile(ARCHIVE) as archive:
        ref_sha = hashlib.sha256(archive.read("reference/IMG_4914.png")).hexdigest()
    assert ref_sha == "3fd46f8b9114f3d490ea9215f5b58ee1389198d31079f013b84657cfa860a16f"
    assert receipt(FRONT_REFERENCE)["sha256"] == "32111bb542e64635c5cefef133f89d22f1ae04635c6717c1d4ef6c749b803a60"
    fields = {
        "scene-placement.json": receipt(placement_path, **{
            **{key: previous[key] for key in ("source_zip", "source_entry", "source_sha256")},
            "adaptation": "Resolve paths from latest/ and use the refined space avatar at the unchanged transform.",
        }),
        str(OUTPUT.relative_to(LATEST)): receipt(OUTPUT, generated_by="space-avatar/build.py"),
        **{f"previews/space-{name}.jpg": receipt(LATEST / f"previews/space-{name}.jpg",
                                                generated_by="space-avatar/review.py") for name in PREVIEWS},
    }
    if update:
        manifest["files"].update(fields)
        MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    for name, entry in manifest["files"].items():
        assert receipt(LATEST / name) == {key: entry[key] for key in ("bytes", "sha256")}, name
    for name, entry in fields.items():
        assert manifest["files"][name] == entry, name
    print(f"PASS: self-contained static GLB ({OUTPUT.stat().st_size:,} bytes), "
          f"{triangle_count(new, body):,} retained Tripo body triangles, PBR wool, "
          "unchanged placement and verified manifest.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--update-manifest", action="store_true")
    verify(p.parse_args().update_manifest)
