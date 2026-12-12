#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
VERSION="${1:-v1.1.0}"
DIST="${DIST_DIR:-$ROOT/dist}"
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT

mkdir -p "$DIST"

# 1. Per-component KDE Store archives
tar -czf "$DIST/Helios-Global-Theme.tar.gz" -C "$ROOT/look-and-feel" org.daniel.helios
tar -czf "$DIST/Selene-Global-Theme.tar.gz" -C "$ROOT/look-and-feel" org.daniel.selene
tar -czf "$DIST/Helios-Plasma-Style.tar.gz" -C "$ROOT/plasma-style" Helios
tar -czf "$DIST/Selene-Plasma-Style.tar.gz" -C "$ROOT/plasma-style" Lunarpunk
tar -czf "$DIST/Helios-Wallpapers.tar.gz" -C "$ROOT/wallpapers" Helios
tar -czf "$DIST/Selene-Wallpapers.tar.gz" -C "$ROOT/wallpapers" Lunarpunk
cp "$ROOT/color-schemes/HeliosSolarpunk.colors" "$DIST/"
cp "$ROOT/color-schemes/LunarpunkDark.colors" "$DIST/"
if [ -f "$ROOT/extras/libreoffice/build-libreoffice-theme.py" ]; then
  python3 "$ROOT/extras/libreoffice/build-libreoffice-theme.py" -o "$ROOT/extras/libreoffice/helios-selene-libreoffice.oxt"
  cp "$ROOT/extras/libreoffice/helios-selene-libreoffice.oxt" "$DIST/Helios-Selene-LibreOffice.oxt"
fi

# 2. Standalone Bundle: Helios Only (Solarpunk Light)
H_DIR="$STAGE/Helios-Solarpunk-$VERSION"
mkdir -p "$H_DIR"/{look-and-feel,plasma-style,color-schemes,wallpapers,icons,extras/konsole,extras/starship,extras/eza,extras/panel-colorizer,extras/shell}
cp -a "$ROOT/look-and-feel/org.daniel.helios" "$H_DIR/look-and-feel/"
cp -a "$ROOT/plasma-style/Helios" "$H_DIR/plasma-style/"
cp -a "$ROOT/color-schemes/HeliosSolarpunk.colors" "$H_DIR/color-schemes/"
cp -a "$ROOT/wallpapers/Helios" "$H_DIR/wallpapers/"
cp -a "$ROOT/icons/helios-sun-idle.svg" "$ROOT/icons/helios-sun-active.svg" "$H_DIR/icons/"
cp -a "$ROOT/extras/konsole/Helios.colorscheme" "$ROOT/extras/konsole/Helios.profile" "$H_DIR/extras/konsole/"
cp -a "$ROOT/extras/starship/starship-helios.toml" "$H_DIR/extras/starship/"
cp -a "$ROOT/extras/shell/prompt.sh" "$H_DIR/extras/shell/"
cp -a "$ROOT/extras/eza/theme-helios.yml" "$H_DIR/extras/eza/"
cp -a "$ROOT/extras/panel-colorizer/Helios Glass Bar" "$ROOT/extras/panel-colorizer/Helios Dock" "$H_DIR/extras/panel-colorizer/"
cp -a "$ROOT/LICENSE" "$ROOT/README.md" "$H_DIR/"
mkdir -p "$H_DIR/docs"
cp -a "$ROOT/docs/INSTALLATION.md" "$ROOT/docs/KDE_STORE_PUBLISH.md" \
      "$ROOT/docs/SOLAR_LUNAR_CYCLE.md" "$H_DIR/docs/"
cat > "$H_DIR/install-helios.sh" << 'INST_H'
#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$HOME/.local/share/plasma/look-and-feel" \
         "$HOME/.local/share/plasma/desktoptheme" \
         "$HOME/.local/share/color-schemes" \
         "$HOME/.local/share/wallpapers" \
         "$HOME/.local/share/icons" \
         "$HOME/.local/share/konsole" \
         "$HOME/.config/eza" \
         "$HOME/.config/panel-colorizer/presets"
cp -a "$ROOT/look-and-feel/." "$HOME/.local/share/plasma/look-and-feel/"
cp -a "$ROOT/plasma-style/." "$HOME/.local/share/plasma/desktoptheme/"
cp -a "$ROOT/color-schemes/." "$HOME/.local/share/color-schemes/"
cp -a "$ROOT/wallpapers/." "$HOME/.local/share/wallpapers/"
cp -a "$ROOT/icons/." "$HOME/.local/share/icons/"
cp -a "$ROOT/extras/konsole/." "$HOME/.local/share/konsole/"
cp -a "$ROOT/extras/starship/starship-helios.toml" "$HOME/.config/starship-helios.toml"
mkdir -p "$HOME/.config/helios-selene"
cp -a "$ROOT/extras/shell/prompt.sh" "$HOME/.config/helios-selene/"
ln -sfnT "../starship-helios.toml" "$HOME/.config/helios-selene/starship.toml"
cp -a "$ROOT/extras/eza/theme-helios.yml" "$HOME/.config/eza/theme-helios.yml"
cp -a "$ROOT/extras/panel-colorizer/." "$HOME/.config/panel-colorizer/presets/"
echo "Helios (Solarpunk Light) installed! Select 'Helios (Solarpunk)' in System Settings -> Global Theme."
INST_H
chmod +x "$H_DIR/install-helios.sh"
tar -czf "$DIST/Helios-Solarpunk-Complete-$VERSION.tar.gz" -C "$STAGE" "Helios-Solarpunk-$VERSION"

# 3. Standalone Bundle: Selene Only (Lunarpunk Dark)
S_DIR="$STAGE/Selene-Lunarpunk-$VERSION"
mkdir -p "$S_DIR"/{look-and-feel,plasma-style,color-schemes,wallpapers,icons,extras/konsole,extras/starship,extras/eza,extras/panel-colorizer,extras/shell}
cp -a "$ROOT/look-and-feel/org.daniel.selene" "$S_DIR/look-and-feel/"
cp -a "$ROOT/plasma-style/Lunarpunk" "$S_DIR/plasma-style/"
cp -a "$ROOT/color-schemes/LunarpunkDark.colors" "$S_DIR/color-schemes/"
cp -a "$ROOT/wallpapers/Lunarpunk" "$S_DIR/wallpapers/"
cp -a "$ROOT/icons/lunarpunk-moon-idle.svg" "$ROOT/icons/lunarpunk-moon-active.svg" "$S_DIR/icons/"
cp -a "$ROOT/extras/konsole/Lunarpunk.colorscheme" "$ROOT/extras/konsole/Lunarpunk.profile" "$S_DIR/extras/konsole/"
cp -a "$ROOT/extras/starship/starship-selene.toml" "$S_DIR/extras/starship/"
cp -a "$ROOT/extras/shell/prompt.sh" "$S_DIR/extras/shell/"
cp -a "$ROOT/extras/eza/theme-selene.yml" "$S_DIR/extras/eza/"
cp -a "$ROOT/extras/panel-colorizer/Lunarpunk Glass Bar" "$ROOT/extras/panel-colorizer/Lunarpunk Dock" "$S_DIR/extras/panel-colorizer/"
cp -a "$ROOT/LICENSE" "$ROOT/README.md" "$S_DIR/"
mkdir -p "$S_DIR/docs"
cp -a "$ROOT/docs/INSTALLATION.md" "$ROOT/docs/KDE_STORE_PUBLISH.md" \
      "$ROOT/docs/SOLAR_LUNAR_CYCLE.md" "$S_DIR/docs/"
cat > "$S_DIR/install-selene.sh" << 'INST_S'
#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$HOME/.local/share/plasma/look-and-feel" \
         "$HOME/.local/share/plasma/desktoptheme" \
         "$HOME/.local/share/color-schemes" \
         "$HOME/.local/share/wallpapers" \
         "$HOME/.local/share/icons" \
         "$HOME/.local/share/konsole" \
         "$HOME/.config/eza" \
         "$HOME/.config/panel-colorizer/presets"
cp -a "$ROOT/look-and-feel/." "$HOME/.local/share/plasma/look-and-feel/"
cp -a "$ROOT/plasma-style/." "$HOME/.local/share/plasma/desktoptheme/"
cp -a "$ROOT/color-schemes/." "$HOME/.local/share/color-schemes/"
cp -a "$ROOT/wallpapers/." "$HOME/.local/share/wallpapers/"
cp -a "$ROOT/icons/." "$HOME/.local/share/icons/"
cp -a "$ROOT/extras/konsole/." "$HOME/.local/share/konsole/"
cp -a "$ROOT/extras/starship/starship-selene.toml" "$HOME/.config/starship-selene.toml"
mkdir -p "$HOME/.config/helios-selene"
cp -a "$ROOT/extras/shell/prompt.sh" "$HOME/.config/helios-selene/"
ln -sfnT "../starship-selene.toml" "$HOME/.config/helios-selene/starship.toml"
cp -a "$ROOT/extras/eza/theme-selene.yml" "$HOME/.config/eza/theme-selene.yml"
cp -a "$ROOT/extras/panel-colorizer/." "$HOME/.config/panel-colorizer/presets/"
echo "Selene (Lunarpunk Dark) installed! Select 'Selene (Lunarpunk)' in System Settings -> Global Theme."
INST_S
chmod +x "$S_DIR/install-selene.sh"
tar -czf "$DIST/Selene-Lunarpunk-Complete-$VERSION.tar.gz" -C "$STAGE" "Selene-Lunarpunk-$VERSION"

# 4. Combined Dual-Mode Bundle: Helios & Selene Complete Suite
BOTH_DIR="$STAGE/Helios-Selene-Suite-$VERSION"
mkdir -p "$BOTH_DIR/docs"
cp -a "$ROOT/look-and-feel" "$ROOT/plasma-style" "$ROOT/color-schemes" "$ROOT/wallpapers" \
      "$ROOT/icons" "$ROOT/extras" "$ROOT/po" "$ROOT/assets" \
      "$ROOT/install.sh" "$ROOT/README.md" "$ROOT/LICENSE" "$BOTH_DIR/"
cp -a "$ROOT/docs/INSTALLATION.md" "$ROOT/docs/KDE_STORE_PUBLISH.md" \
      "$ROOT/docs/SHOWCASE.md" "$ROOT/docs/SOLAR_LUNAR_CYCLE.md" "$BOTH_DIR/docs/"
find "$BOTH_DIR" -name "__pycache__" -type d -exec rm -rf {} +
tar -czf "$DIST/Helios-Selene-Suite-Complete-$VERSION.tar.gz" -C "$STAGE" "Helios-Selene-Suite-$VERSION"

echo "Built all standalone and combined bundles in $DIST:"
ls -lh "$DIST"
