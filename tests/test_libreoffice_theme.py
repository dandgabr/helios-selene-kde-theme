import importlib.util
import os
import subprocess
import tempfile
import unittest
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LO_DIR = ROOT / "extras" / "libreoffice"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


build_mod = load_module("build_libreoffice_theme", LO_DIR / "build-libreoffice-theme.py")
sync_mod = load_module("sync_libreoffice_theme", LO_DIR / "sync-libreoffice-theme.py")


class LibreOfficeThemeTest(unittest.TestCase):
    def test_oxt_contains_valid_xml_schemes_and_recolored_svg_icons(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            breeze_dir = tmp_path / "breeze"
            breeze_dir.mkdir()
            for fname, stroke in (
                ("images_breeze_svg.zip", "#232629"),
                ("images_breeze_dark_svg.zip", "#eff0f1"),
            ):
                with zipfile.ZipFile(breeze_dir / fname, "w") as z:
                    z.writestr(
                        "cmd/sc_save.svg",
                        f'<svg xmlns="http://www.w3.org/2000/svg"><path fill="{stroke}" stroke="#3daee9"/></svg>',
                    )

            oxt_path = tmp_path / "test.oxt"
            stats = build_mod.build_oxt(oxt_path, icons_dir=breeze_dir, repo_root=ROOT)
            self.assertTrue(stats["has_icons"])
            self.assertEqual(stats["helios_svgs"], 1)
            self.assertEqual(stats["selene_svgs"], 1)

            with zipfile.ZipFile(oxt_path, "r") as z:
                names = set(z.namelist())
                for required in (
                    "META-INF/manifest.xml",
                    "description.xml",
                    "Theme.xcu",
                    "BasicIDE.xcu",
                    "Paths.xcu",
                    "iconsets/images_helios_svg.zip",
                    "iconsets/images_selene_svg.zip",
                ):
                    self.assertIn(required, names)

                # Validate XML well-formedness
                for xml_file in ("META-INF/manifest.xml", "description.xml", "Theme.xcu", "BasicIDE.xcu", "Paths.xcu"):
                    ET.fromstring(z.read(xml_file))

                theme_text = z.read("Theme.xcu").decode("utf-8")
                self.assertIn('oor:name="Helios Solarpunk"', theme_text)
                self.assertIn('oor:name="Selene Lunarpunk"', theme_text)

                with zipfile.ZipFile(z.open("iconsets/images_helios_svg.zip")) as zh:
                    svg_h = zh.read("cmd/sc_save.svg").decode("utf-8")
                    self.assertIn("#1e2a23", svg_h)
                    self.assertIn("#1e7a56", svg_h)

                with zipfile.ZipFile(z.open("iconsets/images_selene_svg.zip")) as zs:
                    svg_s = zs.read("cmd/sc_save.svg").decode("utf-8")
                    self.assertIn("#d8e1f0", svg_s)
                    self.assertIn("#2dd4bf", svg_s)

    def test_sync_switches_modes_and_respects_custom_user_scheme(self):
        with tempfile.TemporaryDirectory() as tmp:
            profile = Path(tmp) / "user"
            icon_cache = profile / "uno_packages" / "cache" / "iconsets"
            icon_cache.mkdir(parents=True)
            (icon_cache / "images_helios_svg.zip").write_bytes(b"PK")
            (icon_cache / "images_selene_svg.zip").write_bytes(b"PK")

            self.assertTrue(sync_mod.sync_profile(profile, "helios", force=True))
            root = ET.parse(profile / "registrymodifications.xcu").getroot()
            self.assertEqual(
                sync_mod.get_prop_value(root, "/org.openoffice.Office.UI/ColorScheme", "CurrentColorScheme"),
                "Helios Solarpunk",
            )
            self.assertEqual(
                sync_mod.get_prop_value(root, "/org.openoffice.Office.Common/Misc", "SymbolStyle"),
                "helios_svg",
            )
            self.assertEqual(
                sync_mod.get_prop_value(root, "/org.openoffice.Office.Common/Appearance", "LibreOfficeTheme"),
                "1",
            )

            self.assertTrue(sync_mod.sync_profile(profile, "selene"))
            root = ET.parse(profile / "registrymodifications.xcu").getroot()
            self.assertEqual(
                sync_mod.get_prop_value(root, "/org.openoffice.Office.UI/ColorScheme", "CurrentColorScheme"),
                "Selene Lunarpunk",
            )
            self.assertEqual(
                sync_mod.get_prop_value(root, "/org.openoffice.Office.Common/Misc", "SymbolStyle"),
                "selene_svg",
            )

            # Custom user theme should not be overwritten without --force
            sync_mod.set_prop_value(
                root, "/org.openoffice.Office.UI/ColorScheme", "CurrentColorScheme", "My Custom Theme"
            )
            ET.ElementTree(root).write(profile / "registrymodifications.xcu", encoding="UTF-8", xml_declaration=True)
            self.assertFalse(sync_mod.sync_profile(profile, "helios"))
            root = ET.parse(profile / "registrymodifications.xcu").getroot()
            self.assertEqual(
                sync_mod.get_prop_value(root, "/org.openoffice.Office.UI/ColorScheme", "CurrentColorScheme"),
                "My Custom Theme",
            )


if __name__ == "__main__":
    unittest.main()
