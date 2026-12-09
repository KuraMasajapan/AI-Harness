"""Copy the built room GLB and review renders into the tracked delivery folders."""
import hashlib
import json
import shutil
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
WORK = ROOT / "work"
VIEWS = [
    "wide-room", "musan-scale", "interior", "evening-interior", "floor-clearance",
    "back-wall-detail", "bed-tea-corner", "kitchen-detail", "study-detail", "desk-detail",
    "plant-detail", "lavender-shelf",
]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    (ROOT / "models").mkdir(exist_ok=True)
    (ROOT / "previews").mkdir(exist_ok=True)
    glb = ROOT / "models" / "kitchen-study-props.glb"
    shutil.copyfile(WORK / "kitchen-study-props.glb", glb)
    files = {}
    for view in VIEWS:
        out = ROOT / "previews" / f"{view}.jpg"
        Image.open(WORK / "preview-materials" / f"{view}.png").convert("RGB").save(out, quality=88, optimize=True)
        files[out.relative_to(ROOT).as_posix()] = {"bytes": out.stat().st_size, "sha256": sha(out)}
    build = json.loads((WORK / "build-props.json").read_text())
    verify = json.loads((WORK / "verification-materials.json").read_text())
    assert sha(glb) == build["output_sha256"]
    files["models/kitchen-study-props.glb"] = {"bytes": glb.stat().st_size, "sha256": sha(glb)}
    manifest = {
        "source_room_sha256": build["source_room_sha256"],
        "files": dict(sorted(files.items())),
        "room": {k: build[k] for k in ("meshes", "materials", "images", "external_uris", "prop_triangles",
                                       "lights_preserved")},
        "room_triangles": verify["room_triangles"],
        "furniture_intrusions": verify["furniture_intrusions"],
        "avatar_sha256": verify["avatar_sha256"],
        "avatar_unchanged": verify["avatar_unchanged"],
        "runtime_test": verify["runtime_test"],
    }
    (ROOT / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
