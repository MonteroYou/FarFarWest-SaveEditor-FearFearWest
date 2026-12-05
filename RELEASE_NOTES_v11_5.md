# v11.5 — Merry Fishmas Save Compatibility Fix

This update fixes the `Load failed: 'value'` error some players hit after **Merry Fishmas (v0.4.0.0)**. The game now stores some boolean values in the Unreal Engine 5.8 property tag. The editor reads those fields and saves them in the same format.

## Changes

- Fixed loading and saving the new boolean fields.
- Kept support for older boolean fields, FFWT v1 and v2, and CRC32 checksum validation.
- Kept automatic backups, save verification, Hero Prestige, currency editing, and Frost/Cactus progression.

## Testing

Thanks to **@x42horrific** for sharing the fix and confirming it on a live Merry Fishmas save. Regression tests cover byte-for-byte round-tripping and editing both true and false values. [Issue #5](https://github.com/MonteroYou/FarFarWest-SaveEditor-FearFearWest/issues/5)

## Known issue

Windows drag-and-drop can cause an `OverflowError` on some systems. Use the editor's **Open** button to select your save.

## Installation

1. Download the ZIP under **Assets** and extract it completely.
2. Close the game and back up your `SaveGames` folder outside the game directory.
3. Run `run_editor.bat` with Python 3 installed.
4. Open your save, make your changes, and save.
