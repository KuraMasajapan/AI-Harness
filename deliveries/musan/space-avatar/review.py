"""Render both exported GLBs with identical cameras and make review sheets."""
import argparse
import json
from pathlib import Path
from zipfile import ZipFile

import bpy
import numpy as np
from mathutils import Vector
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from build import LATEST, OUTPUT, SOURCE

ARCHIVE = LATEST.parent / "butler-outfit/Musan_Butler_Outfit_Refined_2026-11-28.zip"
FRONT_REFERENCE = Path(__file__).resolve().parent / "reference/IMG_4941.webp"
VIEWS = ("Front", "Side", "Back")
REFERENCE = ((30, 117, 326, 495), (339, 117, 542, 495), (548, 117, 807, 495))
PAPER, INK = "#f7f4ee", "#302b25"
PREVIEWS = ("turnaround", "before-after", "silhouette", "face", "fabric", "side-contour", "face-landmarks")
FACE_ANGLES = ("Face three-quarter", "Face side")

# Search windows are annotated in native reference and orthographic-render pixels.
FACE_WINDOWS = {
    "reference": {
        "eyes": ((608, 379, 681, 467), (927, 379, 995, 467)),
        "mouth": (748, 467, 858, 525),
        "cheeks": ((571, 443, 690, 547), (922, 443, 1051, 547)),
        "side_eye": (366, 191, 384, 211), "side_cheek": (356, 208, 389, 239),
    },
    "render": {
        "eyes": ((240, 139, 285, 196), (352, 139, 398, 196)),
        "mouth": (291, 174, 349, 230),
        "cheeks": ((219, 160, 284, 221), (351, 160, 421, 221)),
        "side_eye": (181, 130, 225, 193), "side_cheek": (184, 164, 228, 225),
    },
}


def render(path, destination, samples, views=None):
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
        (FACE_ANGLES[0], (-2.03, -2.24, .87), (0, -.085, .80), .54, 740),
        (FACE_ANGLES[1], (3, 0, .80), (0, -.06, .80), .51, 740),
        ("Fabric", (1.15, 3, 1.08), (.04, .19, .44), .54, 760),
    ]:
        if views is not None and name not in views:
            continue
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


def grid_sheet(title, note, original, refined, output, alternate_front=None):
    canvas = Image.new("RGB", (1500, 1050), PAPER)
    draw = banner(canvas, title, note)
    for i, view in enumerate(VIEWS):
        x = 250 + i * 500
        draw.text((x, 128), view, anchor="mt", font=font(24, True), fill=INK)
        put(canvas, original[i], (x, 376), (438, 405))
        put(canvas, refined[i], (x, 815), (438, 424))
    if alternate_front is not None:
        put(canvas, alternate_front, (442, 511), (106, 134))
        draw.text((442, 583), "IMG_4914", anchor="mt", font=font(13), fill=INK)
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


def detail(ref, before, after, output, subject, crop, angles=()):
    canvas = Image.new("RGB", (1500, 1190 if angles else 610), PAPER)
    note = "IMG_4941 front  /  v12 GLB  /  refined GLB" if angles else "IMG_4914 crop  /  v12 GLB  /  refined GLB"
    draw = banner(canvas, f"Musan | {subject}", note)
    for i, (img, label) in enumerate(zip((ref.crop(crop), before, after), ("Reference", "Before", "Refined"))):
        x = 250 + i * 500
        draw.text((x, 127), label, anchor="mt", font=font(23, True), fill=INK)
        put(canvas, img, (x, 378), (456, 437))
    for i, (img, label) in enumerate(zip(angles, ("Refined · three-quarter", "Refined · side"))):
        x = 375 + i * 750
        draw.text((x, 630), label, anchor="mt", font=font(23, True), fill=INK)
        put(canvas, img, (x, 912), (510, 510))
    canvas.save(output, quality=96, subsampling=0)


def mask_iou(a, b, width=480):
    masks = []
    for mask in (a, b):
        cell = Image.new("L", (width, mask.height))
        cell.paste(mask, ((width - mask.width) // 2, 0))
        masks.append(np.asarray(cell) != 0)
    a, b = masks
    return float((a & b).sum() / (a | b).sum())


def side_contour(reference, merged, refined, output):
    canvas = Image.new("RGB", (1120, 550), PAPER)
    draw = banner(canvas, "Musan | Side contour fit", "Same height and ground  /  magenta: IMG_4914  /  teal: exported GLB")
    for i, (label, actual) in enumerate((("Merged PR #21", merged), ("Refined", refined))):
        x = (i * 2 + 1) * 280
        draw.text((x, 124), label, anchor="mt", font=font(24, True), fill=INK)
        masks = []
        for img, original in ((reference, True), (actual, False)):
            alpha = silhouette(img, original)
            cell = Image.new("L", (355, 365))
            cell.paste(alpha, ((355 - alpha.width) // 2, 0))
            masks.append(cell)
        left = x - 177
        for mask, fill in zip(masks, ("#f3e3e9", "#dfebe8")):
            canvas.paste(fill, (left, 158, left + 355, 523), mask)
        for mask, stroke in zip(masks, ("#a93268", "#137b72")):
            edge = np.asarray(mask) > np.asarray(mask.filter(ImageFilter.MinFilter(3)))
            canvas.paste(stroke, (left, 158, left + 355, 523), Image.fromarray(edge))
        score = mask_iou(silhouette(reference, True), silhouette(actual))
        draw.text((x, 530), f"IoU {score:.4f}", anchor="mt", font=font(16), fill=INK)
    canvas.save(output, quality=96, subsampling=0)


def landmark(img, box, cheek=False):
    rgb = np.asarray(img.convert("RGB").crop(box), dtype=float)
    if cheek:
        red, green, blue = rgb.transpose(2, 0, 1)
        pink = red - green - .42 * (green - blue)
        weights = np.maximum(0., pink - np.percentile(pink, 72)) * (red > 110)
    else:
        weights = rgb.max(axis=2) < 82
    if img.mode == "RGBA":
        weights = weights * (np.asarray(img.getchannel("A").crop(box)) > 220)
    y, x = np.where(weights > 0)
    return (box[0] + float(np.average(x, weights=weights[y, x])),
            box[1] + float(np.average(y, weights=weights[y, x])), int(np.ptp(x) + 1))


def face_landmarks(reference, merged, refined, output):
    canvas = Image.new("RGB", (1500, 940), PAPER)
    draw = banner(canvas, "Musan | Face landmarks", "Black-pixel centroids and weighted cheek colour; percentages of each view’s head width")
    measurements = {}
    for i, (label, (front, side), crops) in enumerate(zip(
            ("IMG_4941 front / IMG_4914 side", "Merged PR #21", "Refined"), (reference, merged, refined),
            (((377, 76, 1220, 686), (350, 117, 524, 261)), ((170, 34, 470, 260), (179, 34, 458, 257)),
             ((170, 33, 470, 260), (180, 33, 447, 257))))):
        windows = FACE_WINDOWS["reference" if i == 0 else "render"]
        eyes = [landmark(front, box) for box in windows["eyes"]]
        mouth = landmark(front, windows["mouth"])
        cheeks = [landmark(front, box, cheek=True) for box in windows["cheeks"]]
        side_eye = landmark(side, windows["side_eye"])
        side_cheek = landmark(side, windows["side_cheek"], cheek=True)
        fw, sw = [r - l for l, _, r, _ in crops]
        top, side_top = crops[0][1], crops[1][1]
        values = {
            "eye_spread": (eyes[1][0] - eyes[0][0]) / fw,
            "eye_y": (np.mean([p[1] for p in eyes]) - top) / fw,
            "eye_width": np.mean([p[2] for p in eyes]) / fw,
            "mouth_y": (mouth[1] - top) / fw,
            "mouth_width": mouth[2] / fw,
            "cheek_spread": (cheeks[1][0] - cheeks[0][0]) / fw,
            "cheek_y": (np.mean([p[1] for p in cheeks]) - top) / fw,
            "side_eye_x": (side_eye[0] - crops[1][0]) / sw, "side_eye_y": (side_eye[1] - side_top) / sw,
            "side_cheek_x": (side_cheek[0] - crops[1][0]) / sw, "side_cheek_y": (side_cheek[1] - side_top) / sw,
        }
        measurements[label] = {k: round(float(v) * 100, 2) for k, v in values.items()}
        x0 = i * 500 + 250
        draw.text((x0, 125), label, anchor="mt", font=font(23, True), fill=INK)
        for img, box, markers, cy in ((front, crops[0], eyes + [mouth] + cheeks, 320),
                                       (side, crops[1], [side_eye, side_cheek], 608)):
            crop = img.crop(box)
            scale = min(385 / crop.width, 248 / crop.height)
            put(canvas, crop, (x0, cy), (385, 248))
            for j, (x, y, _) in enumerate(markers):
                px = x0 + (x - (box[0] + box[2]) / 2) * scale
                py = cy + (y - (box[1] + box[3]) / 2) * scale
                color = ("#e05d88" if j >= len(markers) - (2 if img is front else 1)
                         else "#22bdb6")
                draw.ellipse((px - 6, py - 6, px + 6, py + 6), outline=color, width=3)
        m = measurements[label]
        lines = (
            f"Eyes: spread {m['eye_spread']:.1f} · height {m['eye_y']:.1f} · width {m['eye_width']:.1f}",
            f"Mouth: height {m['mouth_y']:.1f} · width {m['mouth_width']:.1f}",
            f"Cheeks: spread {m['cheek_spread']:.1f} · height {m['cheek_y']:.1f}",
            f"Side eye x/y: {m['side_eye_x']:.1f} / {m['side_eye_y']:.1f}",
            f"Side cheek x/y: {m['side_cheek_x']:.1f} / {m['side_cheek_y']:.1f}",
        )
        for j, line in enumerate(lines):
            draw.text((x0, 770 + 29 * j), line, anchor="mt", font=font(17), fill=INK)
    canvas.save(output, quality=96, subsampling=0)
    print("Face landmarks (% head width):", json.dumps(measurements))


def review(work, output, refined, samples, reuse_base, merged):
    for name, model in [("before", SOURCE), ("after", refined)]:
        folder = work / name
        folder.mkdir(parents=True, exist_ok=True)
        if name != "before" or not reuse_base:
            views = (*VIEWS, "Face", "Fabric")
            render(model, folder, samples, views + FACE_ANGLES if name == "after" else views)
    with ZipFile(ARCHIVE) as archive, archive.open("reference/IMG_4914.png") as f:
        ref = Image.open(f).convert("RGB")
    assert ref.size == (1122, 1402)
    front = Image.open(FRONT_REFERENCE).convert("RGB")
    assert front.size == (1600, 1600)
    original = [front, *(ref.crop(box) for box in REFERENCE[1:])]
    baseline, after = ([Image.open(work / name / f"{view}.png") for view in VIEWS]
                       for name in ("before", "after"))
    output.mkdir(parents=True, exist_ok=True)
    grid_sheet("Musan | Original turnaround and refined GLB",
               "Top: IMG_4941 front and IMG_4914 side/back  /  Bottom: exported GLB",
               original, after, output / "space-turnaround.jpg", alternate_front=ref.crop(REFERENCE[0]))
    grid_sheet("Musan | Before and after", "Top: v12  /  Bottom: refinement  /  Same cameras and lighting",
               baseline, after, output / "space-before-after.jpg")
    scores = overlay(original, baseline, after, output / "space-silhouette.jpg")
    for view, title, photo, crop in [("Face", "Face and cream plush", front, (355, 70, 1240, 685)),
                                      ("Fabric", "Woven wool and folded collar", ref, (545, 255, 790, 448))]:
        angles = [Image.open(work / "after" / f"{angle}.png") for angle in FACE_ANGLES] if view == "Face" else ()
        detail(photo, Image.open(work / "before" / f"{view}.png"), Image.open(work / "after" / f"{view}.png"),
               output / f"space-{view.lower()}.jpg", title, crop, angles)
    print("Rough silhouette IoU (height aligned, includes accessories):", json.dumps(scores))
    if merged:
        folder = work / "merged"
        folder.mkdir(exist_ok=True)
        render(merged, folder, samples, VIEWS)
        previous = [Image.open(folder / f"{view}.png") for view in VIEWS]
        print("Merged PR #21 silhouette IoU:", json.dumps({
            view: round(mask_iou(silhouette(ref, True), silhouette(actual)), 4)
            for view, ref, actual in zip(VIEWS, original, previous)
        }))
        side_contour(original[1], previous[1], after[1], output / "space-side-contour.jpg")
        face_landmarks((front, ref), previous[:2], after[:2], output / "space-face-landmarks.jpg")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--work", required=True, type=Path)
    p.add_argument("--output", type=Path, default=LATEST / "previews")
    p.add_argument("--model", type=Path, default=OUTPUT)
    p.add_argument("--samples", type=int, default=32)
    p.add_argument("--reuse-base", action="store_true")
    p.add_argument("--merged", type=Path, help="Merged PR #21 GLB for the contour and landmark sheets")
    a = p.parse_args()
    review(a.work, a.output, a.model, a.samples, a.reuse_base, a.merged)
