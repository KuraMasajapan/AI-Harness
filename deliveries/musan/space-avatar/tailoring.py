"""Cut the shell, roll the collar and bake repeatable wool maps."""
from io import BytesIO
import math

import bpy
import numpy as np
from mathutils import Vector
from PIL import Image

PI = math.pi
TAU = 2 * PI


def grid(name, material, shape, rows, columns, repeats=(1, 1), depth=.003, reverse=False):
    vertices = [shape(i / rows, j / columns) for i in range(rows + 1) for j in range(columns + 1)]
    step = columns + 1
    faces = [(i * step + j, i * step + j + 1, (i + 1) * step + j + 1, (i + 1) * step + j)
             for i in range(rows) for j in range(columns)]
    if reverse:
        faces = [face[::-1] for face in faces]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    uv = mesh.uv_layers.new()
    for loop in mesh.loops:
        i, j = divmod(loop.vertex_index, step)
        uv.data[loop.index].uv = (j / columns * repeats[0], i / rows * repeats[1])
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(material)
    for face in mesh.polygons:
        face.use_smooth = True
    if depth:
        solid = obj.modifiers.new("Turned cloth edge", "SOLIDIFY")
        solid.thickness = depth
        solid.offset = -.45
    return obj


def piping(name, material, path, radius, count):
    def cross(u, v):
        p = Vector(path(u))
        tangent = (Vector(path(min(u + .002, 1))) - Vector(path(max(u - .002, 0)))).normalized()
        axis = tangent.cross(Vector((1, .181, .34))).normalized()
        other = tangent.cross(axis)
        return p + radius * (axis * math.cos(TAU * v) + other * math.sin(TAU * v))
    grid(name, material, cross, count, 6, depth=0, reverse=True)


def packed_map(name, pixels, linear=False):
    stream = BytesIO()
    Image.fromarray(np.uint8(np.clip(pixels, 0, 255))).save(stream, format="PNG", optimize=True)
    payload = stream.getvalue()
    image = bpy.data.images.new(name, pixels.shape[1], pixels.shape[0], alpha=False)
    image.filepath = f"//{name}.png"
    image.pack(data=payload, data_len=len(payload))
    image.source = "FILE"
    if linear:
        image.colorspace_settings.name = "Non-Color"
    return image


def weave(material, node, satin=False):
    size, threads = 192, 16
    y, x = np.mgrid[:size, :size] * (TAU * threads / size)
    warp = (.5 + .5 * np.cos(x + .14 * np.sin(y * .25)))**3
    weft = (.5 + .5 * np.cos(y + .14 * np.sin(x * .25)))**3
    pattern = .5 + .5 * np.cos(x * .5) * np.cos(y * .5)
    h = warp * (.33 + .67 * pattern) + weft * (1 - .67 * pattern)
    fleck = .45 * np.sin(x * 1.5 + y * 2.125) + .35 * np.cos(x * 2.25 - y * 1.125)
    contrast = 2.1 if satin else 8.0
    colors = np.array([22, 20, 19] if satin else [34, 31, 28])
    pixels = colors + (contrast * (h - .45) + fleck)[:, :, None]
    h = h * (.43 if satin else .83)
    dx = (np.roll(h, -1, axis=1) - np.roll(h, 1, axis=1)) * .5
    dy = (np.roll(h, 1, axis=0) - np.roll(h, -1, axis=0)) * .5
    normals = np.stack((-dx, -dy, np.ones_like(h)), axis=2)
    normals /= np.linalg.norm(normals, axis=2, keepdims=True)
    prefix = "Satin" if satin else "Fine twill wool"
    graph = material.node_tree
    for socket in ("Base Color", "Normal"):
        for link in list(node.inputs[socket].links):
            graph.links.remove(link)
    for name, data, target in [
        ("colour", pixels, "Base Color"), ("normal", (normals + 1) * 127.5, "Normal")
    ]:
        tex = graph.nodes.new("ShaderNodeTexImage")
        tex.image = packed_map(f"{prefix} {name}", data, name == "normal")
        if name == "normal":
            normal_map = graph.nodes.new("ShaderNodeNormalMap")
            normal_map.inputs["Strength"].default_value = .58 if satin else .92
            graph.links.new(tex.outputs["Color"], normal_map.inputs["Color"])
            graph.links.new(normal_map.outputs["Normal"], node.inputs[target])
        else:
            graph.links.new(tex.outputs["Color"], node.inputs[target])
    node.inputs["Roughness"].default_value = .43 if satin else .79
    node.inputs["Sheen Weight"].default_value = .12 if satin else .24
    node.inputs["Sheen Tint"].default_value = (.061, .043, .032, 1) if satin else (.087, .063, .047, 1)
    node.inputs["Sheen Roughness"].default_value = .55 if satin else .87
    node.inputs["Specular IOR Level"].default_value = .28


def torso(theta, z, loosen=0):
    rx = np.interp(z, [.055, .14, .245, .33, .43, .52, .61, .655],
                   [.218, .26, .286, .279, .272, .26, .245, .239])
    front = np.interp(z, [.07, .17, .28, .38, .50, .61, .655],
                      [.125, .225, .262, .261, .247, .230, .226])
    back = np.interp(z, [.055, .14, .22, .31, .45, .58, .655],
                     [.202, .233, .263, .254, .244, .239, .236])
    c = math.cos(theta)
    y = -(front + loosen if c >= 0 else back + loosen) * c
    x = (rx + loosen) * math.sin(theta)
    return (x, y, z)


def hem(theta):
    return float(np.interp(theta, [.37, .64, 1.04, 1.39, 1.69, 2.14, 2.51, 2.78, PI],
                           [.325, .29, .15, .105, .11, .145, .22, .30, .323]))


def panel(u, v):
    theta0 = .37 + (TAU - .74) * v
    a = min(theta0, TAU - theta0)
    # A higher, wider neckline, opening down toward the fastening line.
    theta = theta0 + (.32 * (1 - (a - .37) / (PI - .37))**6 * u**2
                      * (1 if theta0 <= PI else -1))
    bottom = hem(a)
    top = .646 - .020 * math.sin(theta)**2
    z = bottom + (top - bottom) * u
    flutter = .004 * (1 - u)**2 * math.cos(5 * theta)
    shoulder = .019 * math.sin(theta)**4 * u**5
    return torso(theta, z, .006 + shoulder + flutter)


def collar(u, v):
    theta = .85 + (TAU - 1.70) * v
    taper = math.sin(PI * v)**.23
    z = .644 - .026 * math.sin(theta)**2 - taper * (.081 - .017 * math.sin(theta)**2) * u
    shoulder = .016 * math.sin(theta)**4
    roll = .009 * math.sin(PI * u) + .009 * u
    x, y, _ = torso(theta, z, .008 + roll + shoulder)
    return x, y, z


def swallowtail(side, u, v):
    across = 2 * v - 1
    center = .079 + .009 * (1 - u)
    width = .046 * (1 - .87 * (1 - u)**2.1)
    x = side * (center + across * width)
    z = .029 + .337 * u + .022 * across**2 * (1 - u)**5
    back = np.interp(z, [.02, .10, .18, .25, .37], [.194, .214, .237, .259, .261])
    y = back + .009 * (1 - across**2) - .011 * across * u - .047 * u**4
    return x, y, z


def back_insert(u, v):
    x = (v * 2 - 1) * (.059 + .008 * (1 - u))
    z = .256 + .337 * u + .042 * (1 - u)**5 * (1 - abs(2 * v - 1))
    theta = PI - math.asin(x / .267)
    _, y, _ = torso(theta, z, .014)
    return x, y, z


def move_button(obj, center, vertices, replace):
    xyz = vertices(obj)
    mid = (xyz.max(axis=0) + xyz.min(axis=0)) * .5
    replace(obj, xyz - mid + center)


def tailor(vertices, replace, shader):
    wool = bpy.data.materials["Midnight black wool"]
    satin = bpy.data.materials["Black satin lapels and bow"]
    thread = bpy.data.materials["Black tailoring seams"]
    damask = bpy.data.materials["Charcoal waistcoat"]
    weave(wool, shader(wool))
    weave(satin, shader(satin), satin=True)
    d = np.mgrid[:256, :256] * (TAU / 256)
    v, u = d
    petals = np.maximum(0, np.cos(4 * u + .87 * np.sin(8 * v)) * np.cos(4 * v - .87 * np.sin(8 * u)))**1.8
    scrolls = (.5 + .5 * np.cos(12 * u + 2.5 * np.sin(4 * v)))**10
    damask_node = shader(damask)
    for link in damask_node.inputs["Base Color"].links:
        link.from_node.image = packed_map("Charcoal jacquard",
            np.array([34, 31, 29]) + (20 * petals + 6 * scrolls)[:, :, None])
    shader(thread).inputs["Base Color"].default_value = (.014, .011, .009, 1)
    for obj in list(bpy.context.scene.objects):
        if obj.name.startswith(("Black tailcoat body", "Flat tailored back collar",
                                "Long pointed coat tail", "Tailcoat back center seam")):
            bpy.data.objects.remove(obj, do_unlink=True)
    coat = grid("Continuous cut wool coat", wool, panel, 28, 120, (26, 7))
    grid("Rolled stand collar", wool, collar, 10, 72, (21, 1.2), .004, reverse=True)
    piping("Collar turned edge", wool, lambda t: collar(1, t), .0022, 82)
    piping("Curved coat hem", wool, lambda t: panel(0, t), .0017, 120)
    grid("Jacquard back inset", damask, back_insert, 22, 14, (1.1, 2.2), reverse=True)
    for side, lapel in ((-1, "Left"), (1, "Right")):
        grid(f"Draped swallowtail {side:+}", wool, lambda u, v: swallowtail(side, u, v),
             24, 10, (2, 6), .003, reverse=side == 1)
        for edge in (0, 1):
            piping(f"Bound tail edge {side:+}/{edge}", wool,
                   lambda t: swallowtail(side, t, edge), .0014, 36)
        obj = bpy.data.objects[f"{lapel} satin notched lapel"]
        xyz = vertices(obj)
        xyz[:, 1] -= .013 - .030 * np.clip((.63 - xyz[:, 2]) / .23, 0, 1)
        xyz[:, 2] += .013 * np.clip((xyz[:, 2] - .44) / .17, 0, 1)
        replace(obj, xyz)
        for uv in obj.data.uv_layers.active.data:
            uv.uv *= 4
    for name in ("Breast pocket welt", "White pocket square"):
        obj = bpy.data.objects[name]
        xyz = vertices(obj)
        x, _, z = xyz.T
        front = -np.array([abs(torso(math.asin(abs(a) / .268), b, .008)[1]) for a, b in zip(x, z)])
        xyz[:, 1] = front - .010 + .45 * (xyz[:, 1] - np.median(xyz[:, 1]))
        replace(obj, xyz)
    bpy.context.view_layer.update()
    front_buttons = sorted((o for o in bpy.context.scene.objects if o.name.startswith("Gold coat button")),
                           key=lambda o: (vertices(o).mean(axis=0)[0] > 0, -vertices(o).mean(axis=0)[2]))
    for index, obj in enumerate(front_buttons):
        side = -1 if index < 2 else 1
        x, z = side * .132, (.372, .317)[index % 2]
        hit, at, _, _ = coat.ray_cast(Vector((x, -1, z)), Vector((0, 1, 0)))
        assert hit
        move_button(obj, (x, at.y - .005, z), vertices, replace)
    back_buttons = sorted((o for o in bpy.context.scene.objects if o.name.startswith("Back gold button")),
                          key=lambda o: (vertices(o).mean(axis=0)[0] > 0, -vertices(o).mean(axis=0)[2]))
    for index, obj in enumerate(back_buttons):
        side = -1 if index < 3 else 1
        x, z = side * .079, (.423, .371, .319)[index % 3]
        hit, at, _, _ = coat.ray_cast(Vector((x, 1, z)), Vector((0, -1, 0)))
        assert hit
        move_button(obj, (x, at.y + .005, z), vertices, replace)
