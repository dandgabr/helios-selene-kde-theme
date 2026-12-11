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
         "$HOME/.config/panel-colorizer/presets" \
         "$HOME/.config/systemd/user"

cp -a "$ROOT/look-and-feel/." "$HOME/.local/share/plasma/look-and-feel/"
cp -a "$ROOT/plasma-style/." "$HOME/.local/share/plasma/desktoptheme/"
cp -a "$ROOT/color-schemes/." "$HOME/.local/share/color-schemes/"
cp -a "$ROOT/wallpapers/." "$HOME/.local/share/wallpapers/"
cp -a "$ROOT/icons/." "$HOME/.local/share/icons/"
cp -a "$ROOT/extras/konsole/." "$HOME/.local/share/konsole/"
cp -a "$ROOT/extras/starship/." "$HOME/.config/"
cp -a "$ROOT/extras/eza/." "$HOME/.config/eza/"
cp -a "$ROOT/extras/panel-colorizer/." "$HOME/.config/panel-colorizer/presets/"
cp -a "$ROOT/extras/bin/helios-selene" "$HOME/.local/bin/"
chmod +x "$HOME/.local/bin/helios-selene"
cp -a "$ROOT/extras/systemd/." "$HOME/.config/systemd/user/"
sed "s|__HOME__|$HOME|g" "$ROOT/extras/applications/helios-selene-toggle.desktop" > "$HOME/.local/share/applications/helios-selene-toggle.desktop"

systemctl --user daemon-reload || true
echo "Helios & Selene installed successfully!"
echo "  helios-selene helios                    # Solarpunk Light"
echo "  helios-selene selene                    # Lunarpunk Dark"
echo "  helios-selene toggle                    # 1-click Day/Night toggle"
echo "  helios-selene cycle on 06:30 18:00      # Enable Solar/Lunar auto-cycle"
