#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"

mkdir -p "$HOME/.local/share/plasma/look-and-feel" \
         "$HOME/.local/share/plasma/desktoptheme" \
         "$HOME/.local/share/color-schemes" \
         "$HOME/.local/share/wallpapers" \
         "$HOME/.local/share/icons" \
         "$HOME/.local/share/konsole" \
         "$HOME/.local/share/applications" \
         "$HOME/.local/bin" \
         "$HOME/.config/eza" \
         "$HOME/.config/helios-selene" \
         "$HOME/.config/panel-colorizer/presets" \
         "$HOME/.config/systemd/user"

cp -a "$ROOT/look-and-feel/." "$HOME/.local/share/plasma/look-and-feel/"
cp -a "$ROOT/plasma-style/." "$HOME/.local/share/plasma/desktoptheme/"
cp -a "$ROOT/color-schemes/." "$HOME/.local/share/color-schemes/"
cp -a "$ROOT/wallpapers/." "$HOME/.local/share/wallpapers/"
cp -a "$ROOT/icons/." "$HOME/.local/share/icons/"
cp -a "$ROOT/extras/konsole/." "$HOME/.local/share/konsole/"
cp -a "$ROOT/extras/starship/." "$HOME/.config/"
cp -a "$ROOT/extras/shell/prompt.sh" "$HOME/.config/helios-selene/"
if [ -f "$ROOT/extras/libreoffice/sync-libreoffice-theme.py" ]; then
  cp -a "$ROOT/extras/libreoffice/sync-libreoffice-theme.py" "$HOME/.config/helios-selene/"
  chmod +x "$HOME/.config/helios-selene/sync-libreoffice-theme.py"
fi
prompt_config="$HOME/.config/helios-selene/starship.toml"
mode=$(cat "$HOME/.config/helios-selene/mode" 2>/dev/null || true)
if [ "$mode" != helios ] && [ "$mode" != selene ]; then
  case "$(kreadconfig6 --file kdeglobals --group General --key ColorScheme 2>/dev/null || true)" in
    HeliosSolarpunk) mode=helios ;;
    LunarpunkDark) mode=selene ;;
    *) mode= ;;
  esac
fi
if [ -z "$mode" ] && [ ! -e "$prompt_config" ]; then
  mode=selene
fi
if [ -n "$mode" ]; then
  ln -sfnT "../starship-$mode.toml" "$prompt_config"
fi
cp -a "$ROOT/extras/eza/." "$HOME/.config/eza/"
cp -a "$ROOT/extras/panel-colorizer/." "$HOME/.config/panel-colorizer/presets/"
cp -a "$ROOT/extras/bin/helios-selene" "$HOME/.local/bin/"
chmod +x "$HOME/.local/bin/helios-selene"
cp -a "$ROOT/extras/systemd/." "$HOME/.config/systemd/user/"
sed "s|__HOME__|$HOME|g" "$ROOT/extras/applications/helios-selene-toggle.desktop" > "$HOME/.local/share/applications/helios-selene-toggle.desktop"

if command -v systemctl >/dev/null 2>&1; then
  systemctl --user daemon-reload || true
fi

if command -v unopkg >/dev/null 2>&1 && [ -d "$ROOT/extras/libreoffice" ]; then
  lo_oxt="$ROOT/extras/libreoffice/helios-selene-libreoffice.oxt"
  if [ ! -f "$lo_oxt" ] && command -v python3 >/dev/null 2>&1 && [ -f "$ROOT/extras/libreoffice/build-libreoffice-theme.py" ]; then
    python3 "$ROOT/extras/libreoffice/build-libreoffice-theme.py" -o "$lo_oxt" >/dev/null 2>&1 || true
  fi
  if [ -f "$lo_oxt" ]; then
    unopkg add -f "$lo_oxt" >/dev/null 2>&1 || true
  fi
  if [ -n "$mode" ] && command -v python3 >/dev/null 2>&1 && [ -f "$HOME/.config/helios-selene/sync-libreoffice-theme.py" ]; then
    python3 "$HOME/.config/helios-selene/sync-libreoffice-theme.py" "$mode" --force >/dev/null 2>&1 || true
  fi
fi

echo "Helios & Selene installed successfully!"
echo ""
echo "Dependency check (optional tools are skipped safely if not installed):"
check_dep() {
  local label="$1" ok="$2" hint="$3"
  if [ "$ok" = "1" ]; then
    printf "  [OK]       %s\n" "$label"
  else
    printf "  [OPTIONAL] %s — %s\n" "$label" "$hint"
  fi
}

HAS_QDBUS=0; (command -v qdbus6 >/dev/null 2>&1 || command -v qdbus-qt6 >/dev/null 2>&1 || command -v qdbus >/dev/null 2>&1) && HAS_QDBUS=1
HAS_FLUENT_G=0; ([ -d "$HOME/.local/share/icons/Fluent-green-light" ] || [ -d "/usr/share/icons/Fluent-green-light" ]) && HAS_FLUENT_G=1
HAS_FLUENT_T=0; ([ -d "$HOME/.local/share/icons/Fluent-teal-dark" ] || [ -d "/usr/share/icons/Fluent-teal-dark" ]) && HAS_FLUENT_T=1
HAS_PC=0; ([ -d "$HOME/.local/share/plasma/plasmoids/luisbocanegra.panel.colorizer" ] || [ -d "/usr/share/plasma/plasmoids/luisbocanegra.panel.colorizer" ]) && HAS_PC=1
HAS_STARSHIP=0; command -v starship >/dev/null 2>&1 && HAS_STARSHIP=1
HAS_EZA=0; command -v eza >/dev/null 2>&1 && HAS_EZA=1
HAS_LO=0; command -v unopkg >/dev/null 2>&1 && HAS_LO=1

check_dep "qdbus (live wallpaper & panel switching)" "$HAS_QDBUS" "Install qt6-qttools / qdbus6"
check_dep "Fluent-green-light icons (Helios)" "$HAS_FLUENT_G" "Falls back to Breeze if absent (see docs/INSTALLATION.md)"
check_dep "Fluent-teal-dark icons (Selene)" "$HAS_FLUENT_T" "Falls back to Breeze Dark if absent (see docs/INSTALLATION.md)"
check_dep "Panel Colorizer plasmoid" "$HAS_PC" "Optional translucent glass bars (see docs/INSTALLATION.md)"
check_dep "Starship prompt" "$HAS_STARSHIP" "Optional — presets saved to ~/.config/starship-{helios,selene}.toml"
check_dep "eza (modern ls)" "$HAS_EZA" "Optional — presets saved to ~/.config/eza/theme-{helios,selene}.yml"
check_dep "LibreOffice (Helios & Selene .oxt theme + SVG icons)" "$HAS_LO" "Optional — install extras/libreoffice/helios-selene-libreoffice.oxt"

echo ""
case "$(basename "${SHELL:-shell}")" in
  bash) echo 'Optional terminal setup: source ~/.config/helios-selene/prompt.sh --tools at the end of ~/.bashrc.' ;;
  zsh) echo 'Optional terminal setup: source ~/.config/helios-selene/prompt.sh --tools at the end of .zshrc (in $ZDOTDIR or $HOME).' ;;
  *) echo 'Optional terminal setup: see docs/INSTALLATION.md for Bash and Zsh setup.' ;;
esac

echo "Usage:"
echo "  helios-selene helios                    # Solarpunk Light"
echo "  helios-selene selene                    # Lunarpunk Dark"
echo "  helios-selene toggle                    # 1-click Day/Night toggle"
echo "  helios-selene cycle on 06:30 18:00      # Enable Solar/Lunar auto-cycle"
