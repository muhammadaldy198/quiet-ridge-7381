# SPDX-License-Identifier: MIT
"""Tests for the standup entry output."""

import unittest
from pathlib import Path

import main


class GateCase(unittest.TestCase):
    def test_length_gate(self):
        body = main.TEXT
        self.assertTrue(1 <= len(body) <= 160)
        self.assertTrue(body.strip())
        self.assertNotIn("\n", body)
        self.assertTrue(body.endswith("/healthz."))
        print("chars=%d bytes=%d" % (len(body), len(body.encode("utf-8"))))

    def test_buckets_present(self):
        body = main.TEXT
        self.assertTrue(body.startswith("Shipped PR #5512"))
        self.assertIn("Working on auth.", body)
        self.assertIn("Blocked on /healthz", body)
        self.assertEqual(body.count("/healthz"), 2)
        self.assertLessEqual(len(body), 160)

    def test_output_file_matches(self):
        main.main()
        written = Path("/output/entry.txt").read_text(encoding="utf-8")
        self.assertEqual(written, main.TEXT)
        self.assertTrue(1 <= len(written) <= 160)


if __name__ == "__main__":
    GateCase("test_length_gate").run()
    GateCase("test_buckets_present").run()
    GateCase("test_output_file_matches").run()
    print("PASS")
