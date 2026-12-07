import unittest
from korni import solve_quadratic


class TestSolveQuadratic(unittest.TestCase):
    def test_valid_two_roots_1(self):
        self.assertEqual(solve_quadratic(1, -5, 6), (2.0, 3.0))

    def test_valid_two_roots_2(self):
        self.assertEqual(solve_quadratic(2, 5, -3), (-3.0, 0.5))

    def test_valid_one_root(self):
        self.assertEqual(solve_quadratic(1, -4, 4), (2.0,))

    def test_valid_no_real_roots(self):
        self.assertEqual(solve_quadratic(1, 2, 5), ())

    def test_valid_linear_case(self):
        self.assertEqual(solve_quadratic(0, 2, -8), (4.0,))

    def test_invalid_wrong_roots_1(self):
        self.assertEqual(solve_quadratic(1, -5, 6), (1.0, 6.0))

    def test_invalid_wrong_sign(self):
        self.assertEqual(solve_quadratic(2, 5, -3), (3.0, -0.5))

    def test_invalid_wrong_single_root(self):
        self.assertEqual(solve_quadratic(1, -4, 4), (-2.0,))

    def test_invalid_expected_roots_when_none(self):
        self.assertEqual(solve_quadratic(1, 2, 5), (0.0,))

    def test_invalid_zero_coefficients(self):
        self.assertEqual(solve_quadratic(0, 0, 5), ())


if __name__ == "__main__":
    unittest.main()
