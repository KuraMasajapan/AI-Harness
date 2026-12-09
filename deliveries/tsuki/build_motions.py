"""Add space-ready clips to the canonical delivery without rebuilding its mesh."""
import hashlib
import sys
import zipfile
from math import radians
from pathlib import Path

import bpy
from mathutils import Quaternion, Vector

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build_tsuki import NECK, TSUKI_HEIGHT
from feathers import smooth
from motion_eyes import fit_motion_eyes

WORK = HERE / "work"
SOURCE = HERE / "Tsuki_Rigged_Owl_2026-11-28.zip"
SPACE = HERE / "tsuki-space.glb"
ORIGINAL = "Tsuki • head turn, tilt & blink"
TURN = "Turn +/-90"
FPS = 24
AXIS_X, AXIS_Y, AXIS_Z = (Vector(axis) for axis in ((1, 0, 0), (0, 1, 0), (0, 0, 1)))
NECK_SHARES = (.14, .21, .26, .39)
TURN_SHARES = (.30, .30, .15, .25)

# Frame and (yaw, nod, tilt) in degrees about the owl's neutral axes.
HEAD_CLIPS = {
    "Tilt small": ((1, 0, 0, 0), (11, 0, -2, -12), (19, 0, -2, -11), (33, 0, 0, 0)),
    "Tilt large": ((1, 0, 0, 0), (17, 0, -3, 27), (27, 0, -2, 25), (45, 0, 0, 0)),
    "Tilt curious double": (
        (1, 0, 0, 0), (13, -4, -3, -18), (21, -4, -2, -17), (29, 0, 1, 0),
        (39, 4, -4, 22), (49, 4, -3, 20), (65, 0, 0, 0),
    ),
    TURN: (
        (1, 0, 0, 0), (21, 90, 0, 0), (33, 90, 0, 0), (51, 0, 0, 0),
        (69, -90, 0, 0), (81, -90, 0, 0), (101, 0, 0, 0),
    ),
}
PUFF = "Feather puff"
# Frame, coat expansion, and wing opening. Wings relax just after the coat.
PUFF_KEYS = ((1, 0, 0), (9, .30, .17), (17, 1, .92), (23, .91, 1),
             (33, .36, .48), (41, .09, .16), (53, 0, 0))


def import_canonical():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.fps = FPS
    WORK.mkdir(exist_ok=True)
    with zipfile.ZipFile(SOURCE) as archive:
        original = archive.read("models/tsuki.glb")
    (WORK / "tsuki.glb").write_bytes(original)
    glb = WORK / "tsuki-motion-base.glb"
    glb.write_bytes(fit_motion_eyes(original))
    print(f"Canonical GLB SHA-256: {hashlib.sha256(original).hexdigest()}", flush=True)
    bpy.ops.import_scene.gltf(filepath=str(glb), disable_bone_shape=True)
    rig, = (ob for ob in scene.objects if ob.type == "ARMATURE")
    return rig


def activate_action(target, name):
    data = target.animation_data_create()
    action = bpy.data.actions.new(name)
    data.action = action
    slot = action.slots.new(target.id_type, target.name)
    data.action_slot = slot


def stash_action(target, clip_name):
    data = target.animation_data
    action, slot = data.action, data.action_slot
    track = data.nla_tracks.new()
    strip = track.strips.new(clip_name, round(action.frame_range[0]), action)
    strip.action_slot = slot
    track.name = clip_name
    track.mute = True
    data.action = None


def rest_pose(rig):
    for bone in rig.pose.bones:
        bone.matrix_basis.identity()
    bpy.context.view_layer.update()


def bone_rotation(rig, bone, axis, angle):
    rest = rig.matrix_world @ bone.bone.matrix_local
    local_axis = rest.to_quaternion().inverted() @ axis
    return Quaternion(local_axis, radians(angle))


def animate_head(rig, name, keys):
    activate_action(rig, name)
    shares = TURN_SHARES if name == TURN else NECK_SHARES
    for frame, yaw, nod, tilt in keys:
        for joint, share in zip(NECK[1:], shares):
            bone = rig.pose.bones[joint]
            bone.rotation_mode = "QUATERNION"
            bone.rotation_quaternion = (bone_rotation(rig, bone, AXIS_Z, yaw * share) @
                                        bone_rotation(rig, bone, AXIS_X, nod * share) @
                                        bone_rotation(rig, bone, AXIS_Y, tilt * share))
            bone.keyframe_insert("rotation_quaternion", frame=frame, group=joint)
    stash_action(rig, name)
    rest_pose(rig)


def animate_puff(rig, coat):
    coat.shape_key_add(name="Basis")
    puff = coat.shape_key_add(name="Raised contour feathers")
    to_world = coat.matrix_world
    to_local = to_world.inverted()
    for vertex, raised in zip(coat.data.vertices, puff.data):
        point = to_world @ vertex.co
        x, y, z = point
        height = z / TSUKI_HEIGHT
        band = smooth(.12, .32, height) * (1 - smooth(.60, .76, height))
        shoulder = smooth(.32, .54, height) * (1 - smooth(.57, .75, height))
        delta = Vector((.14 * x, .12 * (y - .020), .010 * shoulder))
        raised.co = to_local @ (point + delta * float(band))

    shape_keys = coat.data.shape_keys
    activate_action(shape_keys, PUFF + " coat")
    activate_action(rig, PUFF)
    for frame, swell, spread in PUFF_KEYS:
        puff.value = swell
        puff.keyframe_insert("value", frame=frame)
        for suffix, sign in (("L", 1), ("R", -1)):
            bone = rig.pose.bones[f"Wing.{suffix}"]
            bone.rotation_mode = "QUATERNION"
            bone.rotation_quaternion = bone_rotation(rig, bone, AXIS_Y, -sign * 5 * spread)
            bone.keyframe_insert("rotation_quaternion", frame=frame, group=bone.name)
    stash_action(shape_keys, PUFF)
    stash_action(rig, PUFF)
    puff.value = 0
    rest_pose(rig)


def build():
    rig = import_canonical()
    scene = bpy.context.scene
    scene.frame_set(1)
    data = rig.animation_data
    if data.action:
        for track in list(data.nla_tracks):
            data.nla_tracks.remove(track)
        stash_action(rig, ORIGINAL)
    else:
        original, = data.nla_tracks
        original.name = ORIGINAL
        original.mute = True
    rest_pose(rig)
    coat, = (ob for ob in scene.objects if ob.name.startswith("Continuous plumage sculpt"))
    for name, keys in HEAD_CLIPS.items():
        animate_head(rig, name, keys)
    animate_puff(rig, coat)
    scene.frame_start, scene.frame_end = 1, HEAD_CLIPS[TURN][-1][0]
    scene.frame_set(1)
    if "--save-master" in sys.argv:
        bpy.ops.wm.save_as_mainfile(filepath=str(WORK / "tsuki-motion-master.blend"))
    bpy.ops.export_scene.gltf(filepath=str(SPACE), export_format="GLB",
                             export_animation_mode="NLA_TRACKS", export_frame_range=False)
    assert SPACE.stat().st_size <= 10_000_000
    print(f"Exported {SPACE.name}: {SPACE.stat().st_size:,} bytes", flush=True)


if __name__ == "__main__":
    build()
