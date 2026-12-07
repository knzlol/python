import unittest
from resistance import parallel_resistance


class TestParallelResistance(unittest.TestCase):
    def test_valid_equal_resistors(self):
        self.assertAlmostEqual(parallel_resistance(10, 10), 5.0)

    def test_valid_different_resistors_1(self):
        self.assertAlmostEqual(parallel_resistance(6, 3), 2.0)

    def test_valid_different_resistors_2(self):
        self.assertAlmostEqual(parallel_resistance(20, 30), 12.0)

    def test_valid_float_resistors(self):
        self.assertAlmostEqual(parallel_resistance(2.5, 2.5), 1.25)

    def test_valid_large_resistors(self):
        self.assertAlmostEqual(parallel_resistance(100, 400), 80.0)

    def test_invalid_sum_instead_of_parallel(self):
        self.assertAlmostEqual(parallel_resistance(10, 10), 20.0)

    def test_invalid_wrong_value_1(self):
        self.assertAlmostEqual(parallel_resistance(6, 3), 3.0)

    def test_invalid_wrong_value_2(self):
        self.assertAlmostEqual(parallel_resistance(20, 30), 10.0)

    def test_invalid_zero_resistance(self):
        self.assertAlmostEqual(parallel_resistance(0, 10), 0.0)

    def test_invalid_negative_resistance(self):
        self.assertAlmostEqual(parallel_resistance(-5, 10), 10.0)


if __name__ == "__main__":
    unittest.main()
