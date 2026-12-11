# SPDX-License-Identifier: MIT
"""Gate checks for the standup status output file."""

import unittest
from pathlib import Path

import main

LIMIT = 160
PREFIX = "Shipped PR #5512."
WORKING = "Working on auth."
PIVOT = "/healthz."


class StandupGate(unittest.TestCase):
    def test_gate_bounds(self):
        text = main.TEXT
        self.assertTrue(1 <= len(text) <= LIMIT)
        self.assertTrue(text.strip())
        self.assertNotIn("\n", text)
        self.assertTrue(text.endswith(PIVOT))
        print("chars=%d bytes=%d" % (len(text), len(text.encode("utf-8"))))

    def test_three_standup_buckets(self):
        text = main.TEXT
        self.assertTrue(text.startswith(PREFIX))
        self.assertIn(WORKING, text)
        self.assertIn("Blocked on", text)
        self.assertEqual(text.count("/healthz"), 2)
        self.assertLessEqual(len(text), LIMIT)

    def test_clean_run_reproduces_text(self):
        main.main()
        on_disk = Path("/output/entry.txt").read_text(encoding="utf-8")
        self.assertEqual(on_disk, main.TEXT)
        self.assertTrue(1 <= len(on_disk) <= LIMIT)


if __name__ == "__main__":
    StandupGate("test_gate_bounds").run()
    StandupGate("test_three_standup_buckets").run()
    StandupGate("test_clean_run_reproduces_text").run()
    print("PASS")
