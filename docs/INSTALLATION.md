# Installation & Companion Setup

## Prerequisites

- **KDE Plasma 6** (tested on Plasma 6.8 Wayland, Fedora Linux)
- `qdbus-qt6` (or `qt6-qttools`), `python3`, and `systemd --user` (for optional automatic cycle)

## Option 1: Full Suite Install (Recommended)

Installs both Global Themes, Plasma Styles, Color Schemes, multi-aspect Wallpapers, custom Sun/Moon SVGs, Konsole/Starship/`eza` presets, Panel Colorizer presets, and the `helios-selene` switcher into `~/.local/` and `~/.config/` (no `sudo` required):

```bash
git clone https://github.com/dandgabr/helios-selene-kde-theme.git
cd helios-selene-kde-theme
./install.sh
```

Ensure `~/.local/bin` is in your `$PATH`:

```bash
export PATH="$HOME/.local/bin:$PATH"
```

## Option 2: Standalone KDE System Settings Install

If you only want one mode without the switcher or terminal extras, extract the matching archive from `dist/` (or from the GitHub Release assets):

| Component | Target Directory |
| :--- | :--- |
| Global Theme (`Helios-Global-Theme.tar.gz` / `Selene-Global-Theme.tar.gz`) | `~/.local/share/plasma/look-and-feel/` |
| Plasma Style (`Helios-Plasma-Style.tar.gz` / `Selene-Plasma-Style.tar.gz`) | `~/.local/share/plasma/desktoptheme/` |
| Color Scheme (`HeliosSolarpunk.colors` / `LunarpunkDark.colors`) | `~/.local/share/color-schemes/` |
| Wallpapers (`Helios-Wallpapers.tar.gz` / `Selene-Wallpapers.tar.gz`) | `~/.local/share/wallpapers/` |

Then select **Helios (Solarpunk)** or **Selene (Lunarpunk)** in **System Settings → Colors & Themes → Global Theme**.

## Recommended Companion Packages

1. **Icons — [Fluent Icon Theme](https://github.com/vinceliuice/Fluent-icon-theme):**
   ```bash
   git clone --depth 1 https://github.com/vinceliuice/Fluent-icon-theme.git
   ./Fluent-icon-theme/install.sh -d ~/.local/share/icons green
   ./Fluent-icon-theme/install.sh -d ~/.local/share/icons teal
   ```
   Helios uses `Fluent-green-light`; Selene uses `Fluent-teal-dark`.

2. **Panel Styling — [Panel Colorizer](https://github.com/luisbocanegra/plasma-panel-colorizer):**
   Install via *Add Widgets → Get New Widgets* or `kpackagetool6 -t Plasma/Applet -i <plasmoid>`. The `Helios Glass Bar`, `Helios Dock`, `Lunarpunk Glass Bar`, and `Lunarpunk Dock` presets are installed automatically by `./install.sh`.

3. **Typography (Nerd Fonts):**
   Install `UbuntuSans Nerd Font Propo` (UI) and `JetBrainsMono Nerd Font` (Terminal) for full glyph coverage across status widgets, Starship, and `eza`.

4. **Terminal Enhancements (Optional):**
   - [Starship](https://starship.rs/) — uses `~/.config/starship-helios.toml` and `~/.config/starship-selene.toml`
   - [eza](https://github.com/eza-community/eza) — uses `~/.config/eza/theme-helios.yml` and `~/.config/eza/theme-selene.yml`

## Uninstall

```bash
helios-selene cycle off 2>/dev/null || true
rm -rf ~/.local/share/plasma/look-and-feel/org.daniel.{helios,selene} \
       ~/.local/share/plasma/desktoptheme/{Helios,Lunarpunk} \
       ~/.local/share/color-schemes/{HeliosSolarpunk,LunarpunkDark}.colors \
       ~/.local/share/wallpapers/{Helios,Lunarpunk} \
       ~/.local/share/icons/{helios-sun,lunarpunk-moon}-{idle,active}.svg \
       ~/.local/bin/helios-selene \
       ~/.local/share/applications/helios-selene-toggle.desktop \
       ~/.config/systemd/user/helios-selene-cycle.{service,timer}
systemctl --user daemon-reload
```
