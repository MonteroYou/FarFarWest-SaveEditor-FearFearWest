import unittest

from ffw_editor.gvas import Reader, Writer, _read_property, _write_property
from ffw_editor.presets import preset_max_upgrades


class PresetTests(unittest.TestCase):
    def test_max_upgrades_sets_boomerang_values_and_allocated_points(self):
        tweaks = [
            {"key": "jokerUpgradeDamage", "value": 8},
            {"key": "jokerUpgradeLifesteal", "value": 5},
            {"key": "jokerUpgradeDrawSpeed", "value": 3},
            {"key": "jokerUpgradeBoomerangLingeringTime", "value": 5},
            {"key": "jokerUpgradeBoomerangRange", "value": 5},
        ]
        slot_amount = {"_name": "amount_1", "value": 2}
        props = [
            {
                "_name": "itemsUpgrades_1",
                "value": {
                    "items": [{
                        "key": "itemBoomerang",
                        "value": [{
                            "_name": "tweaks_1",
                            "value": {"items": tweaks},
                        }],
                    }],
                },
            },
            {
                "_name": "runtimeInventory_1",
                "value": [
                    [
                        {"_name": "name_1", "value": "upgradeSlotitemBoomerang"},
                        slot_amount,
                    ],
                    [
                        {"_name": "name_2", "value": "purchasedUpgradeSlotitemBoomerang"},
                        {"_name": "amount_2", "value": 8},
                    ],
                ],
            },
        ]

        preset_max_upgrades(props)

        self.assertEqual([tweak["value"] for tweak in tweaks], [8, 5, 3, 8, 8])
        self.assertEqual(slot_amount["value"], 24)
        self.assertEqual(slot_amount["value"] + 8, sum(tweak["value"] for tweak in tweaks))


class GvasBoolPropertyTests(unittest.TestCase):
    def test_nonzero_bool_terminator_round_trips(self):
        encoded = Writer()
        encoded.fstring("BoolProperty")
        encoded.i32(0)  # Property metadata kind.
        encoded.i32(0)  # Empty value payload.
        encoded.u8(16)  # Game-specific BoolProperty marker.

        reader = Reader(encoded.getvalue())
        prop = _read_property(
            reader, "acceptedEULA_1_0123456789ABCDEF0123456789ABCDEF"
        )

        written = Writer()
        _write_property(written, prop)

        self.assertTrue(prop["value"])
        self.assertEqual(written.getvalue(), encoded.getvalue())


if __name__ == "__main__":
    unittest.main()
