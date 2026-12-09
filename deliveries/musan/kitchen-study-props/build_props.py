"""Add small lived-in props to the refined kitchen-study room.

Imports the delivered room GLB from latest/, adds static props that sit on
real surfaces (found by ray casts), joins them per zone and material to keep
draw calls low, and exports a single lightweight GLB. Musan is not imported.
Requires bpy==4.5.4 (Python 3.11).
"""
import hashlib
import json
import math
import random
import struct
from pathlib import Path

import bpy
import bmesh  # pip bpy: bmesh must follow bpy
from mathutils import Matrix, Vector

ROOT = Path(__file__).resolve().parent
LATEST = ROOT.parent / "latest"
WORK = ROOT / "work"
SOURCE = LATEST / "models" / "kitchen-study.glb"
SOURCE_SHA256 = "f9d2ec80f048ff5655f01241d64be1600f9c24a9e86827ae88fbb719e05dcc88"
OUTPUT = WORK / "kitchen-study-props.glb"
MAX_BYTES = 10 * 1024 * 1024
PI = math.pi

PROPS = []
MATS = {}
SURFACE = {}


def glb_json(path):
    blob = path.read_bytes()
    length = struct.unpack_from("<I", blob, 12)[0]
    return json.loads(blob[20:20 + length])


def mat(name):
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.get(name)
    assert m, "Missing room material: " + name
    MATS[name] = m
    return m


def flat(name, color, rough=.6, metal=0.0):
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    p.inputs["Specular IOR Level"].default_value = .28
    MATS[name] = m
    return m


def surface(x, y, top=2.2):
    key = (round(x, 3), round(y, 3), top)
    if key not in SURFACE:
        # Several rays, highest hit: a single ray can slip through a floorboard seam.
        dg = bpy.context.evaluated_depsgraph_get()
        hits = []
        for dx, dy in ((0, 0), (.013, .007), (-.011, .012), (.006, -.014), (-.009, -.008)):
            hit, loc, *_ = bpy.context.scene.ray_cast(dg, Vector((x + dx, y + dy, top)), Vector((0, 0, -1)))
            if hit:
                hits.append(loc.z)
        assert hits, ("No surface under", x, y)
        SURFACE[key] = max(hits)
    return SURFACE[key]


def box_uv(obj, tile=.35):
    me = obj.data
    uv = me.uv_layers.active or me.uv_layers.new(name="UVMap")
    for poly in me.polygons:
        axis = max(range(3), key=lambda i: abs(poly.normal[i]))
        u, v = [i for i in range(3) if i != axis]
        for li in poly.loop_indices:
            co = obj.matrix_world @ me.vertices[me.loops[li].vertex_index].co
            uv.data[li].uv = (co[u] / tile, co[v] / tile)


def finish(obj, zone, material, bevel=0.0, segments=2, smooth=True, tile=.35):
    obj.data.materials.clear()
    obj.data.materials.append(material)
    if bevel:
        mod = obj.modifiers.new("Bevel", "BEVEL")
        mod.width, mod.segments, mod.limit_method = bevel, segments, "ANGLE"
        with bpy.context.temp_override(object=obj, active_object=obj):
            bpy.ops.object.modifier_apply(modifier=mod.name)
    with bpy.context.temp_override(object=obj, active_object=obj, selected_editable_objects=[obj]):
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    if smooth:
        obj.data.shade_smooth()
        obj.data.set_sharp_from_angle(angle=math.radians(40))
    box_uv(obj, tile)
    obj["layout_zone"] = zone
    PROPS.append(obj)
    return obj


def box(zone, material, loc, size, rot=(0, 0, 0), bevel=.006, **kw):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    obj = bpy.context.object
    obj.scale = size
    return finish(obj, zone, material, bevel=bevel, **kw)


def cyl(zone, material, loc, r, h, verts=24, rot=(0, 0, 0), scale=(1, 1, 1), bevel=.004, r2=None, **kw):
    if r2 is None:
        bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=h, location=loc, rotation=rot)
    else:
        bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r, radius2=r2, depth=h, location=loc, rotation=rot)
    obj = bpy.context.object
    obj.scale = scale
    return finish(obj, zone, material, bevel=bevel, **kw)


def ball(zone, material, loc, r, scale=(1, 1, 1), seg=12, rings=8, rot=(0, 0, 0), **kw):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=rings, radius=r, location=loc, rotation=rot)
    obj = bpy.context.object
    obj.scale = scale
    return finish(obj, zone, material, **kw)


def ring(zone, material, loc, r, thick, rot=(0, 0, 0), major=24, minor=8, **kw):
    bpy.ops.mesh.primitive_torus_add(major_segments=major, minor_segments=minor, major_radius=r,
                                     minor_radius=thick, location=loc, rotation=rot)
    return finish(bpy.context.object, zone, material, **kw)


def book_stack(zone, x, y, z, books, turn=0.0):
    for i, (w, d, t, m) in enumerate(books):
        a = turn + (i % 2) * .09 - .04
        box(zone, m, (x, y, z + t / 2), (w, d, t), rot=(0, 0, a), bevel=.003)
        z += t
    return z


def mesh_obj(name, bm):
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    obj = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(obj)
    return obj


def curve(p0, p1, p2, n):
    p0, p1, p2 = Vector(p0), Vector(p1), Vector(p2)
    return [(1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t * t * p2 for t in (i / n for i in range(n + 1))]


def add_tube(bm, pts, r0, r1, sides=5):
    rings = []
    for k, p in enumerate(pts):
        d = (pts[min(k + 1, len(pts) - 1)] - pts[max(k - 1, 0)]).normalized()
        a = d.cross(Vector((0, 0, 1)) if abs(d.z) < .95 else Vector((1, 0, 0))).normalized()
        b = d.cross(a)
        r = r0 + (r1 - r0) * k / (len(pts) - 1)
        rings.append([bm.verts.new(p + r * (math.cos(q) * a + math.sin(q) * b))
                      for q in (2 * PI * j / sides for j in range(sides))])
    for r_a, r_b in zip(rings, rings[1:]):
        for j in range(sides):
            bm.faces.new((r_a[j], r_a[(j + 1) % sides], r_b[(j + 1) % sides], r_b[j]))


def add_leaf(bm, base, yaw, pitch, length, width, droop=.3, fold=.35, roll=0.0, heart=False, n=8):
    """A single curved leaf: tapered outline, V-folded along the midrib, drooping toward the tip."""
    rot = Matrix.Rotation(yaw, 3, "Z") @ Matrix.Rotation(-pitch, 3, "Y") @ Matrix.Rotation(roll, 3, "X")
    base, rows = Vector(base), []
    for i in range(n + 1):
        t = i / n
        w = width * math.sin(PI * t ** (.55 if heart else .75)) ** (.8 if heart else .7)
        row = []
        for s in (-1, -.5, 0, .5, 1):
            local = Vector((length * t, s * w / 2, fold * abs(s) * w / 2 - droop * length * t * t
                            + .04 * w * math.sin(9 * t) * s))
            row.append(bm.verts.new(base + rot @ local))
        rows.append(row)
    for r_a, r_b in zip(rows, rows[1:]):
        for j in range(4):
            bm.faces.new((r_a[j], r_a[j + 1], r_b[j + 1], r_b[j]))


def remove_faces(name, lo, hi):
    """Delete the faces of a room mesh lying entirely inside a world-space box."""
    obj = bpy.data.objects[name]
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    inside = lambda v: all(lo[i] <= (obj.matrix_world @ v.co)[i] <= hi[i] for i in range(3))
    faces = [f for f in bm.faces if all(inside(v) for v in f.verts)]
    assert faces, "Nothing to remove in " + name
    bmesh.ops.delete(bm, geom=faces, context="FACES")
    bm.to_mesh(obj.data)
    bm.free()


def soil(zone, x, y, z, r):
    cyl(zone, flat("Potting soil", (.07, .05, .035), .95), (x, y, z), r, .012, verts=20, bevel=0)


def add_monstera_leaf(bm, rib, base, yaw, pitch, length, width, droop=.25, fold=.18, roll=0.0, split=True):
    """Monstera deliciosa leaf: broad cordate blade with lobes swept back at the petiole,
    margin slits running out along the lateral veins and a row of small holes near the midrib."""
    rot = Matrix.Rotation(yaw, 3, "Z") @ Matrix.Rotation(-pitch, 3, "Y") @ Matrix.Rotation(roll, 3, "X")
    base, n, m, per = Vector(base), 28, 8, 4
    grid = {}
    for i in range(n + 1):
        for j in range(-m, m + 1):
            s = j / m
            # Rows slant toward the tip like the lateral veins, so slits and holes follow them.
            t = min(1.0, i / n + .14 * abs(s) * min(1.0, 4 * i / n))
            w = width * math.sin(PI * (.1 + .9 * t) ** .85) ** .55
            x = length * (t - .14) - .1 * length * abs(s) * (1 - t) ** 3
            z = fold * abs(s) * w / 2 - droop * length * (t * t + .35 * s * s * t) + .015 * w * math.sin(5 * PI * s)
            grid[i, j] = bm.verts.new(base + rot @ Vector((x, s * w / 2, z)))
    for i in range(n):
        for j in range(-m, m):
            s = abs(j + .5) / m
            vein_gap = split and 4 <= i <= n - 4 and i % per == 2
            if vein_gap and (s > .45 or (.2 < s < .33 and i % (2 * per) == 2)):
                continue
            bm.faces.new((grid[i, j], grid[i, j + 1], grid[i + 1, j + 1], grid[i + 1, j]))
    add_tube(rib, [grid[i, 0].co.copy() + rot @ Vector((0, 0, .0015)) for i in range(4, n - 1, 3)], .0035, .0012, sides=4)


def monstera(zone, x, y, z):
    """Floor plant: Monstera deliciosa with split leaves on long arching petioles; z is the soil height."""
    rng = random.Random(5)
    stems, ribs, old, alt, young = bmesh.new(), bmesh.new(), bmesh.new(), bmesh.new(), bmesh.new()
    # (yaw from the pot, petiole reach, petiole height, leaf length, blade pitch)
    for k, (yaw, reach, h, length, pitch) in enumerate((
            (-1.57, .16, .55, .3, -10), (-2.35, .14, .62, .27, 0), (-.75, .15, .5, .28, -5),
            (-1.95, .2, .36, .25, -20), (-1.1, .2, .34, .26, -18), (-2.9, .1, .72, .22, 15),
            (-.25, .1, .7, .22, 12), (1.57, .06, .82, .2, 35), (-1.4, .05, .86, .16, 40))):
        tip = Vector((x + reach * math.cos(yaw), y + reach * math.sin(yaw), z + h))
        pts = curve((x + .02 * math.cos(yaw), y + .02 * math.sin(yaw), z),
                    (x + reach * .3 * math.cos(yaw), y + reach * .3 * math.sin(yaw), z + h * 1.05), tip, 8)
        add_tube(stems, pts, .0065, .004, sides=6)
        target = young if k == 8 else (alt if k % 3 == 1 else old)
        add_monstera_leaf(target, ribs, tip, yaw + rng.uniform(-.15, .15), math.radians(pitch), length, length * .9,
                          droop=.22, fold=.2, roll=rng.uniform(-.2, .2), split=k != 8)
    # One brown aerial root curling down into the soil.
    add_tube(stems, curve((x - .03, y - .02, z + .2), (x - .09, y - .07, z + .08), (x - .07, y - .09, z - .004), 6),
             .004, .003, sides=5)
    finish(mesh_obj("monstera petioles", stems), zone, flat("Monstera petiole", (.16, .26, .07), .55))
    finish(mesh_obj("monstera veins", ribs), zone, flat("Monstera vein", (.28, .40, .12), .5))
    finish(mesh_obj("monstera leaves", old), zone, flat("Monstera leaf", (.035, .13, .03), .32))
    finish(mesh_obj("monstera leaves b", alt), zone, flat("Monstera leaf light", (.05, .17, .04), .34))
    finish(mesh_obj("monstera young leaf", young), zone, flat("Monstera young leaf", (.16, .34, .06), .4))


def pothos(zone, x, y, z, front_y, drop):
    """Golden pothos: heart-shaped leaves, some marbled yellow-green, on the pot plus vines hanging over the front edge."""
    rng = random.Random(3)
    vines, leaves, gold = bmesh.new(), bmesh.new(), bmesh.new()
    pick = lambda: gold if rng.random() < .35 else leaves
    for i in range(14):
        a = i * 2.39996
        r = .015 + .035 * (i % 3) / 2
        add_leaf(pick(), (x + r * math.cos(a), y + r * math.sin(a), z + .01 * (i % 2)), a,
                 math.radians(rng.uniform(0, 35)), rng.uniform(.06, .08), .05, droop=.5, fold=.2, heart=True)
    for dx, dz in ((-.07, drop), (-.01, drop * .65), (.05, drop * .85)):
        pts = curve((x + dx * .5, y - .05, z), (x + dx, front_y - .05, z + .03), (x + dx * 1.3, front_y - .03, z + dz), 10)
        add_tube(vines, pts, .003, .0025, sides=4)
        for k in range(2, 11, 2):
            side = 1 if k % 4 else -1
            add_leaf(pick(), pts[k], -PI / 2 + side * 1.1, math.radians(rng.uniform(-5, 20)),
                     rng.uniform(.04, .052), .038, droop=.3, fold=.25, heart=True, roll=side * .3)
    finish(mesh_obj("pothos vines", vines), zone, flat("Plant stem", (.22, .30, .10), .6))
    finish(mesh_obj("pothos leaves", leaves), zone, flat("Pothos leaf", (.10, .27, .06), .35))
    finish(mesh_obj("pothos marbled leaves", gold), zone, flat("Pothos marbled leaf", (.36, .45, .12), .35))


def herb(zone, x, y, z, seed):
    """Small basil-like herb: a few upright stems with opposite leaf pairs."""
    rng = random.Random(seed)
    stems, leaves = bmesh.new(), bmesh.new()
    for i in range(7):
        a = i * 2.4 + seed
        lean = rng.uniform(.008, .028)
        top = (x + lean * math.cos(a), y + lean * math.sin(a), z + rng.uniform(.08, .125))
        pts = curve((x + .006 * math.cos(a), y + .006 * math.sin(a), z), (x, y, z + .04), top, 4)
        add_tube(stems, pts, .0022, .0015, sides=4)
        for k, size in ((2, .04), (3, .034), (4, .024)):
            for side in (0, PI):
                add_leaf(leaves, pts[k], a + k * PI / 2 + side, math.radians(30), size, size * .62,
                         droop=.25, fold=.4, n=5)
    finish(mesh_obj("herb stems", stems), zone, flat("Plant stem", (.22, .30, .10), .6))
    finish(mesh_obj("herb leaves", leaves), zone, mat("Plant leaves"))


def lavender(zone, x, y, z, away=PI):
    """Lavender: thin upright stems with whorled bud spikes and narrow grey-green leaves at the base."""
    rng = random.Random(11)
    stems, leaves = bmesh.new(), bmesh.new()
    buds = flat("Lavender buds", (.30, .20, .50), .8)
    grey = flat("Grey-green leaves", (.25, .32, .20), .7)
    for i in range(20):
        a = away + rng.uniform(-1.4, 1.4)
        lean = rng.uniform(.0, .09)
        h = rng.uniform(.26, .36)
        pts = curve((x + .01 * math.cos(a), y + .01 * math.sin(a), z), (x + lean * .3 * math.cos(a), y + lean * .3 * math.sin(a), z + h * .5),
                    (x + lean * math.cos(a), y + lean * math.sin(a), z + h), 6)
        add_tube(stems, pts, .002, .0015, sides=4)
        tip = pts[-1]
        for k in range(6):
            q = pts[-3].lerp(tip, k / 5)
            ball(zone, buds, (q.x, q.y, q.z), .0085 - .0008 * k, scale=(1, 1, 1.5), seg=6, rings=4)
    for i in range(16):
        a = away + (i - 7.5) * .3
        add_leaf(leaves, (x, y, z), a, math.radians(rng.uniform(50, 75)), rng.uniform(.07, .1), .01,
                 droop=.25, fold=.5, n=5)
    finish(mesh_obj("lavender stems", stems), zone, grey)
    finish(mesh_obj("lavender leaves", leaves), zone, grey)


def add_rug():
    z = surface(0, -.6, .3)
    cyl("decoration", mat("Refined woven plum-linen"), (0, -.5, z + .003), 1, .006, verts=64,
        scale=(1.55, 1.02, 1), bevel=.002, tile=.25)
    cyl("decoration", mat("Refined woven ivory-linen"), (0, -.5, z + .0045), 1, .006, verts=64,
        scale=(1.38, .86, 1), bevel=.002, tile=.25)
    ring("decoration", mat("Refined woven plum-linen"), (0, -.5, z + .0075), 1, .006, major=64, minor=4,
         rot=(0, 0, 0), tile=.25).scale = (1, 1, 1)
    PROPS[-1].data.transform(__import__("mathutils").Matrix.Diagonal((1.18, .70, .5, 1)))


def add_back_wall():
    """Fill the empty back wall between the fridge and the bed."""
    walnut, oak, linen = mat("Refined warm-walnut"), mat("Refined honey-oak"), mat("Refined woven ivory-linen")
    z0 = surface(1.1, 2.0, .3)
    x0, x1, y0, y1, h = .30, 1.92, 1.86, 2.20, .50
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    box("decoration", walnut, (cx, cy, z0 + .04), (x1 - x0 - .06, y1 - y0 - .04, .08))
    for x in (x0 + .02, cx, x1 - .02):
        box("decoration", walnut, (x, cy, z0 + h / 2), (.035, y1 - y0, h - .04))
    box("decoration", walnut, (cx, y1 - .01, z0 + h / 2), (x1 - x0, .02, h - .04), bevel=.002)
    box("decoration", oak, (cx, cy - .01, z0 + h), (x1 - x0 + .04, y1 - y0 + .03, .04), bevel=.01)
    for bx in ((x0 + cx) / 2, (cx + x1) / 2):
        box("decoration", linen, (bx, cy - .02, z0 + .08 + .14), (.62, .26, .28), bevel=.02, tile=.12)
        box("decoration", mat("Refined honey-oak"), (bx, cy - .155, z0 + .32), (.62, .012, .03), bevel=.004)
    top = z0 + h + .02
    # Trailing plant (left), books and candle (middle), vase with stems (right).
    cyl("decoration", mat("PBR unglazed terracotta"), (.48, 2.03, top + .07), .085, .14, r2=.07, verts=20)
    soil("decoration", .48, 2.03, top + .128, .066)
    pothos("decoration", .48, 2.03, top + .134, y0 - .04, -.3)
    b = book_stack("decoration", 1.08, 2.03, top, [
        (.24, .17, .035, flat("Dusty blue cloth", (.22, .30, .40), .8)),
        (.21, .15, .03, flat("Mustard cloth", (.62, .43, .13), .8)),
        (.19, .14, .028, mat("Refined woven plum-linen"))], turn=.05)
    cyl("decoration", mat("Warm white porcelain"), (1.12, 2.03, b + .045), .035, .09, verts=16)
    cyl("decoration", mat("Satin champagne brass"), (1.12, 2.03, b + .005), .05, .01, verts=20)
    cyl("decoration", mat("Sage porcelain glaze"), (1.74, 2.04, top + .1), .065, .2, r2=.035, verts=20)
    for i, a in enumerate((-.25, 0, .3)):
        cyl("decoration", mat("Plant leaves"), (1.74 + .05 * math.sin(a), 2.04, top + .3), .004, .26,
            rot=(0, a, 0), verts=6, bevel=0)
        ball("decoration", flat("Dried flower", (.80, .60, .42), .9),
             (1.74 + .17 * math.sin(a), 2.04, top + .3 + .13 * math.cos(a)), .022, seg=8, rings=6)
    # Floor plant between fridge and sideboard.
    fz = surface(-.12, 1.95, .3)
    cyl("decoration", mat("PBR unglazed terracotta"), (-.12, 1.96, fz + .15), .15, .3, r2=.12, verts=24)
    cyl("decoration", mat("Refined warm-walnut"), (-.12, 1.96, fz + .015), .13, .03, verts=24)
    soil("decoration", -.12, 1.96, fz + .285, .115)
    monstera("decoration", -.12, 1.96, fz + .29)
    # Wall clock above the plant.
    cz, wy = 1.72, 2.205
    cyl("decoration", mat("Warm white porcelain"), (-.12, wy - .012, cz), .15, .02, rot=(PI / 2, 0, 0), verts=32)
    ring("decoration", walnut, (-.12, wy - .02, cz), .155, .018, rot=(PI / 2, 0, 0), major=32)
    hand = flat("Clock hands", (.08, .06, .05), .5)
    box("decoration", hand, (-.12 + .035, wy - .026, cz + .035), (.012, .004, .1), rot=(0, PI / 4, 0), bevel=0)
    box("decoration", hand, (-.12, wy - .028, cz + .055), (.01, .004, .12), bevel=0)
    for k in range(12):
        a = k * PI / 6
        box("decoration", hand, (-.12 + .125 * math.sin(a), wy - .024, cz + .125 * math.cos(a)),
            (.008, .003, .022 if k % 3 == 0 else .012), rot=(0, a, 0), bevel=0)


def add_bed_corner():
    walnut = mat("Refined warm-walnut")
    cream = flat("Print paper", (.86, .78, .64), .9)
    sage = mat("Sage porcelain glaze")
    plum = mat("Refined woven plum-linen")
    sun = flat("Mustard cloth", (.62, .43, .13), .8)
    wy = 2.205
    for cx, cz, w, h in ((2.58, 1.52, .48, .36), (3.12, 1.56, .26, .32)):
        box("bed", walnut, (cx, wy - .015, cz), (w, .025, h), bevel=.006)
        box("bed", cream, (cx, wy - .029, cz), (w - .06, .004, h - .06), bevel=0, smooth=False)
        box("bed", sage, (cx, wy - .032, cz - (h - .06) * .3), (w - .06, .004, (h - .06) * .4), bevel=0, smooth=False)
        box("bed", plum, (cx + w * .1, wy - .031, cz - (h - .06) * .05), (w * .55, .004, (h - .06) * .2),
            bevel=0, smooth=False)
        cyl("bed", sun, (cx - w * .18, wy - .033, cz + (h - .06) * .22), min(w, h) * .09, .004,
            rot=(PI / 2, 0, 0), verts=20, bevel=0)
    # Replace the room's two-blob lavender on the wall shelf with stems and bud spikes.
    bpy.data.objects.remove(bpy.data.objects["bed - Plant leaves"])
    remove_faces("bed - Refined woven plum-linen", (3.6, 1.28, 1.38), (3.95, 1.58, 2.0))
    bpy.context.view_layer.update()
    pz = surface(3.76, 1.42, 2.0)
    soil("bed", 3.76, 1.42, pz + .004, .105)
    lavender("bed", 3.76, 1.42, pz + .01)
    # Nightstand: small book and a reading candle.
    nz = surface(2.17, 1.45, 1.0)
    b = book_stack("bed", 2.18, 1.42, nz, [(.16, .12, .03, flat("Dusty blue cloth", (.22, .30, .40), .8))], turn=.3)
    cyl("bed", mat("Satin champagne brass"), (2.5, 1.45, surface(2.5, 1.45, 1.0) + .006), .045, .012, verts=20)
    cyl("bed", mat("Warm white porcelain"), (2.5, 1.45, surface(2.5, 1.45, 1.0) + .04), .025, .06, verts=16)


def add_tea_corner():
    linen, plum = mat("Refined woven ivory-linen"), mat("Refined woven plum-linen")
    fz = surface(2.84, -1.58, .3)
    ball("tea", plum, (2.84, -1.58, fz + .075), .24, scale=(1, 1, .34), seg=24, rings=12, tile=.12)
    ball("tea", linen, (2.84, -1.58, fz + .155), .03, scale=(1, 1, .45), seg=10, rings=6)
    tz = surface(3.38, -1.74, 1.0)
    glaze = mat("Sage porcelain glaze")
    ball("tea", glaze, (3.38, -1.74, tz + .05), .055, scale=(1, 1, .85), seg=16, rings=10)
    cyl("tea", glaze, (3.38, -1.74, tz + .1), .028, .02, verts=12)
    ball("tea", glaze, (3.38, -1.74, tz + .115), .012, seg=8, rings=5)
    cyl("tea", glaze, (3.44, -1.70, tz + .07), .01, .07, rot=(0, .9, .6), verts=8, r2=.006)
    ring("tea", glaze, (3.33, -1.775, tz + .055), .03, .006, rot=(PI / 2, 0, -.6), major=16, minor=6)


def add_kitchen():
    walnut, nickel = mat("Refined warm-walnut"), mat("Brushed nickel")
    ivory = mat("Warm ivory lacquer")
    porcelain = mat("Warm white porcelain")
    sz = surface(-2.68, 1.5)
    ball("kitchen", ivory, (-2.68, 1.52, sz + .075), .095, scale=(1, 1, .8), seg=20, rings=12)
    cyl("kitchen", ivory, (-2.68, 1.52, sz + .012), .075, .024, verts=20)
    cyl("kitchen", walnut, (-2.68, 1.52, sz + .155), .025, .02, verts=12)
    cyl("kitchen", ivory, (-2.6, 1.45, sz + .1), .014, .14, rot=(-.6, .6, 0), verts=10, r2=.008)
    ring("kitchen", walnut, (-2.68, 1.52, sz + .17), .06, .009, rot=(PI / 2, 0, PI / 4), major=16, minor=6)
    cz = surface(-1.95, 1.98)
    for i, (x, h) in enumerate(((-2.08, .15), (-1.95, .12), (-1.83, .095))):
        cyl("kitchen", porcelain, (x, 1.99, cz + h / 2), .052, h, verts=20)
        cyl("kitchen", walnut, (x, 1.99, cz + h + .008), .054, .016, verts=20)
    # Hanging rail with three utensils on the wall right of the window.
    ry, rz = 2.195, 1.48
    cyl("kitchen", mat("Satin champagne brass"), (-1.68, ry - .03, rz), .008, .44, rot=(0, PI / 2, 0), verts=10, bevel=0)
    for x in (-1.9, -1.46):
        cyl("kitchen", mat("Satin champagne brass"), (x, ry - .015, rz), .012, .03, rot=(PI / 2, 0, 0), verts=10, bevel=0)
    for x, kind in ((-1.82, "spoon"), (-1.68, "ladle"), (-1.54, "spatula")):
        ring("kitchen", mat("Satin champagne brass"), (x, ry - .03, rz - .012), .014, .003, rot=(0, PI / 2, 0),
             major=10, minor=4)
        handle = walnut if kind != "ladle" else nickel
        box("kitchen", handle, (x, ry - .03, rz - .12), (.016, .01, .19), bevel=.003)
        if kind == "spoon":
            ball("kitchen", walnut, (x, ry - .03, rz - .24), .03, scale=(1, .35, 1.4), seg=10, rings=6)
        elif kind == "ladle":
            ball("kitchen", nickel, (x, ry - .045, rz - .24), .04, scale=(1, 1, .7), seg=12, rings=8)
        else:
            box("kitchen", walnut, (x, ry - .03, rz - .25), (.06, .008, .08), bevel=.004)
    # Herbs on the window sill.
    wz = surface(-2.85, 2.08)
    for i, x in enumerate((-3.1, -2.92, -2.24)):
        cyl("kitchen", mat("PBR unglazed terracotta"), (x, 2.09, wz + .04), .045, .08, r2=.036, verts=16)
        soil("kitchen", x, 2.09, wz + .074, .034)
        herb("kitchen", x, 2.09, wz + .078, i + 1)


def add_desk():
    dz = surface(-3.7, -1.7)
    book_stack("study", -3.72, -1.7, dz, [
        (.26, .19, .04, mat("Refined woven plum-linen")),
        (.24, .17, .035, flat("Dusty blue cloth", (.22, .30, .40), .8)),
        (.22, .16, .03, flat("Mustard cloth", (.62, .43, .13), .8))], turn=-.08)
    mz = surface(-3.36, -1.62)
    cyl("study", mat("Warm white porcelain"), (-3.36, -1.62, mz + .045), .038, .09, verts=20)
    ring("study", mat("Warm white porcelain"), (-3.32, -1.65, mz + .05), .022, .006, rot=(PI / 2, 0, -.7),
         major=14, minor=6)
    cyl("study", flat("Tea", (.16, .07, .02), .2), (-3.36, -1.62, mz + .083), .033, .004, verts=20, bevel=0)
    pz = surface(-3.42, -.5)
    cyl("study", mat("Satin champagne brass"), (-3.42, -.5, pz + .05), .03, .1, verts=16)
    for dx, dy, name in ((.01, 0, "Mustard cloth"), (-.01, .008, "Dusty blue cloth"), (0, -.01, "Clock hands")):
        cyl("study", MATS.get(name) or flat(name, (.08, .06, .05), .5), (-3.42 + dx, -.5 + dy, pz + .13), .005, .16,
            rot=(dy * 8, dx * 8, 0), verts=6, bevel=0)


def join_props():
    groups = {}
    for obj in PROPS:
        groups.setdefault((obj["layout_zone"], obj.data.materials[0].name), []).append(obj)
    joined = []
    for (zone, material), objs in sorted(groups.items()):
        with bpy.context.temp_override(active_object=objs[0], selected_editable_objects=objs):
            bpy.ops.object.join()
        obj = objs[0]
        obj.name = obj.data.name = "props - %s - %s" % (zone, material)
        obj["layout_zone"] = zone
        obj["added_by"] = "kitchen-study-props"
        joined.append(obj)
    return joined


def build():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == SOURCE_SHA256
    WORK.mkdir(exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(SOURCE), loglevel=40)
    bpy.context.view_layer.update()
    source_doc = glb_json(SOURCE)
    for step in (add_rug, add_back_wall, add_bed_corner, add_tea_corner, add_kitchen, add_desk):
        step()
    joined = join_props()
    bpy.ops.export_scene.gltf(filepath=str(OUTPUT), export_format="GLB", use_selection=False,
                              export_apply=True, export_extras=True, export_cameras=False,
                              export_lights=True, export_animations=False)
    doc = glb_json(OUTPUT)
    lights_in = source_doc["extensions"]["KHR_lights_punctual"]["lights"]
    lights_out = doc["extensions"]["KHR_lights_punctual"]["lights"]
    tris = sum(len(o.data.loop_triangles) for o in joined if not o.data.calc_loop_triangles())
    report = {
        "source_room_sha256": SOURCE_SHA256,
        "output_bytes": OUTPUT.stat().st_size,
        "output_sha256": hashlib.sha256(OUTPUT.read_bytes()).hexdigest(),
        "under_10_mib": OUTPUT.stat().st_size <= MAX_BYTES,
        "meshes": len(doc["meshes"]),
        "materials": len(doc["materials"]),
        "images": len(doc.get("images", [])),
        "external_uris": sum("uri" in x for x in doc.get("images", []) + doc.get("buffers", [])),
        "prop_objects": sorted(o.name for o in joined),
        "prop_triangles": tris,
        "lights_preserved": [(l["name"], l["type"], round(l["intensity"], 4)) for l in lights_in]
                            == [(l["name"], l["type"], round(l["intensity"], 4)) for l in lights_out],
    }
    assert report["under_10_mib"] and report["external_uris"] == 0 and report["lights_preserved"]
    (WORK / "build-props.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    build()
