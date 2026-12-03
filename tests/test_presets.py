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

    def test_hero_and_lasso_use_save_confirmed_maxima(self):
        hero_tweaks = [
            {"key": "jokerUpgradeSpellCooldownReduction", "value": 1},
            {"key": "jokerUpgradeHeroSpeed", "value": 1},
            {"key": "jokerUpgradeHeal", "value": 1},
            {"key": "jokerUpgradeTotalAmmoBag", "value": 1},
            {"key": "jokerUpgradeJumpHeight", "value": 1},
            {"key": "jokerUpgradeLuck", "value": 1},
        ]
        lasso_tweaks = [
            {"key": "jokerUpgradeDamage", "value": 1},
            {"key": "jokerUpgradeFirerateB", "value": 1},
            {"key": "jokerUpgradeWeaponMeleeRange", "value": 1},
            {"key": "jokerUpgradeDrawSpeed", "value": 1},
            {"key": "jokerUpgradeChargingSpeed", "value": 1},
        ]
        props = [{
            "_name": "itemsUpgrades_1",
            "value": {
                "items": [
                    {"key": "itemHero", "value": [{"_name": "tweaks_1", "value": {"items": hero_tweaks}}]},
                    {"key": "itemLasso", "value": [{"_name": "tweaks_2", "value": {"items": lasso_tweaks}}]},
                ],
            },
        }]

        preset_max_upgrades(props)

        self.assertEqual(sum(t["value"] for t in hero_tweaks), 45)
        self.assertEqual(sum(t["value"] for t in lasso_tweaks), 33)

    def test_quad_cylinder_clip_size_uses_sixteen_point_cap(self):
        tweaks = [
            {"key": "jokerUpgradeDamage", "value": 8},
            {"key": "jokerUpgradeFirerate", "value": 16},
            {"key": "jokerUpgradeClipSize", "value": 10},
            {"key": "jokerUpgradeReloadSpeed", "value": 16},
            {"key": "jokerUpgradeAccuracy", "value": 5},
            {"key": "jokerUpgradeDrawSpeed", "value": 3},
        ]
        slot_amount = {"_name": "amount_1", "value": 38}
        props = [
            {
                "_name": "itemsUpgrades_1",
                "value": {
                    "items": [{
                        "key": "itemQuadCylinder",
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
                        {"_name": "name_1", "value": "upgradeSlotitemQuadCylinder"},
                        slot_amount,
                    ],
                    [
                        {"_name": "name_2", "value": "purchasedUpgradeSlotitemQuadCylinder"},
                        {"_name": "amount_2", "value": 20},
                    ],
                ],
            },
        ]

        preset_max_upgrades(props)

        self.assertEqual(tweaks[2]["value"], 16)
        self.assertEqual(sum(t["value"] for t in tweaks), 64)
        self.assertEqual(slot_amount["value"] + 20, 64)

    def test_unknown_tweak_is_not_raised_to_an_unverified_cap(self):
        tweak = {"key": "jokerUpgradeUnknown", "value": 4}
        props = [{
            "_name": "itemsUpgrades_1",
            "value": {"items": [{
                "key": "itemFutureWeapon",
                "value": [{"_name": "tweaks_1", "value": {"items": [tweak]}}],
            }]},
        }]

        preset_max_upgrades(props)

        self.assertEqual(tweak["value"], 4)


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
