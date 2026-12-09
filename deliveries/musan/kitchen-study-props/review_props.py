"""Render the reimported props GLB with Musan (v12, unchanged) for scale.

Reuses the approved review cameras from kitchen-study-wide/render_review.py and
adds close views of the new props. Offline Cycles evidence, not a Muse/iPhone
runtime test. Requires bpy==4.5.4.
"""
import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = ROOT.parent / "kitchen-study-wide"
sys.path.insert(0, str(BASE))
import bpy  # noqa: E402
import render_review  # noqa: E402
from mathutils import Vector  # noqa: E402

CUSTOM = [
    ("back-wall-detail", (1.0, -2.6, 2.3), (.8, 1.9, .9), 3.3, (1600, 1100)),
    ("musan-scale", (-.6, -3.2, 1.55), (.1, .6, .75), 3.0, (1400, 1100)),
    ("bed-tea-corner", (1.0, -3.4, 2.6), (3.0, -.45, .7), 3.5, (1400, 1100)),
    ("plant-detail", (1.15, 1.0, 1.3), (.1, 1.95, .7), 1.55, (1400, 1100)),
    ("lavender-shelf", (2.9, .3, 1.75), (3.72, 1.42, 1.45), .75, (1200, 1000)),
    ("desk-detail", (-1.6, -2.6, 2.1), (-3.6, -1.1, .85), 1.7, (1400, 1100)),
]
STOCK = ["wide-room", "floor-clearance", "interior", "evening-interior", "kitchen-detail", "study-detail"]

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--view")
    p.add_argument("--quick", action="store_true")
    a, _ = p.parse_known_args()
    work = ROOT / "work"
    render_review.WORK = work
    shutil.copy2(work / "kitchen-study-props.glb", work / "kitchen-study-materials.glb")
    shutil.copy2(ROOT.parent / "latest" / "models" / "musan-butler-detail-v12.glb",
                 work / "musan-butler-detail-v12.glb")
    stock = [v for v in STOCK if not a.view or a.view == v]
    custom = [v for v in CUSTOM if not a.view or a.view == v[0]]
    render_review.review(view=stock[0] if stock else "setup-only", quick=a.quick, materials=True)
    scene = bpy.context.scene
    cam = scene.camera
    out = work / ("draft" if a.quick else "preview-materials")
    views = [(n, None) for n in stock[1:]] + [(c[0], c) for c in custom]
    from render_review import aim  # noqa: E402
    stock_defs = {
        "floor-clearance": ((0, -.01, 13), (0, 0, 0), 9.5, (1600, 1050), "ORTHO"),
        "interior": ((0, -10.5, 3.7), (0, .15, .95), 8.8, (1800, 1100), "PERSP"),
        "evening-interior": ((0, -6.5, 2.3), (0, .6, 1.05), 8.8, (1800, 900), "PERSP"),
        "kitchen-detail": ((-1, -.7, 2.7), (-1.9, 1.6, .9), 2.9, (1400, 1100), "ORTHO"),
        "study-detail": ((0, -4.8, 3.9), (-3.10, -.05, .95), 4.4, (1200, 1100), "ORTHO"),
    }
    for name, c in views:
        if c:
            _, pos, target, span, res = c
            kind = "ORTHO"
        else:
            pos, target, span, res, kind = stock_defs[name]
        cam.location = pos
        aim(cam, target)
        cam.data.type = kind
        cam.data.ortho_scale = span
        cam.data.lens = 24 if name == "evening-interior" else 30
        cam.data.shift_y = -.06 if name == "evening-interior" else 0
        scene.render.resolution_x, scene.render.resolution_y = res
        scene.render.filepath = str(out / (name + ".png"))
        bpy.ops.render.render(write_still=True)
