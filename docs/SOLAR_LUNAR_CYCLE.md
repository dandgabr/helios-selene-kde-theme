# Solar/Lunar Cycle & CLI Reference

## `helios-selene` Command Reference

| Command | Behavior |
| :--- | :--- |
| `helios-selene helios` | Switches desktop, wallpapers, icons, panels, GTK, LibreOffice, Konsole, Starship, and `eza` to **Helios (Solarpunk Light)**. |
| `helios-selene selene` | Switches everything to **Selene (Lunarpunk Dark)**. |
| `helios-selene toggle` | Toggles between the currently active mode and its counterpart. |
| `helios-selene status` | Prints the active theme and whether the Solar/Lunar automatic cycle is enabled. |
| `helios-selene cycle on [HH:MM] [HH:MM]` | Enables the `systemd --user` timer with custom sunrise and sunset times (defaults: `06:30` and `18:00`). |
| `helios-selene cycle off` | Disables the automatic timer and keeps manual control. |
| `helios-selene cycle sync` | Evaluates current local time against `cycle.conf` and switches only if needed (no-op if already in the target mode). |

When your default Konsole profile is Helios or Lunarpunk, the switcher selects the corresponding profile for the next Konsole launch. The optional Starship setup uses the current palette in Bash and Zsh. When LibreOffice is installed, `helios-selene` also runs `sync-libreoffice-theme.py` to align the LibreOffice Appearance scheme (`Helios Solarpunk` / `Selene Lunarpunk`) and custom SVG icon set (`helios_svg` / `selene_svg`) for the next launch without overriding custom third-party schemes. See [Installation & Companion Setup](INSTALLATION.md#konsole-and-the-starship-prompt) and [LibreOffice Theme & Custom SVG Icons](INSTALLATION.md#libreoffice-theme--custom-svg-icons).

## Automatic Solar/Lunar Cycle

Enabling the cycle writes your schedule to `~/.config/helios-selene/cycle.conf` and starts `helios-selene-cycle.timer` (which runs `helios-selene cycle sync` on boot and every 15 minutes):

```bash
helios-selene cycle on 06:30 18:00
```

Check timer status at any time:

```bash
systemctl --user status helios-selene-cycle.timer
```

## Multi-Monitor Wallpaper Mapping

During live switching, `helios-selene` inspects each screen's geometry via `org.kde.PlasmaShell.evaluateScript` and assigns the matching aspect ratio automatically:

- `height > width` → `1080x2560.png` (Vertical ultrawide)
- `width >= 2500` → `2560x1080.png` (Horizontal ultrawide)
- All other screens → `1920x1080.png` (16:9 standard)
