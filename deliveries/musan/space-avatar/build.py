"""Refine the space avatar in place on the shipped Tripo mesh."""
import argparse
from pathlib import Path

import bpy
import bmesh
import numpy as np
from mathutils import Vector
from mathutils.kdtree import KDTree

from tailoring import tailor

LATEST = Path(__file__).resolve().parents[1] / "latest"
SOURCE = LATEST / "models/musan-butler-detail-v12.glb"
OUTPUT = LATEST / "models/musan-butler-refined.glb"
PILE_COUNT = 58_000
PROFILE_Z = (0, .07, .15, .23, .32, .44, .55, .64, .74, .84, .94, 1.02)
PROFILE_FRONT = (0, -.001, -.033, -.041, .026, -.009, .020, .031, .010, .003, 0, 0)
PROFILE_BACK = (.002, .003, .006, -.016, -.047, -.059, -.060, -.050, -.033, -.020, -.006, 0)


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
    lower_body = (1 - smooth(.233, .37, z)) * (1 - smooth(.258, .335, abs(x)))
    rear = .87 * lower_body
    front = .52 * lower_body
    foot = (1 - smooth(.045, .137, z)) * smooth(.06, .225, abs(x))
    head = smooth(.60, .81, z) * (1 - smooth(.94, 1.04, z))
    inseam = (1 - smooth(.036, .105, abs(x))) * smooth(.068, .128, z) * (1 - smooth(.132, .234, z))
    crown_round = smooth(.76, .92, z) * (1 - smooth(.92, 1.10, z))
    jowl = smooth(.61, .67, z) * (1 - smooth(.68, .83, z))
    forward = np.maximum(0, -.106 - y)
    rump = (1 - smooth(.042, .110, abs(x))) * smooth(.078, .111, z) * (1 - smooth(.196, .286, z))
    aft = np.maximum(0, y - (.088 - .105 * rump))
    y = y + front * (forward - .075 * np.tanh(forward / .075)) - rear * (aft - .052 * np.tanh(aft / .052))
    return np.column_stack((
        x * (.96 - .065 * waist - .085 * arm + .038 * crown + .015 * cheek - .031 * jowl - .014 * crown_round
             + .047 * head) - .016 * np.sign(x) * foot,
        y * (1 - .23 * waist - .035 * arm) - .050 * arm * np.where(x < 0, 1, .4),
        z + lift * arm - .018 * cheek + .020 * crown - .014 * inseam,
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


def fit_side_profile(points):
    x, y, z = points.T
    front = np.interp(z, PROFILE_Z, PROFILE_FRONT)
    back = np.interp(z, PROFILE_Z, PROFILE_BACK)
    orbit = .024 * np.exp(-((abs(x) - .10) / .049)**2 - ((z - .768) / .053)**2)
    head = .023 * smooth(.67, .83, z) * (1 - smooth(.91, 1.0, z)) * smooth(.14, .23, abs(x))
    legs = .060 * smooth(.025, .070, z) * (1 - smooth(.085, .135, z))
    hips = .043 * smooth(.135, .205, z) * (1 - smooth(.23, .28, z))
    crown_shift = .004 * smooth(.70, .88, z)
    return np.column_stack((x * (1 + head + legs - hips), y + (front + orbit) * smooth(.025, .17, -y)
                            + back * smooth(.02, .19, y) + crown_shift, z))


def fit_towel_profile(points):
    x, y, z = points.T
    return np.column_stack((x, y + .055 * smooth(.10, .24, -y), z))


def shader(material):
    return next(n for n in material.node_tree.nodes if n.type == "BSDF_PRINCIPLED")


def soften_body(body):
    mesh = body.data
    points = world_vertices(body)
    coords, lookup = np.unique(points, axis=0, return_inverse=True)
    tree = KDTree(len(coords))
    for i, point in enumerate(coords):
        tree.insert(point, i)
    tree.balance()
    parents = np.arange(len(coords))

    def root(i):
        while parents[i] != i:
            parents[i] = parents[parents[i]]
            i = parents[i]
        return i

    for i, point in enumerate(coords):
        for _, j, _ in tree.find_range(point, .00095):
            if j < i:
                parents[root(i)] = root(j)
    _, welded = np.unique([root(i) for i in range(len(coords))], return_inverse=True)
    lookup = welded[lookup]
    counts = np.bincount(welded)
    xyz = np.column_stack([np.bincount(welded, weights=axis) / counts for axis in coords.T])
    edges = np.asarray([e.vertices[:] for e in mesh.edges])
    ends = lookup[edges]
    pairs = np.unique(np.concatenate((ends, ends[:, ::-1])), axis=0)
    src, dst = pairs.T
    count = np.bincount(src, minlength=len(xyz))[:, None]
    x, y, z = xyz.T
    rim = np.sqrt((x / .193)**2 + ((z - .751) / .145)**2)
    face_rim = smooth(.65, .87, rim) * (1 - smooth(1.10, 1.28, rim)) * (1 - smooth(-.145, -.058, y))
    lower = (1 - smooth(.249, .339, z)) * (1 - smooth(.27, .32, abs(x)))
    strength = np.maximum(face_rim, lower)[:, None]
    for factor in [.49, -.44] * 14:
        total = np.column_stack([np.bincount(src, weights=axis[dst], minlength=len(xyz)) for axis in xyz.T])
        xyz = xyz + (total / np.maximum(count, 1) - xyz) * strength * factor
    for _ in range(16):
        depth = xyz[:, 1]
        average = np.bincount(src, weights=depth[dst], minlength=len(xyz)) / np.maximum(count[:, 0], 1)
        xyz[:, 1] += .68 * face_rim * (average - depth)
    set_world_vertices(body, xyz[lookup])
    mesh.calc_loop_triangles()
    triangles = lookup[np.asarray([t.vertices[:] for t in mesh.loop_triangles])]
    pos = xyz[triangles]
    areas = np.cross(pos[:, 1] - pos[:, 0], pos[:, 2] - pos[:, 0])
    sums = np.zeros_like(xyz)
    for col in triangles.T:
        np.add.at(sums, col, areas)
    welded = sums[lookup]
    welded /= np.maximum(np.linalg.norm(welded, axis=1, keepdims=True), 1e-10)
    normals = np.array([n.vector[:] for n in mesh.corner_normals])
    ids = np.asarray([loop.vertex_index for loop in mesh.loops])
    blend = strength[lookup[ids]]
    normals = normals * (1 - blend) + welded[ids] * blend
    plate = (1 - smooth(.82, 1.08, rim)) * (1 - smooth(-.145, -.058, y))
    for _ in range(5):
        average = np.column_stack([np.bincount(src, weights=axis[dst], minlength=len(xyz))
                                   for axis in sums.T]) / np.maximum(count, 1)
        sums += .7 * plate[:, None] * (average - sums)
    plate_normals = sums[lookup[ids]]
    plate_normals /= np.maximum(np.linalg.norm(plate_normals, axis=1, keepdims=True), 1e-10)
    feather = plate[lookup[ids], None]
    normals = normals * (1 - feather) + plate_normals * feather
    normals /= np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-10)
    mesh.normals_split_custom_set(normals.tolist())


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
    blush = .97 * np.exp(-((abs(x) - .119) / .064)**2 - ((z - .757) / .050)**2)
    blush *= 1 - smooth(-.170, -.125, y)
    edge = np.sqrt((x / .193)**2 + ((z - .751) / .145)**2)
    skin_tone = np.array([1., .75, .445])
    cheek_tone = np.array([1., .285, .19])
    fur_tone = np.array([.88, .60, .345])
    t = smooth(.61, 1.02, edge)[:, None]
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
        node.inputs["Sheen Weight"].default_value = .26
        node.inputs["Sheen Tint"].default_value = (.32, .20, .10, 1)
        node.inputs["Sheen Roughness"].default_value = .83
    skin_material = mesh.materials[0]
    skin_node = shader(skin_material)
    skin_node.inputs["Emission Color"].default_value = (*fur_tone, 1)
    skin_node.inputs["Emission Strength"].default_value = .085
    fibre = shader(bpy.data.materials["Matte cream fibre"])
    fibre.inputs["Emission Color"].default_value = (*fur_tone, 1)
    fibre.inputs["Emission Strength"].default_value = .22
    fur = mesh.materials[1]
    fur_normal = next(n for n in fur.node_tree.nodes if n.type == "TEX_IMAGE")
    graph = skin_material.node_tree
    tex = graph.nodes.new("ShaderNodeTexImage")
    tex.image = fur_normal.image
    normal = graph.nodes.new("ShaderNodeNormalMap")
    normal.inputs["Strength"].default_value = .16
    graph.links.new(tex.outputs["Color"], normal.inputs["Color"])
    graph.links.new(normal.outputs["Normal"], skin_node.inputs["Normal"])


def seal_face_rim(body):
    mesh = body.data
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bm.transform(body.matrix_world)
    bmesh.ops.remove_doubles(bm, verts=list(bm.verts), dist=.00001)
    edges = [e for e in bm.edges if e.is_boundary
             and all(v.co.y < -.11 and .79 < v.co.z < .95 for v in e.verts)]
    filled = bmesh.ops.holes_fill(bm, edges=edges, sides=12)["faces"]
    assert filled
    vertices = list({v for face in filled for v in face.verts})
    vertices.sort(key=lambda v: tuple(v.co))
    ids = {v: i for i, v in enumerate(vertices)}
    patch = bpy.data.meshes.new("Sealed Tripo face rim")
    patch.from_pydata([v.co[:] for v in vertices], [], [[ids[v] for v in f.verts] for f in filled])
    bm.free()
    patch.materials.append(mesh.materials[0])
    colors = patch.color_attributes.new(name=mesh.color_attributes.active_color.name, type="FLOAT_COLOR", domain="CORNER")
    patch.color_attributes.active_color = colors
    source = world_vertices(body)
    tree = KDTree(len(source))
    for i, co in enumerate(source):
        tree.insert(co, i)
    tree.balance()
    source_colors = {loop.vertex_index: mesh.color_attributes.active_color.data[loop.index].color[:]
                     for loop in mesh.loops}
    for loop in patch.loops:
        _, i, _ = tree.find(patch.vertices[loop.vertex_index].co)
        colors.data[loop.index].color = source_colors[i]
    for polygon in patch.polygons:
        polygon.use_smooth = True
    obj = bpy.data.objects.new(patch.name, patch)
    bpy.context.scene.collection.objects.link(obj)


def groom(body, original):
    material = original.data.materials[0]
    name = original.name
    bpy.data.objects.remove(original, do_unlink=True)
    mesh = body.data
    mesh.calc_loop_triangles()
    xyz = world_vertices(body)
    indices = np.asarray([t.vertices[:] for t in mesh.loop_triangles])
    triangle = xyz[indices]
    center = triangle.mean(axis=1)
    x, y, z = center.T
    skin = np.asarray([t.material_index == 0 for t in mesh.loop_triangles])
    face_radius = np.sqrt((x / .194)**2 + ((z - .750) / .146)**2)
    front_face = (1 - smooth(-.15, -.07, y)) * smooth(.59, .66, z)
    feather = smooth(.89, 1.21, face_radius)
    rim = 1 - front_face * (1 - feather)
    rim = np.where(skin, rim * .8, rim)
    legs = smooth(.002, .017, z) * (1 - smooth(.235, .335, z))
    hands = smooth(.277, .345, abs(x)) * (1 - smooth(.423, .518, z))
    visible = np.maximum.reduce([smooth(.585, .652, z), 1.28 * legs, .55 * hands])
    area = np.linalg.norm(np.cross(triangle[:, 1] - triangle[:, 0], triangle[:, 2] - triangle[:, 0]), axis=1)
    probabilities = area * visible * rim
    rng = np.random.default_rng(17)
    count = PILE_COUNT
    selected = rng.choice(len(triangle), count, p=probabilities / probabilities.sum())
    uv = rng.random((count, 2))
    uv[uv.sum(axis=1) > 1] = 1 - uv[uv.sum(axis=1) > 1]
    bary = np.column_stack((1 - uv.sum(axis=1), uv))
    roots = (triangle[selected] * bary[:, :, None]).sum(axis=1)
    vertex_normals = np.asarray([v.normal[:] for v in mesh.vertices])
    normal = (vertex_normals[indices[selected]] * bary[:, :, None]).sum(axis=1)
    normal /= np.maximum(np.linalg.norm(normal, axis=1, keepdims=True), 1e-8)
    direction = np.cross(normal, rng.normal(size=(count, 3)))
    direction /= np.maximum(np.linalg.norm(direction, axis=1, keepdims=True), 1e-8)
    length = rng.uniform(.0048, .0086, (count, 1))
    length *= (.40 + .60 * rim[selected])[:, None]
    width = rng.uniform(.00031, .00064, (count, 1))
    tangent = np.cross(direction, normal)
    pile = np.stack((roots - width * direction - normal * .00165,
                     roots + width * direction - normal * .00165,
                     roots + length * (.79 * normal + .61 * tangent)), axis=1)
    fibre_mesh = bpy.data.meshes.new(name)
    fibre_mesh.from_pydata(pile.reshape(-1, 3).tolist(), [], np.arange(3 * count).reshape(-1, 3).tolist())
    fibre_mesh.materials.append(material)
    fibre_mesh.normals_split_custom_set_from_vertices(np.repeat(normal, 3, axis=0).tolist())
    for polygon in fibre_mesh.polygons:
        polygon.use_smooth = True
    fibre_mesh.update()
    fibres = bpy.data.objects.new(name, fibre_mesh)
    bpy.context.collection.objects.link(fibres)


def face_depth(body, x, z):
    hit, at, _, _ = body.ray_cast(Vector((x, -1, z)), Vector((0, 1, 0)))
    assert hit
    return at.y


def seat_eye(body, name, material, x, z, rx, rz):
    segments, rings = 48, 12
    points = [(0., 0.)]
    faces = []
    for ring in range(1, rings + 1):
        for i in range(segments):
            angle = i * np.pi * 2 / segments
            points.append((ring / rings * np.cos(angle), ring / rings * np.sin(angle)))
            start = 1 + (ring - 1) * segments
            a, b = start + i, start + (i + 1) % segments
            faces.append((0, a, b) if ring == 1 else (a - segments, a, b, b - segments))
    u, v = np.array(points).T
    horizontal, height = x + rx * u, z + rz * v
    surface = np.array([face_depth(body, a, b) for a, b in zip(horizontal, height)])
    dome = .0040
    optical_dome = .012
    depth = surface - .00055 - dome * (1 - u**2 - v**2)
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(np.column_stack((horizontal, depth, height)).tolist(), [], faces)
    basis = np.column_stack((np.ones_like(u), u, v, u**2, u*v, v**2))
    _, du, dv, duu, duv, dvv = np.linalg.lstsq(basis, surface, rcond=None)[0]
    normals = np.column_stack(((du + 2 * (duu + optical_dome) * u + duv * v) / rx,
                               -np.ones_like(u), (dv + duv * u + 2 * (dvv + optical_dome) * v) / rz))
    normals /= np.linalg.norm(normals, axis=1, keepdims=True)
    for face in mesh.polygons:
        face.use_smooth = True
    mesh.normals_split_custom_set_from_vertices(normals.tolist())
    mesh.materials.append(material)
    bpy.context.collection.objects.link(bpy.data.objects.new(name, mesh))


def expression(body):
    for side, suffix in [(-1, "L"), (1, "R")]:
        obj = bpy.data.objects[f"Black button eye {suffix}"]
        xyz = world_vertices(obj)
        x, z = side * .102, .800
        rx, _, rz = np.ptp(xyz, axis=0) * [.53, .60, .49]
        material = obj.data.materials[0]
        name = obj.name
        bpy.data.objects.remove(obj, do_unlink=True)
        seat_eye(body, name, material, x, z, rx, rz)
    eyes = shader(bpy.data.materials["Glossy black round eyes"])
    eyes.inputs["Roughness"].default_value = .065
    eyes.inputs["Coat Weight"].default_value = .80
    eyes.inputs["Coat Roughness"].default_value = .045
    obj = bpy.data.objects["Small smile"]
    xyz = world_vertices(obj)
    x, y, z = xyz.T
    t = np.clip(x / .030, -1, 1)
    z = .781 + .011 * t**2 + 1.58 * (z - (.714 + .008 * t**2))
    x = x * 1.05
    for i, (horizontal, height) in enumerate(zip(x, z)):
        y[i] = face_depth(body, horizontal, height) - .0014
    set_world_vertices(obj, np.column_stack((x, y, z)))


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
                x *= 1 - .36 * slope
                z -= .027 * slope * smooth(.20, .31, abs(x))
                z += .023 * slope * (1 - smooth(.19, .30, abs(x)))
                set_world_vertices(obj, xyz)
                for uv in obj.data.uv_layers.active.data:
                    uv.uv *= 5
            for polygon in obj.data.polygons:
                polygon.use_smooth = True


def build(output):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(SOURCE))
    body, = [obj for obj in bpy.context.scene.objects if obj.name.startswith("tripo")]
    for obj in list(bpy.context.scene.objects):
        if obj.type == "MESH" and "towel" not in obj.name.lower() and not obj.name.startswith("Short plush"):
            set_world_vertices(obj, world_vertices(obj), deform)
    soften_body(body)
    plush(body)
    soften_accessories()
    tailor(body, world_vertices, set_world_vertices, shader)
    for obj in list(bpy.context.scene.objects):
        if obj.type == "MESH" and not obj.name.startswith(("Short plush", "Black button eye", "Small smile")):
            profile = fit_towel_profile if obj.name.startswith(("Draped service towel", "Towel folded hem")) else fit_side_profile
            set_world_vertices(obj, world_vertices(obj), profile)
    groom(body, bpy.data.objects["Short plush silhouette fibres"])
    seal_face_rim(body)
    expression(body)
    output.parent.mkdir(exist_ok=True)
    bpy.ops.export_scene.gltf(filepath=str(output), export_format="GLB", export_apply=True,
                              export_vertex_color="ACTIVE", export_all_vertex_colors=False)
    print(f"{output.name}: {output.stat().st_size:,} bytes")
    assert output.stat().st_size <= 10_000_000, "Space GLB exceeds 10 MB"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    build(parser.parse_args().output)
