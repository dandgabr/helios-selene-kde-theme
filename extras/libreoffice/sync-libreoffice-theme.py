#!/usr/bin/env python3
"""Sync LibreOffice internal Appearance theme and SVG icon set with Helios & Selene."""

from __future__ import annotations

import argparse
import os
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

OOR_NS = "http://openoffice.org/2001/registry"
XS_NS = "http://www.w3.org/2001/XMLSchema"
XSI_NS = "http://www.w3.org/2001/XMLSchema-instance"

ET.register_namespace("oor", OOR_NS)
ET.register_namespace("xs", XS_NS)
ET.register_namespace("xsi", XSI_NS)

MODE_CONFIG = {
    "helios": {
        "scheme": "Helios Solarpunk",
        "appearance": "1",      # 1 = Light
        "symbol_style": "helios_svg",
        "fallback_symbol_style": "breeze_svg",
    },
    "selene": {
        "scheme": "Selene Lunarpunk",
        "appearance": "2",      # 2 = Dark
        "symbol_style": "selene_svg",
        "fallback_symbol_style": "breeze_dark_svg",
    },
}

MANAGED_SCHEMES = {
    "",
    "COLOR_SCHEME_LIBREOFFICE_AUTOMATIC",
    "Helios Solarpunk",
    "Selene Lunarpunk",
}


def find_profile_dir(home: Path) -> Path:
    return home / ".config" / "libreoffice" / "4" / "user"


def has_helios_selene_iconsets(profile_dir: Path) -> bool:
    """Return True if our extension's iconsets are deployed in the LibreOffice user profile."""
    uno_pkg = profile_dir / "uno_packages"
    if not uno_pkg.is_dir():
        return False
    return any(uno_pkg.rglob("images_helios_svg.zip")) and any(uno_pkg.rglob("images_selene_svg.zip"))


def get_prop_value(root: ET.Element, oor_path: str, prop_name: str) -> str | None:
    path_attr = f"{{{OOR_NS}}}path"
    name_attr = f"{{{OOR_NS}}}name"
    for item in root.findall("item"):
        if item.get(path_attr) == oor_path:
            for prop in item.findall("prop"):
                if prop.get(name_attr) == prop_name:
                    val = prop.find("value")
                    return (val.text or "") if val is not None else ""
    return None


def set_prop_value(root: ET.Element, oor_path: str, prop_name: str, value: str) -> None:
    path_attr = f"{{{OOR_NS}}}path"
    name_attr = f"{{{OOR_NS}}}name"
    op_attr = f"{{{OOR_NS}}}op"

    for item in root.findall("item"):
        if item.get(path_attr) == oor_path:
            for prop in item.findall("prop"):
                if prop.get(name_attr) == prop_name:
                    val = prop.find("value")
                    if val is None:
                        val = ET.SubElement(prop, "value")
                    val.text = value
                    return

    item = ET.SubElement(root, "item", {path_attr: oor_path})
    prop = ET.SubElement(item, "prop", {name_attr: prop_name, op_attr: "fuse"})
    val = ET.SubElement(prop, "value")
    val.text = value


def sync_profile(profile_dir: Path, mode: str, force: bool = False) -> bool:
    if mode not in MODE_CONFIG:
        raise ValueError(f"Unsupported mode: {mode}")

    xcu_path = profile_dir / "registrymodifications.xcu"
    if not profile_dir.is_dir():
        if not force:
            return False
        profile_dir.mkdir(parents=True, exist_ok=True)

    if xcu_path.is_file():
        tree = ET.parse(xcu_path)
        root = tree.getroot()
    else:
        root = ET.Element(f"{{{OOR_NS}}}items")
        tree = ET.ElementTree(root)

    current_scheme = get_prop_value(root, "/org.openoffice.Office.UI/ColorScheme", "CurrentColorScheme")
    if not force and current_scheme is not None and current_scheme not in MANAGED_SCHEMES:
        # Respect user's custom third-party LibreOffice theme
        return False

    cfg = MODE_CONFIG[mode]
    symbol_style = (
        cfg["symbol_style"] if has_helios_selene_iconsets(profile_dir) else cfg["fallback_symbol_style"]
    )

    set_prop_value(root, "/org.openoffice.Office.Common/Appearance", "LibreOfficeTheme", "1")
    set_prop_value(root, "/org.openoffice.Office.Common/Appearance", "ApplicationAppearance", cfg["appearance"])
    set_prop_value(root, "/org.openoffice.Office.Common/Appearance", "UseOnlyWhiteDocBackground", "false")
    set_prop_value(root, "/org.openoffice.Office.UI/ColorScheme", "CurrentColorScheme", cfg["scheme"])
    set_prop_value(root, "/org.openoffice.Office.Common/Misc", "SymbolStyle", symbol_style)
    set_prop_value(root, "/org.openoffice.Office.BasicIDE/EditorSettings", "ColorScheme", cfg["scheme"])

    fd, tmp_name = tempfile.mkstemp(prefix=".registrymodifications.", suffix=".xcu", dir=str(profile_dir))
    try:
        with os.fdopen(fd, "wb") as f:
            tree.write(f, encoding="UTF-8", xml_declaration=True)
        os.replace(tmp_name, xcu_path)
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise
    return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Sync LibreOffice theme with Helios & Selene mode.")
    parser.add_argument("mode", choices=["helios", "selene"], help="Theme mode to apply")
    parser.add_argument(
        "--profile-dir",
        type=Path,
        default=None,
        help="LibreOffice user profile directory (defaults to ~/.config/libreoffice/4/user)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Apply even if a custom third-party LibreOffice ColorScheme is currently active",
    )
    args = parser.parse_args(argv)
    profile_dir = args.profile_dir or find_profile_dir(Path.home())
    sync_profile(profile_dir, args.mode, force=args.force)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
