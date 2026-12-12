[← Back to README](../README.md)

# Visual Showcase & Effects Reference

This reference documents every interface surface and visual effect that changes when switching between **Helios (Solarpunk Light)** and **Selene (Lunarpunk Dark)** via `helios-selene`.

**Quick Jump:**
[At-a-Glance Matrix](#at-a-glance-matrix) ·
[1. Full Desktop](#1-full-desktop-overview) ·
[2. Glass Bar & Dock](#2-panel-colorizer-glass-bar--floating-dock) ·
[3. Plasma Shell & Toasts](#3-plasma-shell-surfaces--live-switch-notifications) ·
[4. KDE / Qt Apps & Icons](#4-kde--qt-applications--live-icon-sync) ·
[5. GTK & Portals](#5-gtk3--gtk4--flatpak-portal-sync) ·
[6. Terminal Stack](#6-terminal--shell-stack) ·
[7. LibreOffice](#7-libreoffice-suite--custom-svg-icon-sets) ·
[8. Multi-Aspect Wallpapers](#8-multi-aspect-wallpapers) ·
[9. Custom Sun & Moon SVGs](#9-custom-sun--moon-launcher-svgs)

---

## At-a-Glance Matrix

| Surface | Tier | Helios (Solarpunk Light) | Selene (Lunarpunk Dark) | Live-Switch Mechanism & Fallback |
| :--- | :--- | :--- | :--- | :--- |
| **Desktop & Wallpapers** | Core | Warm sunlit valley (`#f3efe4` sky, botanical hills) | Midnight indigo sky (`#111521`, bioluminescent crescent) | `PlasmaShell.evaluateScript` maps per-monitor aspect ratio live |
| **Top Glass Bar & Dock** | Optional | Frosted parchment (`#f3efe4`, `alpha 0.44` / `0.58`), blur-behind | Translucent indigo (`#111521`, `alpha 0.26` / `0.34`), blur-behind | Panel Colorizer D-Bus preset switch; falls back to native Plasma transparency |
| **Plasma Style & Toasts** | Core | `Helios` Plasma Style + golden Sun SVG notification toast | `Lunarpunk` Plasma Style + Full Moon SVG notification toast | `kwriteconfig6` Look-and-Feel + `notify-send` confirmation |
| **KDE / Qt Apps & Icons** | Core + Recommended | `HeliosSolarpunk.colors` + `Fluent-green-light` icons | `LunarpunkDark.colors` + `Fluent-teal-dark` icons | `plasma-changeicons` before `plasma-apply-colorscheme` + Dolphin D-Bus `view_redisplay`; falls back to `breeze` / `breeze-dark` |
| **GTK3 / GTK4 & Portals** | Optional | `prefer-light` color scheme + light icon theme | `prefer-dark` color scheme + dark icon theme | `gsettings` (`org.gnome.desktop.interface`) + `gtk-3.0`/`gtk-4.0` `settings.ini` |
| **Terminal & Shell Stack** | Optional | `Helios.profile`, amber/emerald Starship prompt, light `eza` | `Lunarpunk.profile`, cyan/violet Starship prompt, dark `eza` | `konsolerc` default profile + symlinked `starship.toml` + `eza/theme.yml` |
| **LibreOffice Suite** | Optional | `Helios Solarpunk` scheme + `helios_svg` toolbar icons | `Selene Lunarpunk` scheme + `selene_svg` toolbar icons | `sync-libreoffice-theme.py` updates `registrymodifications.xcu`; skipped if LibreOffice is absent |

For installation steps of optional companions (Fluent icons, Panel Colorizer, Starship, `eza`, and LibreOffice), see [Installation & Companion Setup](INSTALLATION.md). For CLI commands and automatic scheduling, see [Solar/Lunar Cycle & CLI Reference](SOLAR_LUNAR_CYCLE.md).

---

## 1. Full Desktop Overview

**Tier:** Core (`look-and-feel`, `plasma-style`, `color-schemes`, `wallpapers`)

| Helios (Solarpunk Light) | Selene (Lunarpunk Dark) |
| :---: | :---: |
| ![Helios Solarpunk full KDE Plasma 6 desktop with warm parchment top Glass Bar, sunlit valley wallpaper, and floating bottom dock](../assets/helios-preview.png) | ![Selene Lunarpunk full KDE Plasma 6 desktop with midnight indigo top Glass Bar, crescent moon wallpaper, and floating bottom dock](../assets/selene-preview.png) |

**What changes:** Swaps the wallpaper, Plasma Style, color scheme, icon theme, and Panel Colorizer presets live over D-Bus without restarting `plasmashell`. Both modes preserve ~35–40% open sky contrast behind the top bar so status telemetry and clock typography stay legible.

---

## 2. Panel Colorizer Glass Bar & Floating Dock

**Tier:** Optional — requires [Panel Colorizer](INSTALLATION.md#recommended-companion-packages). If not installed, `helios-selene` skips the D-Bus preset call and uses native Plasma panel transparency.

| Helios (Solarpunk Light) | Selene (Lunarpunk Dark) |
| :---: | :---: |
| ![Close-up of Helios Glass Bar and floating Dock showing warm parchment blur-behind translucency and golden Sun launcher icon](../assets/showcase/helios-panels.png) | ![Close-up of Lunarpunk Glass Bar and floating Dock showing midnight indigo blur-behind translucency and Full Moon launcher icon](../assets/showcase/selene-panels.png) |

**What changes:**
- **Continuous Glass Bar (Top):** `blurBehind: true`, `12px` corner radius, zero widget borders (`widgets.enabled: false`, `border.enabled: false`). Transitions from warm parchment `#f3efe4` (`alpha 0.44`) to midnight indigo `#111521` (`alpha 0.26`).
- **Floating Dock (Bottom):** `blurBehind: true`, `16px` pill radius, updating dock surface tint and icon theme (`Fluent-green-light` vs `Fluent-teal-dark`) together.

---

## 3. Plasma Shell Surfaces & Live-Switch Notifications

**Tier:** Core (`plasma-style/Helios`, `plasma-style/Lunarpunk`, `icons/`)

| Helios (Solarpunk Light) | Selene (Lunarpunk Dark) |
| :---: | :---: |
| ![Helios Plasma notification toast showing warm parchment surface, botanical green progress bar, and golden Sun SVG icon](../assets/showcase/helios-plasma-shell.png) | ![Selene Plasma notification toast showing midnight indigo surface, bioluminescent cyan progress bar, and Full Moon SVG icon](../assets/showcase/selene-plasma-shell.png) |

**What changes:** Plasma Shell popups, OSDs, and notification toasts adapt their surface background (`#f3efe4` vs `#111521`), timeout progress bar accent (`#1e7a56` vs `#2dd4bf`), text foreground (`#1e2a23` vs `#d8e1f0`), and `notify-send` icon (`helios-sun-idle.svg` vs `lunarpunk-moon-idle.svg`).

---

## 4. KDE / Qt Applications & Live Icon Sync

**Tier:** Core (`color-schemes/`) + Recommended ([Fluent Icon Theme](INSTALLATION.md#recommended-companion-packages); falls back cleanly to `breeze` / `breeze-dark`)

| Helios (Solarpunk Light) | Selene (Lunarpunk Dark) |
| :---: | :---: |
| ![Dolphin file manager and KDE System Settings Colors module styled in Helios Solarpunk warm parchment with Fluent-green-light folder icons](../assets/showcase/helios-kde-apps.png) | ![Dolphin file manager and KDE System Settings Colors module styled in Selene Lunarpunk midnight indigo with Fluent-teal-dark folder icons](../assets/showcase/selene-kde-apps.png) |

**What changes:**
- **In-phase icon repaint:** `helios-selene` runs `plasma-changeicons` *before* `plasma-apply-colorscheme` and triggers Dolphin's `view_redisplay` over D-Bus so open KDE/Qt windows repaint icons and surfaces in one pass.
- **Surface separation:** Window chrome (`#f3efe4` / `#111521`) stays visually distinct from view/content panes (`#f6f3ea` / `#0d1019`), with botanical green (`#1e7a56`) or bioluminescent cyan (`#2dd4bf`) focus and selection accents.

---

## 5. GTK3 / GTK4 & Flatpak Portal Sync

**Tier:** Optional — synced automatically when `gsettings` or `~/.config/gtk-{3,4}.0/settings.ini` exist.

| Helios (Solarpunk Light) | Selene (Lunarpunk Dark) |
| :---: | :---: |
| ![GTK dialog styled in Helios light mode with green checkboxes and high-contrast dark text on light surface](../assets/showcase/helios-gtk.png) | ![GTK dialog styled in Selene dark mode with cyan checkboxes and moonlit text on dark surface](../assets/showcase/selene-gtk.png) |

**What changes:** Updates `org.gnome.desktop.interface color-scheme` (`prefer-light` / `prefer-dark`), `icon-theme`, and `gtk-application-prefer-dark-theme` so GTK3, GTK4, libadwaita, browsers, and Flatpak apps follow the active mode.

---

## 6. Terminal & Shell Stack

**Tier:** Optional — see [Konsole and the Starship prompt](INSTALLATION.md#konsole-and-the-starship-prompt) to enable `prompt.sh --tools` in Bash or Zsh.

| Helios (Solarpunk Light) | Selene (Lunarpunk Dark) |
| :---: | :---: |
| ![Konsole running Helios profile with warm parchment background, amber and emerald Starship prompt, eza file icons, and bat syntax highlighting](../assets/showcase/helios-terminal.png) | ![Konsole running Lunarpunk profile with deep indigo background, cyan and violet Starship prompt, eza file icons, and bat syntax highlighting](../assets/showcase/selene-terminal.png) |

**What changes:**
- **Konsole:** Switches default profile between `Helios.profile` (`Helios.colorscheme`) and `Lunarpunk.profile` (`Lunarpunk.colorscheme`) when a Helios/Selene profile is the active default.
- **Starship prompt:** Repoints `~/.config/helios-selene/starship.toml` to `starship-helios.toml` (sun glyph, amber/emerald/terracotta) or `starship-selene.toml` (moon glyph, cyan/violet/amber) on the next prompt.
- **`eza` & `bat`:** Copies `theme-helios.yml` or `theme-selene.yml` to `~/.config/eza/theme.yml` for matched directory/file coloring alongside `bat` syntax highlighting.

---

## 7. LibreOffice Suite & Custom SVG Icon Sets

**Tier:** Optional — requires LibreOffice 25.2+ with `extras/libreoffice/helios-selene-libreoffice.oxt` installed by `./install.sh`.

| Helios (Solarpunk Light) | Selene (Lunarpunk Dark) |
| :---: | :---: |
| ![LibreOffice Writer styled with Helios Solarpunk Application Color Scheme, warm parchment page and chrome, and custom helios_svg toolbar icons](../assets/showcase/helios-libreoffice.png) | ![LibreOffice Writer styled with Selene Lunarpunk Application Color Scheme, midnight indigo canvas, moonlit silver text, and custom selene_svg toolbar icons](../assets/showcase/selene-libreoffice.png) |

**What changes:** `sync-libreoffice-theme.py` switches LibreOffice's internal Appearance mode (`Light` / `Dark`), Application Color Scheme (`Helios Solarpunk` / `Selene Lunarpunk`), Basic IDE syntax palette, and custom SVG icon theme (`helios_svg` / `selene_svg`, falling back to `breeze_svg` / `breeze_dark_svg` if the extension is not installed).

---

## 8. Multi-Aspect Wallpapers

**Tier:** Core — `helios-selene` inspects each screen's geometry via `org.kde.PlasmaShell.evaluateScript` and assigns the matching aspect ratio automatically (see [Multi-Monitor Wallpaper Mapping](SOLAR_LUNAR_CYCLE.md#multi-monitor-wallpaper-mapping)).

### Standard 16:9 (`1920×1080`)

| Helios (`1920×1080`) | Selene (`1920×1080`) |
| :---: | :---: |
| ![Helios Solarpunk 1920x1080 16:9 wallpaper](../wallpapers/Helios/contents/images/1920x1080.png) | ![Selene Lunarpunk 1920x1080 16:9 wallpaper](../wallpapers/Lunarpunk/contents/images/1920x1080.png) |

### Horizontal Ultrawide 21:9 (`2560×1080`)

| Helios (`2560×1080`) | Selene (`2560×1080`) |
| :---: | :---: |
| ![Helios Solarpunk 2560x1080 ultrawide wallpaper](../wallpapers/Helios/contents/images/2560x1080.png) | ![Selene Lunarpunk 2560x1080 ultrawide wallpaper](../wallpapers/Lunarpunk/contents/images/2560x1080.png) |

### Vertical Portrait (`1080×2560`)

| Helios (`1080×2560`) | Selene (`1080×2560`) |
| :---: | :---: |
| <img src="../wallpapers/Helios/contents/images/1080x2560.png" alt="Helios Solarpunk 1080x2560 vertical wallpaper" width="220"> | <img src="../wallpapers/Lunarpunk/contents/images/1080x2560.png" alt="Selene Lunarpunk 1080x2560 vertical wallpaper" width="220"> |

---

## 9. Custom Sun & Moon Launcher SVGs

**Tier:** Core (`icons/`) — used for the Plasma Application Launcher button (`idle` vs `active` state) and `notify-send` live-switch toasts.

| State | Helios (Sun) | Selene (Moon) |
| :--- | :---: | :---: |
| **Idle** | <img src="../icons/helios-sun-idle.svg" alt="Helios Sun idle SVG icon" width="56"> | <img src="../icons/lunarpunk-moon-idle.svg" alt="Selene Moon idle SVG icon" width="56"> |
| **Active** | <img src="../icons/helios-sun-active.svg" alt="Helios Sun active SVG icon" width="56"> | <img src="../icons/lunarpunk-moon-active.svg" alt="Selene Moon active SVG icon" width="56"> |

---

[← Back to README](../README.md) · [Installation & Companion Setup](INSTALLATION.md) · [Solar/Lunar Cycle & CLI Reference](SOLAR_LUNAR_CYCLE.md)
