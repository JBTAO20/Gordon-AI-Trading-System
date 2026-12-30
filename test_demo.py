"""Regression examples for the public model only."""
import unittest

from demo import Sample, assess


class QualityTests(unittest.TestCase):
    def test_expiry_boundary(self):
        for now, expected in [(24, "usable for analysis"), (25, "expired"), (26, "expired")]:
            with self.subTest(now=now):
                self.assertEqual(assess(Sample(10, 20, 20), now), expected)

    def test_fresh_but_open(self):
        self.assertEqual(assess(Sample(20, 30, 24), 25), "invalid or unfinished interval")

    def test_not_closed_when_recorded(self):
        self.assertEqual(assess(Sample(10, 20, 19), 21), "invalid or unfinished interval")

    def test_bad_alignment_or_length(self):
        for sample in [Sample(9, 19, 20), Sample(10, 18, 20)]:
            with self.subTest(sample=sample):
                self.assertEqual(assess(sample, 21), "invalid or unfinished interval")

    def test_future_creation(self):
        self.assertEqual(assess(Sample(10, 20, 25), 24), "future creation time")

    def test_invalid_lifetime(self):
        with self.assertRaises(ValueError):
            assess(Sample(10, 20, 20), 20, lifetime=0)
