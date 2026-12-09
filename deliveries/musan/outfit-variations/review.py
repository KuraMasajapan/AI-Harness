"""Render previews from the exported GLBs with identical studio settings."""

from pathlib import Path
from tempfile import TemporaryDirectory

import bpy
from mathutils import Vector
from PIL import Image, ImageDraw, ImageFont

from build import SOURCE, model_path

PREVIEW = SOURCE.parents[1] / "previews" / "butler-outfit-variations.png"
CARDS = (
    (SOURCE, "Original v12", "Black wool / satin", "#343943"),
    (model_path("midnight-service"), "Midnight Service", "Navy / champagne / silver", "#294B73"),
    (model_path("garden-reception"), "Garden Reception", "Forest green / amber / brass", "#366555"),
    (model_path("ivory-gala"), "Ivory Gala", "Ivory / charcoal / bordeaux", "#852C47"),
)
TILE = (440, 480)


def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def render(path, output):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(path), loglevel=40)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 24
    scene.cycles.use_denoising = True
    scene.render.threads_mode = "FIXED"
    scene.render.threads = 4
    scene.render.resolution_x, scene.render.resolution_y = TILE
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.film_transparent = True
    scene.view_settings.view_transform = "AgX"
    scene.world = bpy.data.worlds.new("Studio fill")
    scene.world.use_nodes = True
    scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.45

    target = (0, 0, 0.50)
    for name, location, energy, size in (
        ("Key", (-2, -3, 4), 300, 3),
        ("Fill", (3, -1, 2), 160, 3),
        ("Rim", (0, 3, 3), 220, 2),
    ):
        light = bpy.data.lights.new(name, "AREA")
        light.energy, light.size = energy, size
        obj = bpy.data.objects.new(name, light)
        scene.collection.objects.link(obj)
        obj.location = location
        aim(obj, target)
    camera = bpy.data.cameras.new("Wardrobe comparison")
    camera.type, camera.ortho_scale = "ORTHO", 1.24
    scene.camera = bpy.data.objects.new(camera.name, camera)
    scene.collection.objects.link(scene.camera)
    scene.camera.location = (0.65, -3, 0.74)
    aim(scene.camera, target)
    scene.render.filepath = str(output)
    bpy.ops.render.render(write_still=True)


def compose(renders):
    width, height = TILE
    margin, gap, top = 28, 12, 110
    page = Image.new("RGB", (2 * margin + 4 * width + 3 * gap, top + height + 100), "#F2EFE9")
    draw = ImageDraw.Draw(page)
    ink = "#20262C"
    draw.text((margin, 21), "MUSAN / BUTLER WARDROBE", font=ImageFont.load_default(34), fill=ink)
    draw.text((margin, 69), "Original v12 and three service uniforms",
              font=ImageFont.load_default(20), fill="#4D545B")
    for index, ((_, title, caption, swatch), render_path) in enumerate(zip(CARDS, renders)):
        x = margin + index * (width + gap)
        draw.rounded_rectangle((x, top, x + width - 1, top + height + 75), 16, fill="#E4E0D9")
        with Image.open(render_path) as avatar:
            page.paste(avatar, (x, top), avatar)
        draw.ellipse((x + 18, top + height + 10, x + 31, top + height + 23), fill=swatch)
        draw.text((x + 43, top + height + 1), title, font=ImageFont.load_default(26), fill=ink)
        draw.text((x + 43, top + height + 34), caption,
                  font=ImageFont.load_default(17), fill="#4D545B")
    page.save(PREVIEW)


def main():
    with TemporaryDirectory() as temp:
        renders = []
        for path, *_ in CARDS:
            output = Path(temp) / f"{path.stem}.png"
            render(path, output)
            renders.append(output)
        compose(renders)
    print(f"Preview: {PREVIEW}")


if __name__ == "__main__":
    main()
