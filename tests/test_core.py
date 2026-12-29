import unittest
from fractions import Fraction

from favorbias_lab import core


class TestSignificantModels(unittest.TestCase):
    def test_share(self):
        self.assertEqual(core.significant_share(), Fraction(2, 3))

    def test_wilson(self):
        lo, hi = core.wilson_interval(8, 12)
        self.assertAlmostEqual(lo, 0.3906, places=3)
        self.assertAlmostEqual(hi, 0.8619, places=3)

    def test_null_probability_tiny(self):
        p = core.prob_at_least_k_significant(8, 12, Fraction(1, 20))
        self.assertEqual(p, Fraction(6604193, 409600000000000))
        self.assertLess(float(p), 2e-8)

    def test_at_least_one_is_common(self):
        p = core.prob_at_least_one_significant(12, Fraction(1, 20))
        self.assertAlmostEqual(float(p), 0.4596, places=3)

    def test_expected_false_positives(self):
        self.assertEqual(12 * Fraction(1, 20), Fraction(3, 5))


class TestDenominatorForensics(unittest.TestCase):
    def test_correction_min_denominator(self):
        n, ks = core.smallest_denominator(143)
        self.assertEqual((n, ks), (7, [1]))  # 1/7 = 14.2857% -> 14.3

    def test_harmful_min_denominator(self):
        n, ks = core.smallest_denominator(82)
        self.assertEqual((n, ks), (49, [4]))  # 4/49 = 8.163% -> 8.2

    def test_common_denominator(self):
        n, ka, kb = core.smallest_common_denominator(143, 82)
        self.assertEqual((n, ka, kb), (49, [7], [4]))


class TestEffects(unittest.TestCase):
    def test_swing_and_ratio(self):
        self.assertEqual(core.adverse_swing_pp(), Fraction(45, 2))
        self.assertEqual(core.harmful_to_correction_ratio(), Fraction(82, 143))

    def test_baseline_ranges(self):
        self.assertEqual(core.baseline_range(Fraction(-143, 10)),
                         (Fraction(143, 10), Fraction(100)))
        self.assertEqual(core.baseline_range(Fraction(82, 10)),
                         (Fraction(0), Fraction(918, 10)))

    def test_or_bound_correction(self):
        baseline, bound = core.or_bound(Fraction(-143, 1000))
        self.assertEqual(baseline, Fraction(1143, 2000))  # 57.15%
        self.assertAlmostEqual(float(bound), 0.562, places=3)
        # any other feasible baseline is more extreme (smaller OR)
        for b in (Fraction(1, 5), Fraction(2, 5), Fraction(4, 5)):
            self.assertLess(core.odds_ratio(b, Fraction(-143, 1000)), bound)

    def test_or_bound_harmful(self):
        baseline, bound = core.or_bound(Fraction(82, 1000))
        self.assertEqual(baseline, Fraction(459, 1000))  # 45.9%
        self.assertAlmostEqual(float(bound), 1.389, places=3)
        for b in (Fraction(1, 10), Fraction(3, 10), Fraction(7, 10)):
            self.assertGreater(core.odds_ratio(b, Fraction(82, 1000)), bound)

    def test_relative_change_depends_on_baseline(self):
        self.assertEqual(core.relative_change(Fraction(50), Fraction(-143, 10)),
                         Fraction(-143, 500))  # -28.6% relative at 50% baseline
        self.assertEqual(core.relative_change(Fraction(20), Fraction(-143, 10)),
                         Fraction(-143, 200))  # -71.5% relative at 20% baseline

    def test_odds_ratio_rejects_infeasible(self):
        with self.assertRaises(ValueError):
            core.odds_ratio(Fraction(1, 10), Fraction(-143, 1000))


class TestToyModels(unittest.TestCase):
    def test_sample_sizes(self):
        self.assertAlmostEqual(core.toy_n_per_group(Fraction(143, 1000)), 192, delta=2)
        self.assertAlmostEqual(core.toy_n_per_group(Fraction(82, 1000)), 583, delta=3)

    def test_sample_size_ratio(self):
        self.assertEqual(core.toy_n_ratio(), Fraction(20449, 6724))
        self.assertAlmostEqual(float(core.toy_n_ratio()), 3.04, places=2)

    def test_weighted_vs_plain(self):
        plain, weighted = core.weighted_vs_plain_mean(
            [900, 100], [Fraction(-20), Fraction(0)])
        self.assertEqual(plain, Fraction(-10))
        self.assertEqual(weighted, Fraction(-18))

    def test_chain_survival(self):
        self.assertEqual(core.toy_chain_survival(Fraction(1, 2), 3), Fraction(1, 8))
        # a 14.3pp per-hop drop from 50% compounds fast
        dropped = core.toy_chain_survival(Fraction(1, 2) - Fraction(143, 1000), 3)
        self.assertLess(dropped, Fraction(1, 20))


if __name__ == "__main__":
    unittest.main()
