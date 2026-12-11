# Publishing Helios & Selene to the KDE Store (store.kde.org / Pling)

The KDE Store (`store.kde.org` / Pling) uses browser-based uploads per category so KDE's **Get New…** dialogs can discover each package automatically. All archives are pre-built in `dist/`.

## Step 1: Create or Sign In to Your Pling / KDE Store Account

1. Go to [https://store.kde.org](https://store.kde.org) and sign in (or register an OpenDesktop/Pling account).
2. Click **Add Product** in the top-right menu.

## Step 2: Upload Each Component in Its Native Category

Upload **Color Schemes**, **Plasma Styles**, and **Wallpapers** first, then link them in your **Global Theme** description:

| KDE Store Category | Product Title | File to Upload (`dist/`) | Cover Image |
| :--- | :--- | :--- | :--- |
| **Plasma 6 Global Themes** | `Helios (Solarpunk Light)` | `dist/Helios-Global-Theme.tar.gz` | `assets/helios-preview.png` |
| **Plasma 6 Global Themes** | `Selene (Lunarpunk Dark)` | `dist/Selene-Global-Theme.tar.gz` | `assets/selene-preview.png` |
| **Plasma 6 Styles** | `Helios (Solarpunk)` | `dist/Helios-Plasma-Style.tar.gz` | `assets/helios-preview.png` |
| **Plasma 6 Styles** | `Selene (Lunarpunk)` | `dist/Selene-Plasma-Style.tar.gz` | `assets/selene-preview.png` |
| **Color Schemes** | `Helios Solarpunk` | `dist/HeliosSolarpunk.colors` | `assets/helios-preview.png` |
| **Color Schemes** | `Lunarpunk Dark (Selene)` | `dist/LunarpunkDark.colors` | `assets/selene-preview.png` |
| **Wallpapers** | `Helios & Selene Wallpapers` | `dist/Helios-Wallpapers.tar.gz` & `dist/Selene-Wallpapers.tar.gz` | Both previews |

## Step 3: Recommended Listing Metadata

- **Source / GitHub URL:** `https://github.com/dandgabr/helios-selene-kde-theme`
- **License:** `GPL-3.0-or-later` (and `CC-BY-SA-4.0` for Wallpapers)
- **Tags:** `plasma6`, `solarpunk`, `lunarpunk`, `flat`, `glass`, `eye-friendly`, `dark`, `light`, `day-night`, `wayland`
- **Description:** Paste the summary and quick-install instructions from `README.md`, noting that users can install either mode standalone or use the GitHub repo for the 1-click switcher and Solar/Lunar auto-cycle.
