"""Guard the Android manifest contract before the Gradle resource linker runs."""
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path


class AndroidManifestTests(unittest.TestCase):
    def test_optional_opencl_libraries_are_application_children(self):
        manifest = Path(__file__).resolve().parents[1] / "android/app/src/main/AndroidManifest.xml"
        root = ET.parse(manifest).getroot()
        ns = "{http://schemas.android.com/apk/res/android}"
        self.assertEqual(root.findall("uses-native-library"), [])
        app = root.find("application")
        self.assertIsNotNone(app)
        libraries = {node.get(ns + "name"): node.get(ns + "required")
                     for node in app.findall("uses-native-library")}
        for name in ("libOpenCL.so", "libOpenCL-car.so", "libOpenCL-pixel.so"):
            self.assertEqual(libraries.get(name), "false")


if __name__ == "__main__":
    unittest.main()
