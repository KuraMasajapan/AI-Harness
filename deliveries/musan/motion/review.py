"""Re-import the space GLB and render proof of its actual animation clips."""
import argparse
import os
from pathlib import Path
import subprocess

import bpy
from mathutils import Matrix, Vector
from PIL import Image, ImageDraw, ImageFont

from build import OUTPUT


FPS = 24
CLIP_FPS = 16


def import_asset(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.render.fps = FPS
    bpy.ops.import_scene.gltf(filepath=str(path.resolve()), loglevel=40)
    objects = [obj for obj in bpy.context.scene.objects if obj.animation_data]
    for obj in objects:
        obj.animation_data.action = None
        obj.hide_set(False)
    return objects


def show(objects, clips):
    for obj in objects:
        if obj.type == "ARMATURE":
            for bone in obj.pose.bones:
                bone.matrix_basis = Matrix.Identity(4)
        else:
            obj.scale = (1, 1, 1)
        for track in obj.animation_data.nla_tracks:
            track.mute = track.name not in clips
            if not track.mute:
                strip = track.strips[0]
                duration = strip.action_frame_end - strip.action_frame_start
                start = 1 + FPS * clips[track.name]
                strip.frame_start = start
                strip.frame_end = start + duration
                strip.extrapolation = "HOLD"


def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def studio():
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 10
    scene.cycles.use_denoising = True
    scene.render.threads_mode = "FIXED"
    scene.render.threads = min(os.cpu_count() or 1, 8)
    scene.render.film_transparent = True
    scene.render.image_settings.file_format = "PNG"
    scene.world = bpy.data.worlds.new("Studio")
    scene.world.use_nodes = True
    scene.world.node_tree.nodes["Background"].inputs[1].default_value = .45
    for name, loc, energy, size in (("Key", (-2, -3, 4), 375, 3),
                                    ("Fill", (3, -2, 2), 185, 3),
                                    ("Rim", (0, 2, 3), 250, 2)):
        data = bpy.data.lights.new(name, "AREA")
        data.energy, data.shape, data.size = energy, "DISK", size
        light = bpy.data.objects.new(name, data)
        light.location = loc
        scene.collection.objects.link(light)
        aim(light, (0, 0, .5))
    data = bpy.data.cameras.new("Review")
    camera = bpy.data.objects.new("Review", data)
    scene.collection.objects.link(camera)
    scene.camera = camera
    data.type, data.ortho_scale = "ORTHO", 1.19
    return scene, camera


def frame(scene, seconds, path):
    time = 1 + seconds * FPS
    scene.frame_set(int(time), subframe=time % 1)
    scene.render.filepath = str(path.resolve())
    bpy.ops.render.render(write_still=True)


def caption(path, label, size):
    with Image.open(path) as source:
        art = Image.new("RGBA", (size, size), "#dce4ea")
        art.alpha_composite(source.convert("RGBA"))
    ImageDraw.Draw(art).text((12, 12), label, fill="#172b3b", font=ImageFont.load_default(size=14))
    return art.convert("RGB")


def review(asset, work, output, stills_only=False):
    objects = import_asset(asset)
    scene, camera = studio()
    camera.location = (2.4, -3.2, 1.13)
    aim(camera, (0, -.14, .5))
    scene.render.resolution_x = scene.render.resolution_y = 400
    board = Image.new("RGB", (800, 800), "#dce4ea")
    for i, (label, clips, seconds) in enumerate((
        ("REST", {}, 0), ("BOW / DESCENT", {"Bow": 0}, .55),
        ("BOW / HOLD", {"Bow": 0}, 1.17),
        ("IDLE / INHALE + BLINK", {"Idle_Breath": 0, "Blink": 1.85}, 2.01),
    )):
        path = work / f"pose-{i}.png"
        show(objects, clips)
        frame(scene, seconds, path)
        board.paste(caption(path, label, 400), (400 * (i % 2), 400 * (i // 2)))
    board.save(output / "musan-butler-motion-poses.png", optimize=True)
    if stills_only:
        return

    scene.render.resolution_x = scene.render.resolution_y = 320
    scene.cycles.samples = 6
    raw = work / "raw.png"
    for name, clips, duration, label in (
        ("bow", {"Bow": 0}, 2.5, "BOW"),
        ("idle", {"Idle_Breath": 0, "Blink": 1.85}, 4, "IDLE / BREATH + BLINK"),
    ):
        show(objects, clips)
        for i in range(round(duration * CLIP_FPS)):
            frame(scene, i / CLIP_FPS, raw)
            caption(raw, label, 320).save(work / f"{name}-{i:03}.png")
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error",
        "-framerate", str(CLIP_FPS), "-i", str(work / "bow-%03d.png"),
        "-framerate", str(CLIP_FPS), "-i", str(work / "idle-%03d.png"),
        "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0",
        "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", str(output / "musan-butler-motion.mp4"),
    ], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--asset", type=Path, default=OUTPUT)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--stills-only", action="store_true")
    args = parser.parse_args()
    args.work.mkdir(parents=True, exist_ok=True)
    args.output.mkdir(parents=True, exist_ok=True)
    review(args.asset, args.work, args.output, args.stills_only)
