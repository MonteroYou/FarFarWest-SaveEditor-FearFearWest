# Far Far West Save Editor — Fear Fear West

Save editor for **Far Far West**, updated for **Merry Fishmas (v0.4.0.0)**. Supports Hero prestige rewards, currency editing, Frost/Cactus magic editing, and the FFWT checksum required for edited saves to load.

## Download

**[Download the latest release](https://github.com/MonteroYou/FarFarWest-SaveEditor-FearFearWest/releases/latest)** and download the newest ZIP under **Assets**. Extract the ZIP before running the editor; do not run the launcher from inside the ZIP.

## v11.5 — Merry Fishmas save compatibility

**Updated save support:** v11.5 fixes the `Load failed: 'value'` error reported after the Merry Fishmas update. The editor now reads and writes the new Unreal Engine 5.8 boolean fields and still supports saves with older boolean fields and FFWT v1 and v2 footers.

Thanks to **@x42horrific** for reporting the error, sharing the fix, and testing it on a live Merry Fishmas save. Regression tests cover both boolean formats, including byte-for-byte round-tripping and saving edits. [Issue #5](https://github.com/MonteroYou/FarFarWest-SaveEditor-FearFearWest/issues/5)

**Known limitation:** Windows drag-and-drop may produce an `OverflowError` on some systems. Use the **Open** button to select your save instead.

## Features

### Hero prestige

The **Prestige** page adds **one Hero prestige per application**, up to Prestige 15, and requires spending all **five reward tokens** for that prestige. The supported choices follow the in-game menu:

| Reward | Cost | Limit |
| --- | ---: | --- |
| Extra Hero Joker slot | 5 tokens | 2 additional slots |
| Extra Hero upgrade slot | 2 tokens | 6 additional slots |
| XP ticket | 1 token | Available while tokens remain |
| 500 gold | 1 token | Available while tokens remain |
| 1,000 souls | 1 token | Available while tokens remain |

The editor preserves previously earned rewards. **This feature edits Hero prestige only**, not weapon prestige. Each application also resets Hero XP, as the game does when prestiging. Make a backup before editing.

### Currencies

The **Currencies** page edits existing, game-created currency records, including:

| Currency | Save record |
| --- | --- |
| Gold | `moneyGold` |
| Souls | `moneySoul` |
| XP tickets | `moneyTicket` |
| Blueprints | `moneyBlueprint` |
| Haunted Candles | `moneyHauntedCandle` |

**Blueprints and Haunted Candles have been confirmed in actual game saves and tested in-game.** The Currencies page lists currencies present in the opened save rather than inventing arbitrary missing records. To edit Haunted Candles directly, first earn some in-game so `moneyHauntedCandle` exists in the save. The prestige reward path can create a missing XP-ticket record when needed.

### Other edits

- Frost and Cactus magic progression, using existing `itemIce` and `itemCactus` XP records
- **Give All Fish** adds or tops up 39 supported fish entries to at least five each. Catch one supported fish in-game first so the editor can use its inventory record as a template. [Original contribution](https://github.com/MonteroYou/FarFarWest-SaveEditor-FearFearWest/pull/8)
- Existing inventory, upgrade, Joker, challenge and preset features
- FFWT CRC32 checksum validation and recalculation to prevent the corrupted-save rollback fixed in v10
- Save backups and write verification

**Frost and Cactus requirement:** Level each magic naturally at least once before editing, so the game creates its actual XP record.

## Install and use (Windows)

1. Download the ZIP from [Releases](https://github.com/MonteroYou/FarFarWest-SaveEditor-FearFearWest/releases/latest).
2. Extract the **entire** ZIP into its own folder.
3. Close the game completely.
4. Double-click `run_editor.bat` (Python 3 required). The launcher will attempt to install `pycryptodome` if missing.
5. Choose **Open**, select your active `.save` file, make edits, then click **Save**.
6. Launch the game and confirm the changes appear.

### Save location

```text
%LOCALAPPDATA%\FarFarWest\Saved\SaveGames
```

The active file is usually named `<SteamID>.save`. **Back up your entire `SaveGames` folder outside the game's save directory** before editing. Keep your originals and game backups until you have confirmed the changes.

## Troubleshooting

- **Load failed: 'value' after Merry Fishmas:** Update to v11.5 or newer and reopen the save. If it still fails, report the game version and full error text.
- **Unrecognized save envelope / FFWT footer:** Update to the latest editor and select the file with **Open**. If it still fails, report the game version and full error text.
- **Game restores a backup or marks the save corrupt:** Use the latest version with FFWT CRC32 support; make sure the game was closed and you're editing the active save.
- **Editor does not open:** Extract all files and run `py -3 save_editor_gui.py` from a Command Prompt opened in the extracted folder to see the error.
- **Missing Crypto module:** Run `py -3 -m pip install pycryptodome`.
- **A currency is not listed:** The game may not have created that currency record yet; earn some normally and save once.
- **Prestige option not working:** Verify Hero progress and select a valid combination spending exactly five tokens. This does not affect weapon prestige.

Report bugs through [GitHub Issues](https://github.com/MonteroYou/FarFarWest-SaveEditor-FearFearWest/issues). Include the game version, editor version, reproduction steps and error text; do not post saves containing personal identifiers publicly.

## Version history

- **v11.5 — Merry Fishmas compatibility:** Fixed the Unreal Engine 5.8 boolean format that caused `Load failed: 'value'`.
- **v11.4 — Multi-account compatibility:** Recognizes matching per-save identifiers in FFWT v2 footers and four-byte trailers; preserves checksum validation and older format support.
- **v11.1 — Updated save format:** Added initial FFWT v2/trailer support.

- **v11 — Prestige & Currencies:** Hero prestige reward allocation; Joker slots, upgrade slots, XP tickets, gold and souls; currency editor including tested Blueprints and Haunted Candles.
- **v10 — Save integrity:** Fixed the FFWT CRC32 checksum after editing to stop saves being rejected and backups being restored.
- **v8 — Frost/Cactus:** Added XP-backed Frost and Cactus editing.

## Attribution / disclaimer

Unofficial community tool; not endorsed by the game's developers or publisher. Derived from previous community editor work. See `LICENSE_NOTICE.md` for the current attribution/licensing notice. Always retain backups; game updates may change the save format.
