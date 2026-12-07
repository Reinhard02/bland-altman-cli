import unittest

from blandaltman import bland_altman


class TestBlandAltman(unittest.TestCase):
    def test_identical_methods_have_zero_bias(self):
        r = bland_altman([1, 2, 3, 4], [1, 2, 3, 4])
        self.assertEqual(r.bias, 0)
        self.assertEqual(r.sd, 0)
        self.assertEqual(r.outside, [])

    def test_constant_offset(self):
        r = bland_altman([3, 4, 5, 6], [1, 2, 3, 4])
        self.assertAlmostEqual(r.bias, 2)
        self.assertAlmostEqual(r.sd, 0)

    def test_limits_and_outlier(self):
        a = [10, 11, 12, 13, 14, 15, 16, 17, 18, 40]
        b = [10, 11, 12, 13, 14, 15, 16, 17, 18, 10]
        r = bland_altman(a, b)
        self.assertAlmostEqual(r.upper_loa, r.bias + 1.96 * r.sd)
        self.assertAlmostEqual(r.lower_loa, r.bias - 1.96 * r.sd)
        self.assertIn(9, r.outside)

    def test_percent_mode(self):
        # each pair differs by 10% of its mean: 105 vs 95 -> mean 100, diff 10
        r = bland_altman([105, 210], [95, 190], percent=True)
        self.assertAlmostEqual(r.bias, 10)
        self.assertAlmostEqual(r.sd, 0)

    def test_percent_mode_zero_mean_raises(self):
        with self.assertRaises(ValueError):
            bland_altman([0, 1], [0, 1], percent=True)

    def test_length_mismatch_raises(self):
        with self.assertRaises(ValueError):
            bland_altman([1, 2], [1])


if __name__ == "__main__":
    unittest.main()
