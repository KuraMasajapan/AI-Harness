"""Regression checks for the shipped asset and the actual imported pose curves."""
import unittest

import bpy
import numpy as np

from build import Glb, OUTPUT, SOURCE
from review import FPS, import_asset, show


def evaluate(animated, seconds):
    time = 1 + seconds * FPS
    for obj in animated:
        obj.update_tag(refresh={"OBJECT", "DATA", "TIME"})
    bpy.context.scene.frame_set(int(time), subframe=time % 1)
    for obj in animated:
        obj.update_tag(refresh={"OBJECT", "DATA", "TIME"})
    bpy.context.view_layer.update()
    return bpy.context.evaluated_depsgraph_get()


def world_mesh(obj, graph):
    evaluated = obj.evaluated_get(graph)
    mesh = evaluated.to_mesh()
    coords = np.empty(len(mesh.vertices) * 3, dtype=np.float32)
    mesh.vertices.foreach_get("co", coords)
    evaluated.to_mesh_clear()
    transform = np.asarray(evaluated.matrix_world)
    return coords.reshape(-1, 3) @ transform[:3, :3].T + transform[:3, 3]


class MotionAssetTests(unittest.TestCase):
    def test_original_body_materials_and_skin(self):
        source = Glb(SOURCE)
        motion = Glb(OUTPUT)
        self.assertLessEqual(OUTPUT.stat().st_size, 10_000_000)
        original = source.doc
        result = motion.doc
        for key in ("images", "textures", "materials"):
            self.assertEqual(original[key], result[key])
        self.assertEqual(motion.bin[:len(source.bin)], source.bin)
        body = next(item for item in result["nodes"] if item["name"].startswith("tripo"))
        self.assertEqual(body["skin"], 0)
        for base, rigged in zip(original["meshes"][body["mesh"]]["primitives"],
                                result["meshes"][body["mesh"]]["primitives"], strict=True):
            self.assertEqual(base["indices"], rigged["indices"])
            self.assertEqual(base["material"], rigged["material"])
            for attr, accessor in base["attributes"].items():
                self.assertEqual(accessor, rigged["attributes"][attr])
        for item in (node for node in result["nodes"] if "skin" in node):
            for primitive in result["meshes"][item["mesh"]]["primitives"]:
                joints, weights = [result["accessors"][primitive["attributes"][name]]
                                   for name in ("JOINTS_0", "WEIGHTS_0")]
                for accessor in (weights, joints):
                    self.assertEqual(accessor["componentType"], 5121)
                    self.assertEqual(accessor["count"],
                                     result["accessors"][primitive["attributes"]["POSITION"]]["count"])
                self.assertTrue(weights["normalized"])
                view = result["bufferViews"][weights["bufferView"]]
                data = np.frombuffer(motion.bin, "u1", count=view["byteLength"], offset=view["byteOffset"])
                np.testing.assert_array_equal(data.reshape(-1, 4).sum(axis=1), 255)

    def test_bow_idle_and_blink_in_blender(self):
        animated = import_asset(OUTPUT)
        self.assertEqual(set(bpy.data.actions.keys()), {"Bow", "Idle_Breath", "Blink"})
        objects = bpy.context.scene.objects
        body = next(obj for obj in objects if obj.name.startswith("tripo"))
        coat = objects["Black tailcoat body with split tails"]
        eyes = [objects["Black button eye L"], objects["Black button eye R"]]
        show(animated, {})
        graph = evaluate(animated, 0)
        rest, rest_coat = world_mesh(body, graph), world_mesh(coat, graph)
        open_height = [np.ptp(world_mesh(eye, graph)[:, 2]) for eye in eyes]
        self.assertAlmostEqual(float(rest[:, 2].min()), 0, places=4)
        show(animated, {"Bow": 0})
        graph = evaluate(animated, 1.15)
        bowed, bowed_coat = world_mesh(body, graph), world_mesh(coat, graph)
        feet = rest[:, 2] < .08
        np.testing.assert_allclose(bowed[feet], rest[feet], atol=1e-5)
        self.assertLess(float(bowed[rest[:, 2] > .85, 1].mean()), -.29)
        self.assertGreater(np.linalg.norm(bowed_coat - rest_coat, axis=1).max(), .12)
        np.testing.assert_allclose(world_mesh(body, evaluate(animated, 2.5)), rest, atol=2e-5)
        show(animated, {"Idle_Breath": 0, "Blink": 1.85})
        graph = evaluate(animated, 2.01)
        self.assertGreater(float(world_mesh(body, graph)[:, 2].max() - rest[:, 2].max()), .006)
        for eye, height in zip(eyes, open_height, strict=True):
            self.assertLess(np.ptp(world_mesh(eye, graph)[:, 2]), .2 * height)
        graph = evaluate(animated, 2.25)
        for eye, height in zip(eyes, open_height, strict=True):
            self.assertGreater(np.ptp(world_mesh(eye, graph)[:, 2]), .95 * height)
        np.testing.assert_allclose(world_mesh(body, evaluate(animated, 4)), rest, atol=2e-5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
