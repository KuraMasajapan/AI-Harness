from copy import deepcopy
from pathlib import Path
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]
BUILD = runpy.run_path(str(ROOT / "deliveries/musan/outfit-variations/build.py"))
OUTFITS = (
    ("midnight-service", "294B73", "D7BF94"),
    ("garden-reception", "366555", "E6A94D"),
    ("ivory-gala", "E0D1B7", "852C47"),
)


class MusanOutfitTests(unittest.TestCase):
    def test_space_glbs_keep_the_source_mesh_and_only_redress_the_butler(self):
        source, source_bin = BUILD["read_glb"](BUILD["SOURCE"])
        for slug, coat, bow in OUTFITS:
            with self.subTest(outfit=slug):
                path = BUILD["model_path"](slug)
                self.assertLessEqual(path.stat().st_size, 10_000_000)
                document, binary = BUILD["read_glb"](path)
                self.assertEqual(binary, source_bin)
                self.assertEqual(document["nodes"], source["nodes"])
                self.assertFalse(any("uri" in item for key in ("buffers", "images") for item in document[key]))
                expected = deepcopy(source)
                by_name = {}
                for node in document["nodes"]:
                    mesh = node["mesh"]
                    for index, primitive in enumerate(document["meshes"][mesh]["primitives"]):
                        original = source["meshes"][mesh]["primitives"][index]
                        original_material = expected["materials"][original["material"]]
                        material = document["materials"][primitive["material"]]
                        by_name[node["name"]] = material
                        if original_material["name"] in BUILD["BY_MATERIAL"]:
                            self.assertNotEqual(material, original_material)
                        else:
                            compatible_material = deepcopy(original_material)
                            if compatible_material.get("normalTexture", {}).get("texCoord") == -1:
                                del compatible_material["normalTexture"]
                            self.assertEqual(material, compatible_material)
                        expected["meshes"][mesh]["primitives"][index]["material"] = primitive["material"]
                expected["materials"] = document["materials"]
                self.assertEqual(document, expected)
                for node, color in (
                    ("Black tailcoat body with split tails", coat),
                    ("Pinched satin bow wing", bow),
                    ("Pinched satin bow wing.001", bow),
                    ("Wrapped satin knot", bow),
                ):
                    self.assertEqual(
                        by_name[node]["pbrMetallicRoughness"]["baseColorFactor"],
                        BUILD["linear_rgba"](color),
                    )
