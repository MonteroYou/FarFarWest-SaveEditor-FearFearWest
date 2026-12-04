# v11.5 — Upgrade Caps and Save Compatibility

## Fixed

- Corrected the Boomerang Lingering Time and Range caps to 8.
- Corrected the Quad Cylinder Clip Size cap to 16.
- Replaced overestimated upgrade caps with per-item maxima observed in the supplied save; unknown tweaks are preserved.
- Synchronizes each item's remaining slot count so purchased plus allocated slots equal the sum of final tweak levels.
- Added lossless support for a BoolProperty tag variant found in newer saves.

## Retained

- Max Item Upgrades applies across the Hero and all owned weapons without double-counting purchased slots.
- FFWT checksum validation, save backups and write verification.
