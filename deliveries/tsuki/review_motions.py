"""Verify and render the exported motions, not the authoring scene."""
import json
import subprocess
import sys
import zipfile
from math import atan2, degrees
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build_motions import (AXIS_Y, AXIS_Z, FPS, HEAD_CLIPS, ORIGINAL, PUFF, PUFF_KEYS,
                           SOURCE, SPACE, TSUKI_HEIGHT, TURN, WORK, rest_pose)
from build_tsuki import mesh_bounds
from motion_eyes import CATCHLIGHT, IRIS, embedded_images
from render_review import aim, assert_pose, bill_proportions, front_proportions, studio

PREVIEW = HERE / "preview" / "motions"
# Clip stem and still frames to save from the clip render.
PREVIEWS = {
    "Tilt small": ("tilt-small", {11: "tilt-small"}),
    "Tilt large": ("tilt-large", {17: "tilt-large"}),
    "Tilt curious double": ("tilt-curious", {13: "tilt-curious-first", 39: "tilt-curious-second"}),
    PUFF: ("feather-puff", {1: "puff-neutral", 17: "puff-raised"}),
    TURN: ("turn-90", {21: "turn-plus-90", 69: "turn-minus-90"}),
}


def select_clip(scene, rig, shape_keys, name):
    for target in (rig, shape_keys):
        data = target.animation_data
        data.action = None
    rest_pose(rig)
    shape_keys.key_blocks[1].value = 0
    for target in (rig, shape_keys):
        data = target.animation_data
        for track in data.nla_tracks:
            if track.name == name:
                strip, = track.strips
                data.action = strip.action
                data.action_slot = strip.action_slot
                break
    assert rig.animation_data.action is not None, name
    assert (shape_keys.animation_data.action is not None) == (name == PUFF), name
    scene.frame_set(1)


def points(obj):
    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    values = np.empty(len(evaluated.data.vertices) * 3, dtype=np.float32)
    evaluated.data.vertices.foreach_get("co", values)
    matrix = np.asarray(evaluated.matrix_world)
    return values.reshape(-1, 3) @ matrix[:3, :3].T + matrix[:3, 3]


def head_orientation(rig):
    return (rig.matrix_world @ rig.pose.bones["Head"].matrix).to_quaternion()


def input_images(socket):
    for link in socket.links:
        node = link.from_node
        if node.type == "TEX_IMAGE":
            yield node.image.name
        else:
            for upstream in node.inputs:
                yield from input_images(upstream)


def verify_eye_textures():
    images = embedded_images(SPACE.read_bytes())
    with zipfile.ZipFile(SOURCE) as archive:
        canonical = embedded_images(archive.read("models/tsuki.glb"))
    canonical.pop("iris")
    assert images.keys() == canonical.keys() | {IRIS, CATCHLIGHT}
    assert all(images[name] == pixels for name, pixels in canonical.items())
    eye, = (mat for mat in bpy.data.materials if mat.name.startswith("Amber iris,"))
    shader = eye.node_tree.nodes.get("Principled BSDF")
    assert set(input_images(shader.inputs["Base Color"])) == {IRIS}
    assert set(input_images(shader.inputs["Emission Color"])) == {CATCHLIGHT}
    return {"unchanged_canonical_textures": len(canonical), "embedded_iris_and_catchlight": True}


def verify(scene, rig, coat, skins):
    assert SPACE.stat().st_size <= 10_000_000
    assert len(rig.data.bones) == 18
    assert all(any(m.type == "ARMATURE" and m.object == rig for m in ob.modifiers) for ob in skins)
    assert {track.name for track in rig.animation_data.nla_tracks} == {ORIGINAL, PUFF, *HEAD_CLIPS}
    shape_keys = coat.data.shape_keys
    select_clip(scene, rig, shape_keys, ORIGINAL)
    low, high = mesh_bounds(skins)
    assert abs(low[2]) < .00002 and abs((high[2] - low[2]) - TSUKI_HEIGHT) < .00002
    stats = {
        "bytes": SPACE.stat().st_size,
        "joints": len(rig.data.bones),
        "triangles": sum(len(face.vertices) - 2 for ob in skins for face in ob.data.polygons),
        "height_m": round(float(high[2] - low[2]), 6),
        "textures": verify_eye_textures(),
        "original_clip": assert_pose(rig, scene),
        "front_proportions": front_proportions(scene, rig, skins),
        "beak_proportions": bill_proportions(scene, rig),
    }
    assert stats["triangles"] == 65_776

    rest_head = head_orientation(rig)
    neutral = points(coat)
    toes = [ob for ob in skins if ob.name.startswith(("Toe ", "Claw "))]
    neutral_toes = np.concatenate([points(ob) for ob in toes])
    tilt_peaks = {}
    for name in ("Tilt small", "Tilt large", "Tilt curious double"):
        select_clip(scene, rig, shape_keys, name)
        tilt_peaks[name] = []
        for frame in PREVIEWS[name][1]:
            scene.frame_set(frame)
            raised = (head_orientation(rig) @ rest_head.inverted()) @ AXIS_Z
            tilt = degrees(atan2(raised.x, raised.z))
            expected = next(key[3] for key in HEAD_CLIPS[name] if key[0] == frame)
            assert abs(tilt - expected) < 1, (name, frame, tilt, expected)
            tilt_peaks[name].append(round(tilt, 2))
        scene.frame_set(HEAD_CLIPS[name][-1][0])
        assert np.allclose(points(coat), neutral, atol=.000002)
    stats["tilt_peaks_deg"] = tilt_peaks

    select_clip(scene, rig, shape_keys, PUFF)
    scene.frame_set(17)
    raised = points(coat)
    width_gain = np.ptp(raised[:, 0]) / np.ptp(neutral[:, 0]) - 1
    assert .08 < width_gain < .23, width_gain
    assert np.allclose(np.concatenate([points(ob) for ob in toes]), neutral_toes, atol=.000002)
    assert abs(rest_head.rotation_difference(head_orientation(rig)).angle) < .001
    scene.frame_set(PUFF_KEYS[-1][0])
    assert np.allclose(points(coat), neutral, atol=.000002)
    stats["puff_width_gain_percent"] = round(100 * float(width_gain), 2)

    select_clip(scene, rig, shape_keys, TURN)
    headings = {}
    for frame, expected in ((21, 90), (33, 90), (51, 0), (69, -90), (81, -90), (101, 0)):
        scene.frame_set(frame)
        forward = (head_orientation(rig) @ rest_head.inverted()) @ -AXIS_Y
        yaw = degrees(atan2(forward.x, -forward.y))
        assert abs(yaw - expected) < .1 and abs(forward.z) < .001, (frame, yaw, forward.z)
        headings[frame] = round(yaw, 4)
    stats["turn_yaw_by_frame_deg"] = headings

    edges = np.asarray([tuple(edge.vertices) for edge in coat.data.edges])
    a, b = edges.T
    base_lengths = np.linalg.norm(neutral[a] - neutral[b], axis=1)
    valid = base_lengths > .0005
    a, b, base_lengths = a[valid], b[valid], base_lengths[valid]
    # Duplicated positions on the UV seam and pole caps should not pull apart.
    _, group_root, groups = np.unique(neutral.round(6), axis=0, return_index=True, return_inverse=True)
    duplicates = group_root[groups]
    min_ratio, max_ratio, max_seam_gap = 1., 1., 0.
    for frame in range(1, HEAD_CLIPS[TURN][-1][0] + 1):
        scene.frame_set(frame)
        posed = points(coat)
        ratios = np.linalg.norm(posed[a] - posed[b], axis=1) / base_lengths
        assert np.isfinite(ratios).all(), frame
        min_ratio, max_ratio = min(min_ratio, ratios.min()), max(max_ratio, ratios.max())
        max_seam_gap = max(max_seam_gap, np.linalg.norm(posed - posed[duplicates], axis=1).max())
    assert .40 < min_ratio <= max_ratio < 2.9, (min_ratio, max_ratio)
    assert max_seam_gap < .000003, max_seam_gap
    stats["turn_coat_edge_length_ratio"] = [round(float(v), 3) for v in (min_ratio, max_ratio)]
    stats["turn_max_duplicate_vertex_gap_mm"] = round(float(max_seam_gap) * 1000, 5)
    return stats


def render(scene, rig, shape_keys):
    PREVIEW.mkdir(parents=True, exist_ok=True)
    units = TSUKI_HEIGHT / 3.01
    studio(scene, units)
    scene.cycles.device = "CPU"
    scene.cycles.samples = 4
    scene.render.threads_mode = "FIXED"
    scene.render.threads = 4
    scene.render.resolution_x, scene.render.resolution_y = 320, 400
    scene.render.image_settings.color_mode = "RGB"
    camera = scene.camera
    camera.location = Vector((0, -8, 2.18)) * units
    camera.data.ortho_scale = 3.72 * units
    aim(camera, Vector((0, 0, 1.52)) * units)

    for name, (stem, stills) in PREVIEWS.items():
        select_clip(scene, rig, shape_keys, name)
        end = (PUFF_KEYS if name == PUFF else HEAD_CLIPS[name])[-1][0]
        frames = WORK / stem
        frames.mkdir(exist_ok=True)
        for index, frame in enumerate(range(1, end + 1, 2)):
            scene.frame_set(frame)
            path = frames / f"{index:03}.png"
            scene.render.filepath = str(path)
            bpy.ops.render.render(write_still=True)
            if frame in stills:
                (PREVIEW / f"{stills[frame]}.png").write_bytes(path.read_bytes())
        subprocess.run(
            ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-framerate", str(FPS // 2),
             "-i", str(frames / "%03d.png"), "-frames:v", str(index + 1), "-c:v", "libx264",
             "-threads", "2", "-crf", "21", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
             str(PREVIEW / f"{stem}.mp4")], check=True)


def review():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.fps = FPS
    bpy.ops.import_scene.gltf(filepath=str(SPACE), disable_bone_shape=True)
    rig, = (ob for ob in scene.objects if ob.type == "ARMATURE")
    skins = [ob for ob in scene.objects if ob.type == "MESH"]
    coat, = (ob for ob in skins if ob.name.startswith("Continuous plumage sculpt"))
    stats = verify(scene, rig, coat, skins)
    print("Motion GLB verification:", json.dumps(stats, ensure_ascii=False), flush=True)
    if "--check-only" not in sys.argv:
        render(scene, rig, coat.data.shape_keys)


if __name__ == "__main__":
    review()
