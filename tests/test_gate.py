"""Gate validator tests for the alarm-clock-cat entry.

Gate (from the bounty rules): /output/entry.png must be a whole PNG or
JPEG, at most 1 MiB (1,048,576 bytes) and at most 1024 by 1024 pixels.
"""

import hashlib
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def run_entry(out_path: Path) -> bytes:
    subprocess.run(
        [sys.executable, str(ROOT / "main.py"), str(out_path)],
        check=True,
        capture_output=True,
        timeout=60,
    )
    return out_path.read_bytes()


class GateTest(unittest.TestCase):
    def test_writes_valid_png_within_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = run_entry(Path(tmp) / "entry.png")
        self.assertTrue(data.startswith(b"\x89PNG\r\n\x1a\n"), "not a PNG")
        self.assertLessEqual(len(data), MAX_BYTES)
        # IHDR is the first chunk: width/height are big-endian uint32 at 16/20.
        width, height = struct.unpack(">II", data[16:24])
        self.assertEqual((width, height), (1024, 1024))
        self.assertLessEqual(width, MAX_DIM)
        self.assertLessEqual(height, MAX_DIM)
        self.assertTrue(data.rstrip().endswith(b"IEND\xaeB`\x82"), "truncated PNG")

    def test_deterministic_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = run_entry(Path(tmp) / "a.png")
            second = run_entry(Path(tmp) / "b.png")
        self.assertEqual(
            hashlib.sha256(first).hexdigest(),
            hashlib.sha256(second).hexdigest(),
        )


if __name__ == "__main__":
    unittest.main()
