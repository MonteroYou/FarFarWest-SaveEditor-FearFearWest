import struct
import unittest

from ffw_editor.gvas import GvasFile, GvasHeader, Writer


def property_tag(name, property_type, payload, flags=0, descriptor=bytes(4)):
    writer = Writer()
    writer.fstring(name)
    writer.fstring(property_type)
    writer.write(descriptor)
    writer.i32(len(payload))
    writer.u8(flags)
    writer.write(payload)
    return writer.getvalue()


def save_with_properties(*properties):
    writer = Writer()
    GvasHeader(2, 0, None, 5, 8, 0, 0, "", 0).write(writer)
    for property_bytes in properties:
        writer.write(property_bytes)
    writer.fstring("None")
    return writer.getvalue()


class BoolPropertyTests(unittest.TestCase):
    def test_nested_tag_booleans_round_trip_and_can_be_edited(self):
        descriptor = Writer()
        descriptor.i32(0)
        descriptor.fstring("S_PlayerProgress")
        descriptor.i32(0)
        descriptor.fstring("")
        descriptor.i32(0)
        descriptor.fstring("")
        descriptor.i32(0)

        def make_save(first, second):
            nested = Writer()
            nested.write(property_tag("acceptedEULA", "BoolProperty", b"", first))
            nested.write(property_tag("tutorialDone", "BoolProperty", b"", second))
            nested.write(property_tag("legacyTrue", "BoolProperty", b"\x01"))
            nested.write(property_tag("legacyFalse", "BoolProperty", b"\x00"))
            nested.write(property_tag("gold", "IntProperty", struct.pack("<i", 123)))
            nested.fstring("None")
            return save_with_properties(
                property_tag(
                    "playerProgress", "StructProperty",
                    nested.getvalue(), descriptor=descriptor.getvalue(),
                )
            )

        original = make_save(0x10, 0)
        parsed = GvasFile.parse(original)
        fields = parsed.properties[0]["value"]
        self.assertIs(fields[0]["value"], True)
        self.assertIs(fields[1]["value"], False)
        self.assertIs(fields[2]["value"], True)
        self.assertIs(fields[3]["value"], False)
        self.assertEqual(fields[4]["value"], 123)
        self.assertEqual(parsed.serialize(), original)

        fields[0]["value"] = False
        fields[1]["value"] = True
        self.assertEqual(parsed.serialize(), make_save(0, 0x10))

    def test_rejects_unsupported_tag_flags(self):
        for property_type, payload, flags in (
            ("IntProperty", bytes(4), 0x10),
            ("BoolProperty", b"\x01", 0x10),
            ("BoolProperty", b"", 0x20),
        ):
            with self.subTest(property_type=property_type, payload=payload, flags=flags):
                data = save_with_properties(property_tag("field", property_type, payload, flags))
                with self.assertRaisesRegex(ValueError, "property tag flags"):
                    GvasFile.parse(data)
