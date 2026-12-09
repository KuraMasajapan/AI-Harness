"""Refine the space avatar in place on the shipped Tripo mesh."""
import argparse
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

from tailoring import tailor

LATEST = Path(__file__).resolve().parents[1] / "latest"
SOURCE = LATEST / "models/musan-butler-detail-v12.glb"
OUTPUT = LATEST / "models/musan-butler-refined.glb"


def smooth(a, b, value):
    t = np.clip((value - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def world_vertices(obj):
    coordinates = np.empty(len(obj.data.vertices) * 3, dtype=np.float32)
    obj.data.vertices.foreach_get("co", coordinates)
    matrix = np.asarray(obj.matrix_world)
    return coordinates.reshape(-1, 3) @ matrix[:3, :3].T + matrix[:3, 3]


def deform(points):
    x, y, z = points.T
    waist = smooth(.07, .23, z) * (1 - smooth(.46, .67, z))
    arm = smooth(.23, .44, abs(x)) * (1 - smooth(.50, .64, z))
    cheek = smooth(.62, .73, z) * (1 - smooth(.85, .94, z)) * (1 - smooth(-.20, -.11, y))
    crown = smooth(.83, 1, z)
    lift = np.where(x < 0, .125, .055)
    rear_bulge = (1 - smooth(.058, .174, abs(x))) * smooth(.065, .25, y) * (
        smooth(.015, .063, z) * (1 - smooth(.155, .252, z))
    )
    foot = (1 - smooth(.04, .145, z)) * smooth(.057, .15, abs(x))
    return np.column_stack((
        x * (.96 - .065 * waist - .085 * arm + .035 * crown + .015 * cheek) - np.sign(x) * foot * .017,
        y * (1 - .23 * waist - .035 * arm - .20 * foot) - .050 * arm * np.where(x < 0, 1, .4) - .127 * rear_bulge,
        z + lift * arm - .018 * cheek + .016 * crown,
    ))


def set_world_vertices(obj, xyz, field=None):
    mesh = obj.data
    if field is not None and mesh.has_custom_normals:
        domain = mesh.normals_domain
        orig = mesh.corner_normals if domain == "CORNER" else mesh.vertex_normals
        if domain != "FACE":
            idx = np.array([loop.vertex_index for loop in mesh.loops]) if domain == "CORNER" else slice(None)
            normals = np.asarray([n.vector[:] for n in orig])
            basis = np.asarray(obj.matrix_world)[:3, :3]
            normal_world = normals @ np.linalg.inv(basis)
            axes = np.eye(3) * .0001
            jac = np.stack([(field(xyz + axis) - field(xyz - axis)) / .0002 for axis in axes], axis=2)
            result = (normal_world[:, None, :] @ np.linalg.inv(jac[idx]))[:, 0] @ basis
            result /= np.maximum(np.linalg.norm(result, axis=1, keepdims=True), 1e-10)
        else:
            result = None
    else:
        result = None
    inverse = np.asarray(obj.matrix_world.inverted())
    transformed = field(xyz) if field is not None else xyz
    mesh.vertices.foreach_set("co", (transformed @ inverse[:3, :3].T + inverse[:3, 3]).astype("f").ravel())
    mesh.update()
    if result is not None:
        if domain == "CORNER":
            mesh.normals_split_custom_set(result.tolist())
        else:
            mesh.normals_split_custom_set_from_vertices(result.tolist())


def shader(material):
    return next(n for n in material.node_tree.nodes if n.type == "BSDF_PRINCIPLED")


def plush(body):
    mesh = body.data
    attr = mesh.color_attributes.active_color
    xyz = world_vertices(body)
    x, y, z = xyz[[loop.vertex_index for loop in mesh.loops]].T
    c = np.empty(len(mesh.loops) * 4, dtype=np.float32)
    attr.data.foreach_get("color", c)
    c = c.reshape(-1, 4)
    skin = np.zeros(len(c), dtype=bool)
    for face in mesh.polygons:
        if face.material_index == 0:
            skin[face.loop_start:face.loop_start + face.loop_total] = True
    blush = .87 * np.exp(-((abs(x) - .126) / .058)**2 - ((z - .723) / .046)**2)
    blush *= 1 - smooth(-.170, -.125, y)
    edge = smooth(.14, .202, abs(x)) + smooth(.855, .91, z) + (1 - smooth(.618, .654, z))
    skin_tone = np.array([1., .75, .445])
    cheek_tone = np.array([1., .285, .19])
    fur_tone = np.array([.88, .545, .268])
    t = np.clip(edge, 0, 1)[:, None] * .42
    colored = skin_tone + blush[:, None] * (cheek_tone - skin_tone)
    c[skin, :3] = (colored * (1 - t) + fur_tone * t)[skin]
    c[~skin, :3] = 1
    attr.data.foreach_set("color", c.ravel())
    for name in ("Cream plush with brushed pile", "Matte cream fibre"):
        material = bpy.data.materials[name]
        node = shader(material)
        node.inputs["Base Color"].default_value = (*fur_tone, 1)
        for mix in (n for n in material.node_tree.nodes if n.type == "MIX"):
            mix.inputs[7].default_value = (*fur_tone, 1)
        node.inputs["Metallic"].default_value = 0
        node.inputs["Sheen Weight"].default_value = .23
        node.inputs["Sheen Tint"].default_value = (.32, .20, .10, 1)
        node.inputs["Sheen Roughness"].default_value = .83


def groom(fibres):
    xyz = world_vertices(fibres)
    groups = xyz.reshape(-1, 10, 3)
    rings = groups[:, :9].reshape(-1, 3, 3, 3)
    centers = rings.mean(axis=2, keepdims=True)
    root = centers[:, :1]
    rng = np.random.default_rng(17)
    lengths = rng.uniform(1.1, 1.54, (len(groups), 1, 1, 1))
    widths = rng.uniform(2.5, 3.8, (len(groups), 1, 1, 1))
    rings[:] = root + (centers - root) * lengths + (rings - centers) * widths
    groups[:, 9] = root[:, 0, 0] + (groups[:, 9] - root[:, 0, 0]) * lengths[:, 0, 0]
    set_world_vertices(fibres, xyz)


def expression(body):
    for side, suffix in [(-1, "L"), (1, "R")]:
        obj = bpy.data.objects[f"Black button eye {suffix}"]
        xyz = world_vertices(obj)
        center = (xyz.max(axis=0) + xyz.min(axis=0)) * .5
        x, z = side * .103, .773
        hit, at, _, _ = body.ray_cast(Vector((x, -1, z)), Vector((0, 1, 0)))
        assert hit
        set_world_vertices(obj, (xyz - center) * [1.12, 1.05, 1.04] + [x, at.y - .006, z])
    obj = bpy.data.objects["Small smile"]
    xyz = world_vertices(obj)
    x, y, z = xyz.T
    t = np.clip(x / .030, -1, 1)
    z = .714 + .014 * t**2 + 1.64 * (z - (.714 + .008 * t**2))
    set_world_vertices(obj, np.column_stack((x * 1.08, y - .004, z)))


def soften_accessories():
    for obj in list(bpy.context.scene.objects):
        if obj.type != "MESH":
            continue
        name = obj.name
        if "gold button" in name or "Gold coat button" in name:
            xyz = world_vertices(obj)
            center = xyz.mean(axis=0)
            set_world_vertices(obj, center + (xyz - center) * 1.33)
        if name.startswith(("Ivory cuff", "Sleeve hem", "Tailored sleeve")):
            if name.startswith("Tailored sleeve"):
                xyz = world_vertices(obj)
                x, y, z = xyz.T
                slope = smooth(.531, .620, z)
                x *= 1 - .33 * slope
                z -= .014 * slope * smooth(.20, .32, abs(x))
                z += .015 * slope * (1 - smooth(.19, .30, abs(x)))
                set_world_vertices(obj, xyz)
                for uv in obj.data.uv_layers.active.data:
                    uv.uv *= 5
            for polygon in obj.data.polygons:
                polygon.use_smooth = True


def build(output):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(SOURCE))
    body, = [obj for obj in bpy.context.scene.objects if obj.name.startswith("tripo")]
    groom(bpy.data.objects["Short plush silhouette fibres"])
    for obj in list(bpy.context.scene.objects):
        if obj.type == "MESH":
            if "towel" in obj.name.lower():
                center = np.array([[-.367, -.166, .35]])
                offset = deform(center)[0] - center[0]
                set_world_vertices(obj, world_vertices(obj) + offset)
            else:
                set_world_vertices(obj, world_vertices(obj), deform)
    plush(body)
    expression(body)
    soften_accessories()
    tailor(world_vertices, set_world_vertices, shader)
    output.parent.mkdir(exist_ok=True)
    bpy.ops.export_scene.gltf(filepath=str(output), export_format="GLB", export_apply=True,
                              export_vertex_color="ACTIVE", export_all_vertex_colors=False)
    print(f"{output.name}: {output.stat().st_size:,} bytes")
    assert output.stat().st_size <= 10_000_000, "Space GLB exceeds 10 MB"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    build(parser.parse_args().output)
