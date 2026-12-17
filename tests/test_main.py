import hashlib
import os
import struct
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import main  # noqa: E402


class EntryImageTests(unittest.TestCase):
    def test_png_signature_and_gate_size(self):
        data = main.image_bytes()
        self.assertTrue(data.startswith(b"\x89PNG\r\n\x1a\n"))
        self.assertLessEqual(len(data), 1_048_576)

    def test_dimensions_are_1024_square(self):
        data = main.image_bytes()
        # IHDR width/height are big-endian uint32 at bytes 16..24.
        width, height = struct.unpack(">II", data[16:24])
        self.assertEqual((width, height), (1024, 1024))

    def test_write_is_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = os.path.join(tmp, "a", "entry.png")
            second = os.path.join(tmp, "b", "entry.png")
            self.assertEqual(main.main([first]), 0)
            self.assertEqual(main.main([second]), 0)
            with open(first, "rb") as fh:
                digest_a = hashlib.sha256(fh.read()).hexdigest()
            with open(second, "rb") as fh:
                digest_b = hashlib.sha256(fh.read()).hexdigest()
            self.assertEqual(digest_a, digest_b)


if __name__ == "__main__":
    unittest.main()
