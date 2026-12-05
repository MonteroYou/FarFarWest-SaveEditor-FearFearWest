from copy import deepcopy
import unittest

from ffw_editor.gvas import Reader, Writer, _read_properties, _write_properties
from ffw_editor.presets import SUPPORTED_FISH, preset_give_fish


def inventory_entry(name, amount):
    return [
        {"_name": "name_1", "_type": "NameProperty", "_meta_raw": "AAAAAA==", "value": name},
        {"_name": "amount_1", "_type": "IntProperty", "_meta_raw": "AAAAAA==", "value": amount},
    ]


def inventory(*entries):
    return [{"_name": "runtimeInventory_1", "value": list(entries)}]


class FishingPresetTests(unittest.TestCase):
    def test_tops_up_only_supported_fish_and_is_idempotent(self):
        low = inventory_entry("fishGoldFish_fine", 2)
        high = inventory_entry("fishSwordfish_prime", 27)
        other = inventory_entry("fishFutureEvent", 31)
        currency = inventory_entry("moneyGold", 100)
        props = inventory(low, high, other, currency)

        preset_give_fish(props)
        entries = props[0]["value"]
        counts = {entry[0]["value"]: entry[1]["value"] for entry in entries}
        self.assertEqual(len(entries), 41)
        self.assertEqual(set(counts), set(SUPPORTED_FISH) | {"fishFutureEvent", "moneyGold"})
        self.assertEqual(counts["fishSwordfish_prime"], 27)
        self.assertEqual(counts["fishFutureEvent"], 31)
        self.assertEqual(counts["moneyGold"], 100)
        for fish in set(SUPPORTED_FISH) - {"fishSwordfish_prime"}:
            self.assertEqual(counts[fish], 5)

        after_first_run = deepcopy(props)
        preset_give_fish(props)
        self.assertEqual(props, after_first_run)

        for entry in entries:
            writer = Writer()
            _write_properties(writer, entry)
            parsed = _read_properties(Reader(writer.getvalue()))
            self.assertEqual([field["value"] for field in parsed], [field["value"] for field in entry])

    def test_requires_existing_supported_fish(self):
        for props in ([], inventory(), inventory(inventory_entry("moneyGold", 100))):
            with self.subTest(props=props):
                original = deepcopy(props)
                preset_give_fish(props)
                self.assertEqual(props, original)

    def test_duplicate_or_invalid_fish_aborts_without_partial_changes(self):
        for entry in (
            inventory_entry("fishGoldFish_fine", 2),
            inventory_entry("fishSwordfish_prime", -1),
        ):
            with self.subTest(entry=entry):
                props = inventory(inventory_entry("fishGoldFish_fine", 1), entry)
                original = deepcopy(props)
                preset_give_fish(props)
                self.assertEqual(props, original)
