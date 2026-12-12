#!/usr/bin/env python3
"""Build the Helios & Selene LibreOffice theme + SVG icon set extension (.oxt).

Generates:
  - Theme.xcu   (Helios Solarpunk & Selene Lunarpunk UI + document + BasicIDE color schemes)
  - Paths.xcu   (Registers %origin%/iconsets for custom SVG icon packs)
  - iconsets/images_helios_svg.zip  (Recolored Breeze SVG icon pack in Helios Solarpunk palette)
  - iconsets/images_selene_svg.zip  (Recolored Breeze SVG icon pack in Selene Lunarpunk palette)
  - description.xml & META-INF/manifest.xml
  - Packaged into a single installable .oxt extension archive.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

EXTENSION_ID = "org.daniel.helios-selene.libreoffice"
EXTENSION_VERSION = "1.0.0"

# Candidate directories where LibreOffice ships Breeze SVG icon packs
ICON_SEARCH_DIRS = [
    Path("/usr/lib64/libreoffice/share/config"),
    Path("/usr/lib/libreoffice/share/config"),
    Path("/usr/share/libreoffice/share/config"),
    Path("/opt/libreoffice/share/config"),
]


def hex_to_lo_int(hex_color: str) -> int:
    """Convert #RRGGBB to LibreOffice 24-bit integer color value."""
    h = hex_color.lstrip("#")
    if len(h) != 6:
        raise ValueError(f"Expected 6-digit hex color, got {hex_color!r}")
    return int(h, 16)


# Color definitions aligned 1:1 with color-schemes/HeliosSolarpunk.colors & LunarpunkDark.colors
COLOR_SCHEMES: dict[str, dict[str, str | tuple[str, bool]]] = {
    "Helios Solarpunk": {
        # Document & Canvas
        "DocColor": "#f6f3ea",              # Soft Linen (warm parchment paper)
        "DocBoundaries": "#ccc5b5",
        "AppBackground": "#e9e3d3",         # Warm Parchment canvas
        "TableBoundaries": "#c8c0ae",
        "FontColor": "#1e2a23",             # Forest Charcoal
        "Links": ("#156c52", True),
        "LinksVisited": ("#7c4d9e", True),
        "Spell": "#b93830",
        "Grammar": "#156c52",
        "SmartTags": "#d97706",
        "Shadow": ("#d0c8b4", True),
        # Writer
        "WriterTextGrid": "#d5cebc",
        "WriterBaselineGrid": "#d5cebc",
        "WriterFieldShadings": ("#e4ddc9", True),
        "WriterIdxShadings": ("#e4ddc9", True),
        "WriterDirectCursor": ("#1e7a56", True),
        "WriterSectionBoundaries": "#c8c0ae",
        "WriterHeaderFooterMark": "#1e7a56",
        "WriterPageBreaks": "#d97706",
        "WriterNonPrintChars": "#1e7a56",
        # HTML
        "HTMLSGML": "#1e7a56",
        "HTMLComment": "#5f7066",
        "HTMLKeyword": "#156c52",
        "HTMLUnknown": "#1e2a23",
        # Calc
        "CalcGrid": "#ded7c5",
        "CalcCellFocus": "#1e7a56",
        "CalcDBFocus": "#d97706",
        "CalcPageBreak": "#5f7066",
        "CalcPageBreakManual": "#1e7a56",
        "CalcPageBreakAutomatic": "#8c9890",
        "CalcHiddenColRow": ("#d97706", True),
        "CalcTextOverflow": ("#b93830", True),
        "CalcComments": "#d97706",
        "CalcDetective": "#156c52",
        "CalcDetectiveError": "#b93830",
        "CalcReference": "#b93830",
        "CalcNotesBackground": "#f3e8c8",
        "CalcValue": "#156c52",
        "CalcFormula": "#16804a",
        "CalcText": "#1e2a23",
        "CalcProtectedBackground": "#eae3d1",
        # Draw / Impress
        "DrawGrid": "#c8c0ae",
        # Authors (track changes / comments)
        "Author1": "#1e7a56",
        "Author2": "#d97706",
        "Author3": "#156c52",
        "Author4": "#7c4d9e",
        "Author5": "#b93830",
        "Author6": "#16804a",
        "Author7": "#b4680c",
        "Author8": "#2c7a7b",
        "Author9": "#5f7066",
        # BASIC IDE
        "BASICEditor": "#f6f3ea",
        "BASICIdentifier": "#156c52",
        "BASICComment": "#5f7066",
        "BASICNumber": "#b4680c",
        "BASICString": "#7c4d9e",
        "BASICOperator": "#1e2a23",
        "BASICKeyword": "#1e7a56",
        "BASICError": "#b93830",
        # SQL
        "SQLIdentifier": "#156c52",
        "SQLNumber": "#b4680c",
        "SQLString": "#7c4d9e",
        "SQLOperator": "#1e2a23",
        "SQLKeyword": "#1e7a56",
        "SQLParameter": "#16804a",
        "SQLComment": "#5f7066",
        # Application UI Chrome (LibreOffice 25.2+ Appearance Theme)
        "WindowColor": "#f3efe4",           # Warm Parchment
        "WindowTextColor": "#1e2a23",       # Forest Charcoal
        "BaseColor": "#f6f3ea",             # Soft Linen
        "ButtonColor": "#e8e2d1",
        "ButtonTextColor": "#1e2a23",
        "AccentColor": "#1e7a56",           # Botanical Green
        "DisabledColor": "#ccc5b5",
        "DisabledTextColor": "#8c9890",
        "ShadowColor": "#d0c8b4",
        "SeparatorColor": "#d8d0be",
        "FaceColor": "#ede8da",
        "ActiveColor": "#1e7a56",
        "ActiveTextColor": "#f8f6ee",
        "ActiveBorderColor": "#1e7a56",
        "FieldColor": "#f6f3ea",
        "MenuBarColor": "#ede8da",
        "MenuBarTextColor": "#1e2a23",
        "MenuBarHighlightColor": "#1e7a56",
        "MenuBarHighlightTextColor": "#f8f6ee",
        "MenuColor": "#f6f3ea",
        "MenuTextColor": "#1e2a23",
        "MenuHighlightColor": "#1e7a56",
        "MenuHighlightTextColor": "#f8f6ee",
        "MenuBorderColor": "#d0c8b4",
        "InactiveColor": "#e6e0d0",
        "InactiveTextColor": "#5f7066",
        "InactiveBorderColor": "#ccc5b5",
    },
    "Selene Lunarpunk": {
        # Document & Canvas
        "DocColor": "#131724",              # Deep Slate (comfortable dark canvas)
        "DocBoundaries": "#28324a",
        "AppBackground": "#0b0e17",         # Midnight Abyss
        "TableBoundaries": "#2a3550",
        "FontColor": "#d8e1f0",             # Moonlit Silver
        "Links": ("#38bdf8", True),
        "LinksVisited": ("#a78bfa", True),
        "Spell": "#f87171",
        "Grammar": "#2dd4bf",
        "SmartTags": "#fbbf24",
        "Shadow": ("#07090f", True),
        # Writer
        "WriterTextGrid": "#252e45",
        "WriterBaselineGrid": "#252e45",
        "WriterFieldShadings": ("#1d263b", True),
        "WriterIdxShadings": ("#1d263b", True),
        "WriterDirectCursor": ("#2dd4bf", True),
        "WriterSectionBoundaries": "#2a3550",
        "WriterHeaderFooterMark": "#2dd4bf",
        "WriterPageBreaks": "#a78bfa",
        "WriterNonPrintChars": "#2dd4bf",
        # HTML
        "HTMLSGML": "#2dd4bf",
        "HTMLComment": "#7d8ba6",
        "HTMLKeyword": "#38bdf8",
        "HTMLUnknown": "#d8e1f0",
        # Calc
        "CalcGrid": "#222b40",
        "CalcCellFocus": "#2dd4bf",
        "CalcDBFocus": "#a78bfa",
        "CalcPageBreak": "#7d8ba6",
        "CalcPageBreakManual": "#2dd4bf",
        "CalcPageBreakAutomatic": "#505d78",
        "CalcHiddenColRow": ("#fbbf24", True),
        "CalcTextOverflow": ("#f87171", True),
        "CalcComments": "#fbbf24",
        "CalcDetective": "#38bdf8",
        "CalcDetectiveError": "#f87171",
        "CalcReference": "#f87171",
        "CalcNotesBackground": "#23293f",
        "CalcValue": "#38bdf8",
        "CalcFormula": "#34d399",
        "CalcText": "#d8e1f0",
        "CalcProtectedBackground": "#1a2033",
        # Draw / Impress
        "DrawGrid": "#2e3a54",
        # Authors (track changes / comments)
        "Author1": "#2dd4bf",
        "Author2": "#a78bfa",
        "Author3": "#38bdf8",
        "Author4": "#fbbf24",
        "Author5": "#f87171",
        "Author6": "#34d399",
        "Author7": "#c084fc",
        "Author8": "#67e8f9",
        "Author9": "#94a3b8",
        # BASIC IDE
        "BASICEditor": "#0d1019",
        "BASICIdentifier": "#38bdf8",
        "BASICComment": "#7d8ba6",
        "BASICNumber": "#fbbf24",
        "BASICString": "#a78bfa",
        "BASICOperator": "#d8e1f0",
        "BASICKeyword": "#2dd4bf",
        "BASICError": "#f87171",
        # SQL
        "SQLIdentifier": "#38bdf8",
        "SQLNumber": "#fbbf24",
        "SQLString": "#a78bfa",
        "SQLOperator": "#d8e1f0",
        "SQLKeyword": "#2dd4bf",
        "SQLParameter": "#34d399",
        "SQLComment": "#7d8ba6",
        # Application UI Chrome (LibreOffice 25.2+ Appearance Theme)
        "WindowColor": "#111521",           # Midnight Indigo
        "WindowTextColor": "#d8e1f0",       # Moonlit Silver
        "BaseColor": "#0d1019",             # Deep Slate
        "ButtonColor": "#1c2235",
        "ButtonTextColor": "#d8e1f0",
        "AccentColor": "#2dd4bf",           # Bioluminescent Cyan
        "DisabledColor": "#1e2436",
        "DisabledTextColor": "#64728e",
        "ShadowColor": "#090c14",
        "SeparatorColor": "#232a40",
        "FaceColor": "#141928",
        "ActiveColor": "#11867c",
        "ActiveTextColor": "#eef8f7",
        "ActiveBorderColor": "#2dd4bf",
        "FieldColor": "#0d1019",
        "MenuBarColor": "#141928",
        "MenuBarTextColor": "#d8e1f0",
        "MenuBarHighlightColor": "#11867c",
        "MenuBarHighlightTextColor": "#eef8f7",
        "MenuColor": "#141928",
        "MenuTextColor": "#d8e1f0",
        "MenuHighlightColor": "#11867c",
        "MenuHighlightTextColor": "#eef8f7",
        "MenuBorderColor": "#252e45",
        "InactiveColor": "#0f131e",
        "InactiveTextColor": "#7d8ba6",
        "InactiveBorderColor": "#1e2538",
    },
}

BASIC_IDE_SCHEMES: dict[str, dict[str, str]] = {
    "Helios Solarpunk": {
        "GenericColor": "#1e2a23",
        "IdentifierColor": "#156c52",
        "NumberColor": "#b4680c",
        "StringColor": "#7c4d9e",
        "CommentColor": "#5f7066",
        "ErrorColor": "#b93830",
        "OperatorColor": "#1e2a23",
        "KeywordColor": "#1e7a56",
        "BackgroundColor": "#f6f3ea",
        "LineHighlightColor": "#eae3d1",
        "LineNumbersColor": "#5f7066",
    },
    "Selene Lunarpunk": {
        "GenericColor": "#d8e1f0",
        "IdentifierColor": "#38bdf8",
        "NumberColor": "#fbbf24",
        "StringColor": "#a78bfa",
        "CommentColor": "#7d8ba6",
        "ErrorColor": "#f87171",
        "OperatorColor": "#d8e1f0",
        "KeywordColor": "#2dd4bf",
        "BackgroundColor": "#0d1019",
        "LineHighlightColor": "#171d2e",
        "LineNumbersColor": "#7d8ba6",
    },
}

# Recoloring tables for Breeze SVG -> Helios Solarpunk & Selene Lunarpunk
HELIOS_SVG_MAP: dict[str, str] = {
    "#232629": "#1e2a23",   # Primary stroke -> Forest Charcoal
    "#2e3132": "#2a3a30",   # Secondary dark -> Deep Moss
    "#292c2f": "#2a3a30",
    "#3daee9": "#1e7a56",   # Breeze Blue -> Botanical Green
    "#22a7f0": "#1e7a56",
    "#19b5fe": "#156c52",
    "#62c1f4": "#2c966c",   # Soft Blue -> Leaf Green
    "#8bd1f7": "#6ec4a0",   # Light Blue -> Mint Leaf
    "#f47750": "#d97706",   # Orange -> Sunlit Amber
    "#fdbc4b": "#e59a24",   # Yellow -> Warm Gold
    "#da4453": "#b93830",   # Red -> Terracotta Crimson
    "#f62459": "#b93830",
    "#f8567f": "#c94a42",
    "#fa86a4": "#d97872",
    "#f73768": "#b93830",
    "#27ae60": "#16804a",   # Green -> Botanical Positive
    "#2ecc71": "#1e8f55",
    "#383e51": "#48584e",
    "#655c6f": "#5f7066",   # Muted -> Sage Gray
    "#768492": "#5f7066",
    "#b3b3b3": "#9ea89f",
    "#bdc3c7": "#aba89b",
    "#d3d3d3": "#d5cebc",
    "#dadfe1": "#ddd6c4",
    "#ffffff": "#f6f3ea",   # Harsh white -> Soft Linen
    "#fff": "#f6f3ea",
}

SELENE_SVG_MAP: dict[str, str] = {
    "#eff0f1": "#d8e1f0",   # Primary light stroke -> Moonlit Silver
    "#fcfcfc": "#d8e1f0",
    "#ffffff": "#e6edf8",
    "#fff": "#e6edf8",
    "#3daee9": "#2dd4bf",   # Breeze Blue -> Bioluminescent Cyan
    "#22a7f0": "#2dd4bf",
    "#19b5fe": "#38bdf8",   # Aurora Sky
    "#62c1f4": "#38bdf8",
    "#8bd1f7": "#7dd3fc",   # Pale Starlight
    "#f47750": "#a78bfa",   # Orange -> Nocturnal Violet
    "#fdbc4b": "#fbbf24",   # Yellow -> Lunar Amber
    "#da4453": "#f87171",   # Red -> Soft Coral Red
    "#f62459": "#f87171",
    "#f8567f": "#fb7185",
    "#fa86a4": "#fda4af",
    "#f73768": "#f87171",
    "#27ae60": "#34d399",   # Green -> Bioluminescent Emerald
    "#2ecc71": "#34d399",
    "#383e51": "#586885",
    "#655c6f": "#7d8ba6",   # Muted -> Twilight Slate
    "#768492": "#7d8ba6",
    "#b3b3b3": "#8a98b5",
    "#bdc3c7": "#95a3bf",
    "#d3d3d3": "#a8b5cf",
    "#dadfe1": "#b8c4dc",
    "#232629": "#141928",   # Dark fill -> Midnight Surface
    "#2e3132": "#1c2235",
    "#292c2f": "#181e2e",
}

HEX_PATTERN = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")


def render_theme_xcu() -> str:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<oor:component-data xmlns:oor="http://openoffice.org/2001/registry"',
        '                    xmlns:xs="http://www.w3.org/2001/XMLSchema"',
        '                    oor:name="UI"',
        '                    oor:package="org.openoffice.Office">',
        '  <node oor:name="ColorScheme">',
        '    <node oor:name="ColorSchemes">',
    ]
    for scheme_name, entries in COLOR_SCHEMES.items():
        lines.append(f'      <node oor:name="{escape(scheme_name)}" oor:op="replace">')
        for key, spec in entries.items():
            if isinstance(spec, tuple):
                hex_val, is_visible = spec
                val_int = hex_to_lo_int(hex_val)
                vis_str = "true" if is_visible else "false"
                lines.append(f'        <node oor:name="{escape(key)}">')
                lines.append(f'          <prop oor:name="Color" oor:type="xs:int"><value>{val_int}</value></prop>')
                lines.append(f'          <prop oor:name="IsVisible" oor:type="xs:boolean"><value>{vis_str}</value></prop>')
                lines.append('        </node>')
            else:
                val_int = hex_to_lo_int(spec)
                lines.append(f'        <node oor:name="{escape(key)}">')
                lines.append(f'          <prop oor:name="Color" oor:type="xs:int"><value>{val_int}</value></prop>')
                lines.append('        </node>')
        lines.append('      </node>')
    lines.extend([
        '    </node>',
        '  </node>',
        '</oor:component-data>',
        '',
    ])
    return "\n".join(lines)


def render_basicide_xcu() -> str:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<oor:component-data xmlns:oor="http://openoffice.org/2001/registry"',
        '                    xmlns:xs="http://www.w3.org/2001/XMLSchema"',
        '                    oor:name="BasicIDE"',
        '                    oor:package="org.openoffice.Office">',
        '  <node oor:name="IDEColorSchemes">',
    ]
    for scheme_name, entries in BASIC_IDE_SCHEMES.items():
        lines.append(f'    <node oor:name="{escape(scheme_name)}" oor:op="replace">')
        for key, hex_val in entries.items():
            val_int = hex_to_lo_int(hex_val)
            lines.append(f'      <node oor:name="{escape(key)}">')
            lines.append(f'        <prop oor:name="Color" oor:type="xs:int"><value>{val_int}</value></prop>')
            lines.append('      </node>')
        lines.append('    </node>')
    lines.extend([
        '  </node>',
        '</oor:component-data>',
        '',
    ])
    return "\n".join(lines)


def render_paths_xcu() -> str:
    return """<?xml version="1.0" encoding="UTF-8"?>
<oor:component-data xmlns:oor="http://openoffice.org/2001/registry"
                    xmlns:xs="http://www.w3.org/2001/XMLSchema"
                    oor:name="Paths"
                    oor:package="org.openoffice.Office">
  <node oor:name="Paths">
    <node oor:name="Iconset" oor:op="fuse">
      <node oor:name="InternalPaths">
        <node oor:name="%origin%/iconsets" oor:op="fuse"/>
      </node>
    </node>
  </node>
</oor:component-data>
"""


def render_manifest_xml(has_icons: bool) -> str:
    entries = [
        '  <manifest:file-entry manifest:media-type="application/vnd.sun.star.configuration-data" manifest:full-path="Theme.xcu"/>',
        '  <manifest:file-entry manifest:media-type="application/vnd.sun.star.configuration-data" manifest:full-path="BasicIDE.xcu"/>',
    ]
    if has_icons:
        entries.append(
            '  <manifest:file-entry manifest:media-type="application/vnd.sun.star.configuration-data" manifest:full-path="Paths.xcu"/>'
        )
    body = "\n".join(entries)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<manifest:manifest xmlns:manifest="http://openoffice.org/2001/manifest">
{body}
</manifest:manifest>
"""


def render_description_xml(has_icon_file: bool) -> str:
    icon_block = ""
    if has_icon_file:
        icon_block = """
  <icon>
    <default xlink:href="icon.svg"/>
  </icon>"""
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<description xmlns="http://openoffice.org/extensions/description/2006"
             xmlns:d="http://openoffice.org/extensions/description/2006"
             xmlns:l="http://libreoffice.org/extensions/description/2011"
             xmlns:xlink="http://www.w3.org/1999/xlink">
  <identifier value="{EXTENSION_ID}"/>
  <version value="{EXTENSION_VERSION}"/>
  <platform value="all"/>
  <dependencies>
    <l:LibreOffice-minimal-version value="25.2" d:name="LibreOffice 25.2"/>
  </dependencies>
  <display-name>
    <name lang="en">Helios &amp; Selene — Solarpunk &amp; Lunarpunk Theme Suite</name>
    <name lang="pt-BR">Helios &amp; Selene — Suíte de Temas Solarpunk &amp; Lunarpunk</name>
  </display-name>
  <extension-description>
    <src xlink:href="pkg-desc/desc_en.txt" lang="en"/>
    <src xlink:href="pkg-desc/desc_pt-BR.txt" lang="pt-BR"/>
  </extension-description>
  <publisher>
    <name xlink:href="https://github.com/dandgabr/helios-selene-kde-theme" lang="en">Daniel (Helios &amp; Selene)</name>
  </publisher>{icon_block}
</description>
"""


def find_breeze_icon_zip(filename: str, custom_dir: Path | None = None) -> Path | None:
    dirs = ([custom_dir] if custom_dir else []) + ICON_SEARCH_DIRS
    for d in dirs:
        candidate = d / filename
        if candidate.is_file():
            return candidate
    return None


def recolor_svg_pack(src_zip: Path, dst_zip: Path, color_map: dict[str, str]) -> int:
    """Recolor all SVG files in src_zip using color_map and write dst_zip."""
    def replace_hex(match: re.Match[str]) -> str:
        raw = match.group(0)
        return color_map.get(raw.lower(), raw)

    recolored = 0
    with zipfile.ZipFile(src_zip, "r") as zin, zipfile.ZipFile(
        dst_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6
    ) as zout:
        for info in zin.infolist():
            data = zin.read(info.filename)
            if info.filename.endswith(".svg"):
                text = data.decode("utf-8", errors="ignore")
                new_text = HEX_PATTERN.sub(replace_hex, text)
                data = new_text.encode("utf-8")
                recolored += 1
            zout.writestr(info, data)
    return recolored


def build_oxt(output_path: Path, icons_dir: Path | None = None, repo_root: Path | None = None) -> dict[str, int | bool]:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    breeze_light = find_breeze_icon_zip("images_breeze_svg.zip", icons_dir)
    breeze_dark = find_breeze_icon_zip("images_breeze_dark_svg.zip", icons_dir)
    has_icons = bool(breeze_light and breeze_dark)

    sun_icon = (repo_root / "icons" / "helios-sun-idle.svg") if repo_root else None
    has_icon_file = bool(sun_icon and sun_icon.is_file())

    stats: dict[str, int | bool] = {
        "has_icons": has_icons,
        "helios_svgs": 0,
        "selene_svgs": 0,
    }

    with tempfile.TemporaryDirectory() as tmp:
        stage = Path(tmp)
        (stage / "META-INF").mkdir()
        (stage / "pkg-desc").mkdir()

        (stage / "Theme.xcu").write_text(render_theme_xcu(), encoding="utf-8")
        (stage / "BasicIDE.xcu").write_text(render_basicide_xcu(), encoding="utf-8")
        (stage / "META-INF" / "manifest.xml").write_text(render_manifest_xml(has_icons), encoding="utf-8")
        (stage / "description.xml").write_text(render_description_xml(has_icon_file), encoding="utf-8")
        (stage / "pkg-desc" / "desc_en.txt").write_text(
            "Helios (Solarpunk Light) and Selene (Lunarpunk Dark) application color schemes, "
            "Basic IDE palettes, and matching SVG icon packs designed for the Helios & Selene KDE Plasma 6 suite.\n",
            encoding="utf-8",
        )
        (stage / "pkg-desc" / "desc_pt-BR.txt").write_text(
            "Esquemas de cores Helios (Solarpunk Claro) e Selene (Lunarpunk Escuro), "
            "paletas para o Basic IDE e pacotes de ícones SVG combinando com a suíte Helios & Selene do KDE Plasma 6.\n",
            encoding="utf-8",
        )

        if has_icon_file and sun_icon:
            shutil.copy2(sun_icon, stage / "icon.svg")

        if has_icons and breeze_light and breeze_dark:
            (stage / "Paths.xcu").write_text(render_paths_xcu(), encoding="utf-8")
            iconsets_dir = stage / "iconsets"
            iconsets_dir.mkdir()
            stats["helios_svgs"] = recolor_svg_pack(
                breeze_light, iconsets_dir / "images_helios_svg.zip", HELIOS_SVG_MAP
            )
            stats["selene_svgs"] = recolor_svg_pack(
                breeze_dark, iconsets_dir / "images_selene_svg.zip", SELENE_SVG_MAP
            )

        with zipfile.ZipFile(output_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zout:
            for path in sorted(stage.rglob("*")):
                if path.is_file():
                    arcname = path.relative_to(stage).as_posix()
                    # Store inner icon zips uncompressed to avoid double-deflate overhead and speed up LO startup
                    compress = zipfile.ZIP_STORED if arcname.endswith(".zip") else zipfile.ZIP_DEFLATED
                    zout.write(path, arcname, compress_type=compress)

    return stats


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build Helios & Selene LibreOffice .oxt theme extension.")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path(__file__).resolve().parent / "helios-selene-libreoffice.oxt",
        help="Output .oxt file path",
    )
    parser.add_argument(
        "--breeze-dir",
        type=Path,
        default=None,
        help="Optional directory containing images_breeze_svg.zip and images_breeze_dark_svg.zip",
    )
    args = parser.parse_args(argv)
    repo_root = Path(__file__).resolve().parent.parent.parent
    stats = build_oxt(args.output, icons_dir=args.breeze_dir, repo_root=repo_root)
    if stats["has_icons"]:
        print(
            f"Built {args.output} with Helios ({stats['helios_svgs']} SVGs) "
            f"& Selene ({stats['selene_svgs']} SVGs) icon packs + color schemes."
        )
    else:
        print(
            f"Built {args.output} with color schemes only "
            "(Breeze SVG packs not found on this machine)."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
