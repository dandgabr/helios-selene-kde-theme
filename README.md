# Helios & Selene — Solarpunk & Lunarpunk Theme Suite for KDE Plasma 6

[![KDE Plasma 6](https://img.shields.io/badge/KDE%20Plasma-6.x-1d99f3?style=flat-square&logo=kde&logoColor=white)](https://kde.org/plasma-desktop/)
[![Wayland](https://img.shields.io/badge/Wayland-Ready-2dd4bf?style=flat-square)](https://wayland.freedesktop.org/)
[![License: GPL-3.0](https://img.shields.io/badge/Theme%20License-GPL--3.0--or--later-1e7a56?style=flat-square)](LICENSE)
[![Wallpapers: CC-BY-SA-4.0](https://img.shields.io/badge/Wallpapers-CC--BY--SA--4.0-d97706?style=flat-square)](LICENSE)

**Helios & Selene** is a dual-mode desktop and terminal theme suite for **KDE Plasma 6**, built for long-session visual comfort, flat-glass restraint, and live Day/Night switching without restarting `plasmashell`.

| **Helios** (Solarpunk Light) | **Selene** (Lunarpunk Dark) |
| :---: | :---: |
| ![Helios Solarpunk Preview](assets/helios-preview.png) | ![Selene Lunarpunk Preview](assets/selene-preview.png) |
| Warm parchment surfaces (`#f3efe4`), botanical leaf green (`#1e7a56`), sunlit amber (`#d97706`), and golden Sun launcher icons. | Deep midnight indigo (`#111521`), bioluminescent cyan (`#2dd4bf`), soft moonlit text (`#d8e1f0`), and Full Moon launcher icons. |

> **[Explore every interface and visual effect in the full Visual Showcase →](docs/SHOWCASE.md)** (Glass Bar & Dock blur, Plasma toasts, Dolphin, System Settings, GTK, Konsole/Starship/`eza`, LibreOffice, multi-aspect wallpapers, and Sun/Moon SVGs).

---

## Why Two Modes?

Most light themes use blinding `#FFFFFF` backgrounds that trigger eye strain, while most dark themes clip contrast into flat black. **Helios & Selene** pairs two calibrated palettes designed for visual comfort across changing ambient light:

- **Use one or both:** Install **Helios** standalone, **Selene** standalone, or both together.
- **Zero-restart live switching:** The `helios-selene` CLI transitions color schemes, icon themes, Panel Colorizer glass bars, multi-monitor wallpapers, GTK3/GTK4/Flatpak portals, LibreOffice themes & SVG icons, Konsole, Starship, and `eza` live over D-Bus without restarting `plasmashell`.
- **Optional Solar/Lunar cycle:** Automate day/night transitions on a `systemd --user` timer (`helios-selene cycle on 06:30 18:00`).
- **Internationalized (i18n):** English default with FreeDesktop `.desktop` and `metadata.json` translations, automatic `$LANG` detection in the CLI, and a GNU `gettext` template (`po/helios-selene.pot`).

---

## Color Palettes

| Role | Helios (Solarpunk Light) | Selene (Lunarpunk Dark) |
| :--- | :--- | :--- |
| **Window Background** | `#f3efe4` (Warm Parchment) | `#111521` (Midnight Indigo) |
| **View / Editor Surface** | `#f6f3ea` (Soft Linen) | `#0d1019` (Deep Slate) |
| **Primary Text** | `#1e2a23` (Forest Charcoal) | `#d8e1f0` (Moonlit Silver) |
| **Muted Text** | `#5f7066` (Sage Gray) | `#7d8ba6` (Twilight Slate) |
| **Primary Accent** | `#1e7a56` (Botanical Green) | `#2dd4bf` (Bioluminescent Cyan) |
| **Secondary Accent** | `#d97706` (Sunlit Amber) | `#a78bfa` (Nocturnal Violet) |

---

## Dependencies & Graceful Fallbacks

> [!NOTE]
> **Nothing breaks if optional tools are missing.** The installer never modifies `~/.bashrc`, `~/.zshrc`, or Oh My Zsh, and `helios-selene` automatically detects what is installed on your machine and skips absent optional tools cleanly.

| Dependency | Status | Behavior if Not Installed |
| :--- | :--- | :--- |
| **KDE Plasma 6** (`plasma-apply-colorscheme`, `kwriteconfig6`) | **Required** | Core desktop theme engine |
| **`qdbus6` / `qdbus-qt6`** + **`python3`** | **Required for switcher** | Needed for live wallpaper updates and Solar/Lunar cycle calculation |
| **`Fluent-green-light` & `Fluent-teal-dark` icons** | **Recommended** | Automatically falls back to native `breeze` / `breeze-dark` icons |
| **Panel Colorizer** (Plasma 6 widget) | **Optional** | Skipped cleanly; standard Plasma panel transparency is used |
| **Nerd Fonts** (`UbuntuSans Nerd Font Propo`, `JetBrainsMono Nerd Font`) | **Optional** | Your existing system & terminal fonts are preserved |
| **Konsole / Starship / `eza`** | **Optional** | Optional terminal palettes for the account shell, Bash or Zsh Starship setup, and `eza` |
| **LibreOffice (25.2+)** | **Optional** | Installs `helios-selene-libreoffice.oxt` (Application Color Schemes, Basic IDE palettes, and Helios/Selene SVG icon sets) and syncs with `helios-selene` |
| **`systemd --user`** | **Optional** | Only required for `helios-selene cycle on` (manual toggle works without it) |

---

## Quick Start

### Download Pre-Built Bundles ([Releases](https://github.com/dandgabr/helios-selene-kde-theme/releases/latest))

| Bundle | What's Included | Installer |
| :--- | :--- | :--- |
| **`Helios-Selene-Suite-Complete-v1.1.0.tar.gz`** | Both **Helios** & **Selene** + `helios-selene` 1-click switcher + Solar/Lunar cycle timer + LibreOffice `.oxt` & live sync + all terminal presets | `./install.sh` |
| **`Helios-Solarpunk-Complete-v1.1.0.tar.gz`** | Standalone **Helios (Solarpunk Light)** — Global Theme, Plasma Style, Colors, Wallpapers, Sun SVGs, Konsole/Starship/`eza` | `./install-helios.sh` |
| **`Selene-Lunarpunk-Complete-v1.1.0.tar.gz`** | Standalone **Selene (Lunarpunk Dark)** — Global Theme, Plasma Style, Colors, Wallpapers, Moon SVGs, Konsole/Starship/`eza` | `./install-selene.sh` |

Individual KDE Store component packages (`Global Theme`, `Plasma Style`, `Color Scheme`, `Wallpapers`) and the standalone `Helios-Selene-LibreOffice.oxt` extension are also attached to each release and reproducible via `./build-dist.sh`.

### Or Clone from Source

```bash
git clone https://github.com/dandgabr/helios-selene-kde-theme.git
cd helios-selene-kde-theme
./install.sh
```

For the themed prompt, file listings and manuals in your usual shell, follow the [Bash and Zsh setup](docs/INSTALLATION.md#konsole-and-the-starship-prompt).

Switch modes from a terminal or via the **Toggle Helios / Selene** entry in your application launcher:

```bash
helios-selene helios                    # Switch to Solarpunk Light
helios-selene selene                    # Switch to Lunarpunk Dark
helios-selene toggle                    # 1-click toggle
helios-selene cycle on 06:30 18:00      # Enable automatic Solar/Lunar cycle
helios-selene cycle off                 # Disable automatic cycle
```

---

## Live Switching Architecture

```mermaid
flowchart TD
    Trigger["helios-selene toggle or systemd timer"]

    subgraph Phase1["1. In-Phase Qt / KDE Refresh"]
        direction LR
        Icons["plasma-changeicons"] --> Colors["plasma-apply-colorscheme"] --> Dolphin["Dolphin D-Bus view_redisplay"]
    end

    subgraph Phase2["2. Parallel Live Updates"]
        direction LR
        Panel["Panel Colorizer D-Bus Preset"]
        Wallpapers["PlasmaShell Wallpapers"]
        Apps["GTK, LibreOffice, Konsole, Starship, eza"]
    end

    Trigger --> Phase1
    Trigger --> Phase2

    classDef trigger fill:#1e7a56,stroke:#2dd4bf,color:#ffffff,stroke-width:2px
    classDef node fill:#111521,stroke:#2dd4bf,color:#f1f5f9,stroke-width:1.5px
    classDef group fill:#171c2b,stroke:#38bdf8,color:#e2e8f0,stroke-width:1px

    class Trigger trigger
    class Icons,Colors,Dolphin,Panel,Wallpapers,Apps node
```

Icon themes are applied **before** color schemes so open Qt/KDE windows repaint in-phase with the new icon set.

---

## Documentation

- [Visual Showcase & Effects Reference](docs/SHOWCASE.md) — side-by-side Helios vs. Selene screenshots of every interface surface, glass effect, application theme, wallpaper aspect ratio, and custom SVG.
- [Installation & Companion Setup](docs/INSTALLATION.md) — standalone KDE System Settings install, Nerd Fonts, Fluent icons, Panel Colorizer, and uninstall steps.
- [Solar/Lunar Cycle & CLI Reference](docs/SOLAR_LUNAR_CYCLE.md) — full command reference, `systemd --user` timer configuration, and troubleshooting.
- [Publishing to KDE Store (Pling)](docs/KDE_STORE_PUBLISH.md) — ready-to-upload archive mapping (`dist/`) and listing metadata for `store.kde.org`.

## Contributing & Translations

To add a new language for the `helios-selene` CLI, translate `po/helios-selene.pot` and compile it to `~/.local/share/locale/<lang>/LC_MESSAGES/helios-selene.mo`. Pull requests for `.desktop` and `metadata.json` translations are welcome.

## License

- Global Themes, Plasma Styles, Color Schemes, SVGs, and scripts: **GPL-3.0-or-later**
- Wallpapers (`2560x1080`, `1920x1080`, `1080x2560`): **CC-BY-SA-4.0**
