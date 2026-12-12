# Installation & Companion Setup

## Prerequisites

- **KDE Plasma 6** (tested on Plasma 6.8 Wayland, Fedora Linux)
- `qdbus-qt6` (or `qt6-qttools`), `python3`, and `systemd --user` (for optional automatic cycle)

## Option 1: Full Suite Install (Recommended)

Installs both Global Themes, Plasma Styles, Color Schemes, multi-aspect Wallpapers, custom Sun/Moon SVGs, Konsole/Starship/`eza` presets, Panel Colorizer presets, the LibreOffice `.oxt` theme & SVG icon extension (if `unopkg` is available), and the `helios-selene` switcher into `~/.local/` and `~/.config/` (no `sudo` required):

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

## Konsole and the Starship prompt

The Helios and Lunarpunk Konsole profiles use your account's default shell. Select one in **Settings → Manage Profiles** to use its terminal colors. Once a themed profile is your default, `helios-selene` sets its counterpart as the default for the next Konsole launch. A custom default profile stays selected.

Re-run the matching installer to replace the early profiles that forced Bash. Fully quit and reopen Konsole after upgrading so it reloads the repaired profiles.

To enable the terminal enhancements, add this line at the end of your interactive startup file. Use `~/.bashrc` for Bash or `${ZDOTDIR:-$HOME}/.zshrc` for Zsh. In Zsh, place the line after Oh My Zsh or any other shell setup.

```sh
[ -r "$HOME/.config/helios-selene/prompt.sh" ] && . "$HOME/.config/helios-selene/prompt.sh" --tools
```

The setup loads the same interactive aliases in Bash and Zsh. With `eza`, `ls`, `ll`, `la` and `lt` list files with color and icons. `bat` or `batcat` highlights `cat` output and provides the default `man` pager when `col` is installed and `MANPAGER` is unset. With `duf`, bare `df` gets a formatted view and commands such as `df -h` still use the system `df`. `grep` and `ip` use automatic color. Place your own aliases below this line to override the defaults. Omit `--tools` to load just the Starship prompt.

Install `starship` to enable the themed prompt. If the file already initializes Starship, replace that initialization with this line so Starship starts once. Open a fresh terminal. Bash and Zsh use the same two palettes. The switcher updates the palette at the next prompt, while the standalone installers select their own palette. The theme stores its active palette at `~/.config/helios-selene/starship.toml` and leaves your general `~/.config/starship.toml` available for other setups.

## LibreOffice Theme & Custom SVG Icons

When LibreOffice 25.2+ (`unopkg`) is installed, `./install.sh` automatically installs `extras/libreoffice/helios-selene-libreoffice.oxt` and deploys `~/.config/helios-selene/sync-libreoffice-theme.py`.

What the extension provides:
- **Application Color Schemes:** `Helios Solarpunk` (warm parchment canvas & chrome) and `Selene Lunarpunk` (midnight indigo canvas & moonlit silver text), plus matched Basic IDE syntax palettes.
- **Custom SVG Toolbar Icon Sets:** `helios_svg` and `selene_svg` (3,932 recolored Breeze-based SVG icons each), falling back cleanly to `breeze_svg` / `breeze_dark_svg` if the extension is not installed.
- **Live Sync Behavior:** Running `helios-selene helios`, `selene`, or `toggle` automatically updates LibreOffice's `registrymodifications.xcu` for the next launch. If you manually select a custom third-party LibreOffice color scheme, `helios-selene` preserves it unless you run `python3 ~/.config/helios-selene/sync-libreoffice-theme.py <mode> --force`.

To install the LibreOffice extension standalone from a GitHub Release without the full suite:

```bash
unopkg add -f Helios-Selene-LibreOffice.oxt
```

You can also install `Helios-Selene-LibreOffice.oxt` via **Tools → Extension Manager** in LibreOffice and select **Helios Solarpunk** or **Selene Lunarpunk** under **Tools → Options → LibreOffice → Appearance**.

## Uninstall

Remove the optional `prompt.sh` line from your shell startup file if you added it. Select your preferred Konsole default profile before removing the Helios and Lunarpunk profiles.

```bash
helios-selene cycle off 2>/dev/null || true
unopkg remove org.daniel.helios-selene.libreoffice 2>/dev/null || true
rm -rf ~/.local/share/plasma/look-and-feel/org.daniel.{helios,selene} \
       ~/.local/share/plasma/desktoptheme/{Helios,Lunarpunk} \
       ~/.local/share/color-schemes/{HeliosSolarpunk,LunarpunkDark}.colors \
       ~/.local/share/wallpapers/{Helios,Lunarpunk} \
       ~/.local/share/icons/{helios-sun,lunarpunk-moon}-{idle,active}.svg \
       ~/.local/bin/helios-selene \
       ~/.local/share/konsole/{Helios,Lunarpunk}.{profile,colorscheme} \
       ~/.config/helios-selene/{prompt.sh,starship.toml,sync-libreoffice-theme.py} \
       ~/.config/starship-{helios,selene}.toml \
       ~/.local/share/applications/helios-selene-toggle.desktop \
       ~/.config/systemd/user/helios-selene-cycle.{service,timer}
systemctl --user daemon-reload
```
