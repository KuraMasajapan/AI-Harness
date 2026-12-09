"""Render both exported GLBs with identical cameras and make review sheets."""
import argparse
import json
from pathlib import Path
from zipfile import ZipFile

import bpy
import numpy as np
from mathutils import Vector
from PIL import Image, ImageDraw, ImageFont

from build import LATEST, OUTPUT, SOURCE

ARCHIVE = LATEST.parent / "butler-outfit/Musan_Butler_Outfit_Refined_2026-11-28.zip"
VIEWS = ("Front", "Side", "Back")
REFERENCE = ((30, 117, 326, 495), (339, 117, 542, 495), (548, 117, 807, 495))
PAPER, INK = "#f7f4ee", "#302b25"


def render(path, destination, samples):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(path))
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.render.threads_mode = "FIXED"
    scene.render.threads = 4
    scene.render.film_transparent = True
    scene.render.resolution_percentage = 100
    scene.world = bpy.data.worlds.new("Neutral studio")
    scene.world.use_nodes = True
    scene.world.node_tree.nodes["Background"].inputs[1].default_value = .45
    scene.view_settings.view_transform = "AgX"
    target = Vector((0, 0, .5))
    for name, position, power, size in [
        ("Key", (-2, -3, 4), 300, 3), ("Fill", (3, -1, 2), 150, 3), ("Rim", (0, 3, 3), 220, 2)
    ]:
        data = bpy.data.lights.new(name, "AREA")
        data.energy, data.shape, data.size = power, "DISK", size
        obj = bpy.data.objects.new(name, data)
        scene.collection.objects.link(obj)
        obj.location = position
        obj.rotation_euler = (target - obj.location).to_track_quat("-Z", "Y").to_euler()
    data = bpy.data.cameras.new("Orthographic")
    cam = bpy.data.objects.new("Orthographic", data)
    scene.collection.objects.link(cam)
    scene.camera, data.type = cam, "ORTHO"
    for name, location, aim, scale, size in [
        ("Front", (0, -3, .51), (0, 0, .51), 1.15, 640),
        ("Side", (3, 0, .51), (0, 0, .51), 1.15, 640),
        ("Back", (0, 3, .51), (0, 0, .51), 1.15, 640),
        ("Face", (.23, -3, .78), (0, -.07, .788), .51, 680),
        ("Fabric", (1.15, 3, 1.08), (.04, .19, .44), .54, 760),
    ]:
        cam.location, data.ortho_scale = location, scale
        cam.rotation_euler = (Vector(aim) - cam.location).to_track_quat("-Z", "Y").to_euler()
        scene.render.resolution_x = scene.render.resolution_y = size
        scene.render.filepath = str(destination / f"{name}.png")
        bpy.ops.render.render(write_still=True)


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)


def banner(canvas, title, note):
    draw = ImageDraw.Draw(canvas)
    draw.text((30, 24), title, font=font(35, True), fill=INK)
    draw.text((30, 76), note, font=font(22), fill=INK)
    return draw


def put(canvas, img, center, size):
    img = img.convert("RGBA")
    scale = min(size[0] / img.width, size[1] / img.height)
    img = img.resize((round(img.width * scale), round(img.height * scale)), Image.Resampling.LANCZOS)
    canvas.paste(img, (center[0] - img.width // 2, center[1] - img.height // 2), img)


def grid_sheet(title, note, original, refined, output):
    canvas = Image.new("RGB", (1500, 1050), PAPER)
    draw = banner(canvas, title, note)
    for i, view in enumerate(VIEWS):
        x = 250 + i * 500
        draw.text((x, 128), view, anchor="mt", font=font(24, True), fill=INK)
        put(canvas, original[i], (x, 376), (438, 405))
        put(canvas, refined[i], (x, 815), (438, 424))
    canvas.save(output, quality=95, subsampling=0)


def silhouette(img, reference=False):
    if reference:
        rgb = np.asarray(img.convert("RGB"), dtype=float)
        mask = (rgb[:, :, 0] - rgb[:, :, 2] > 25) | (rgb[:, :, :3].mean(axis=2) < 160)
        for row_index, row in enumerate(rgb):
            solid = np.flatnonzero(mask[row_index])
            if solid.size > 1:
                # Include pale shirt, towel and reflective headset enclosed by the outline.
                left, right = solid[0], solid[-1]
                span = row[left:right + 1]
                near_white = np.min(span, axis=1) >= 234
                mask[row_index, left:right + 1] |= ~near_white
    else:
        mask = np.asarray(img.convert("RGBA"))[:, :, 3] > 80
    alpha = Image.fromarray(np.uint8(mask) * 255)
    alpha = alpha.crop(alpha.getbbox())
    return alpha.resize((round(alpha.width / alpha.height * 365), 365), Image.Resampling.NEAREST)


def overlay(reference, baseline, refined, output):
    canvas = Image.new("RGB", (1500, 970), PAPER)
    draw = banner(canvas, "Musan | Silhouette overlays",
                  "Aligned by height and ground  /  green: overlap  /  blue: reference only  /  terracotta: GLB only")
    result = {}
    for i, view in enumerate(VIEWS):
        entry = result[view] = {}
        for row, (label, actual) in enumerate((("Before", baseline), ("Refined", refined))):
            x, y = 250 + i * 500, 125 + row * 428
            draw.text((x, y), f"{view} · {label}", anchor="mt", font=font(22, True), fill=INK)
            masks = []
            for img, is_ref in [(reference[i], True), (actual[i], False)]:
                cell = Image.new("L", (480, 365))
                alpha = silhouette(img, reference=is_ref)
                cell.paste(alpha, ((480 - alpha.width) // 2, 0))
                masks.append(np.asarray(cell) != 0)
            a, b = masks
            img = np.empty((365, 480, 3), dtype=np.uint8)
            img[:] = (247, 244, 238)
            img[a & ~b] = (56, 125, 172)
            img[b & ~a] = (194, 101, 66)
            img[a & b] = (92, 142, 108)
            canvas.paste(Image.fromarray(img), (x - 240, y + 36))
            entry[label.lower()] = round(float((a & b).sum() / (a | b).sum()), 4)
    canvas.save(output, quality=95, subsampling=0)
    return result


def detail(ref, before, after, output, subject, crop):
    canvas = Image.new("RGB", (1500, 610), PAPER)
    draw = banner(canvas, f"Musan | {subject}", "Original turnaround crop  /  v12 GLB  /  refined GLB")
    for i, (img, label) in enumerate(zip((ref.crop(crop), before, after), ("Reference", "Before", "Refined"))):
        x = 250 + i * 500
        draw.text((x, 127), label, anchor="mt", font=font(23, True), fill=INK)
        put(canvas, img, (x, 378), (456, 437))
    canvas.save(output, quality=96, subsampling=0)


def review(work, output, refined, samples, reuse_base):
    for name, model in [("before", SOURCE), ("after", refined)]:
        folder = work / name
        folder.mkdir(parents=True, exist_ok=True)
        if name != "before" or not reuse_base:
            render(model, folder, samples)
    with ZipFile(ARCHIVE) as archive, archive.open("reference/IMG_4914.png") as f:
        ref = Image.open(f).convert("RGB")
    assert ref.size == (1122, 1402)
    original = [ref.crop(box) for box in REFERENCE]
    baseline, after = ([Image.open(work / name / f"{view}.png") for view in VIEWS]
                       for name in ("before", "after"))
    output.mkdir(parents=True, exist_ok=True)
    grid_sheet("Musan | Original turnaround and refined GLB",
               "Top: supplied turnaround  /  Bottom: exported GLB under neutral studio lights",
               original, after, output / "space-turnaround.jpg")
    grid_sheet("Musan | Before and after", "Top: v12  /  Bottom: refinement  /  Same cameras and lighting",
               baseline, after, output / "space-before-after.jpg")
    scores = overlay(original, baseline, after, output / "space-silhouette.jpg")
    for view, title, crop in [("Face", "Face and cream plush", (65, 117, 293, 291)),
                               ("Fabric", "Woven wool and folded collar", (545, 255, 790, 448))]:
        detail(ref, Image.open(work / "before" / f"{view}.png"), Image.open(work / "after" / f"{view}.png"),
               output / f"space-{view.lower()}.jpg", title, crop)
    print("Rough silhouette IoU (height aligned, includes accessories):", json.dumps(scores))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--work", required=True, type=Path)
    p.add_argument("--output", type=Path, default=LATEST / "previews")
    p.add_argument("--model", type=Path, default=OUTPUT)
    p.add_argument("--samples", type=int, default=32)
    p.add_argument("--reuse-base", action="store_true")
    a = p.parse_args()
    review(a.work, a.output, a.model, a.samples, a.reuse_base)
