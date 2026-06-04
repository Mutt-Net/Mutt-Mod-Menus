# Mutt Mod Menus

A G.A.M.M.A. MCM (Mod Configuration Menu) overhaul that organises 95+ mod settings categories into labelled groups with a STALKER military-green visual theme.

![MCM Background](mods/G.A.M.M.A.%20MCM%20Groups/gamedata/textures/ui/ui_mcm_background_gamma.png)

## Features

- **6 Category Groups** — Gameplay / Combat / Economy / Interface / Visual / Audio
- **STALKER Green Theme** — Dark olive/military-green colour scheme matching the STALKER aesthetic
- **LED Row Indicators** — 4px left-edge LED strip on sidebar rows (dim → hover → selected)
- **Custom Background** — Procedurally generated two-zone DDS panel texture with scan-line effect
- **Redesigned Layout** — Single stacked sidebar replaces the default 3-column navigation

## Requirements

- [S.T.A.L.K.E.R. G.A.M.M.A.](https://www.moddb.com/mods/stalker-gamma)
- [Mod Configuration Menu (MCM)](https://www.moddb.com/mods/stalker-anomaly/addons/anomaly-mod-configuration-menu) by RavenAscendant — tested against **v1.7.1**

## Installation

### Mod Organizer 2 (recommended)

1. Copy the `mods/G.A.M.M.A. MCM Groups/` folder into your MO2 mods directory.
2. Enable **G.A.M.M.A. MCM Groups** in MO2 and place it **above all other mods** in priority order.
3. Replace the MCM base script:
   ```
   mods/109- MCM Mod Configuration Menu - RavenAscendant/gamedata/scripts/ui_mcm.script
   ```
   with the patched version from this repo (same path).

### Manual

1. Merge `mods/G.A.M.M.A. MCM Groups/gamedata/` into your GAMMA `gamedata/` folder.
2. Replace `gamedata/scripts/ui_mcm.script` with the file from `mods/109- MCM Mod Configuration Menu - RavenAscendant/gamedata/scripts/`.

> **Note:** The `ui_mcm.script` patch must be re-applied if MCM is updated upstream.

## Regenerating Textures

The background and row-button DDS textures are generated procedurally (seed 42, fully reproducible).

```bash
pip install pillow numpy
python .claude/generate_mcm_bg.py
```

Run from the repo root. Outputs directly to `mods/G.A.M.M.A. MCM Groups/gamedata/textures/ui/`.

## Compatibility

| Setup | Status |
|---|---|
| S.T.A.L.K.E.R. G.A.M.M.A. | ✓ Tested |
| Anomaly standalone | Untested |
| MCM v1.7.1 | ✓ Tested |
| MCM other versions | Patch may need re-applying |

## Credits

- **Mutt** — Layout redesign, STALKER green theme, LED row textures, group categorisation, procedural texture generator
- **RavenAscendant** — Original MCM mod
