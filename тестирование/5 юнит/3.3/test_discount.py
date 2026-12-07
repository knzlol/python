import unittest
from discount import calculate_discount_price


class TestCalculateDiscountPrice(unittest.TestCase):
    def test_valid_no_discount_small(self):
        self.assertEqual(calculate_discount_price(500), 500.0)

    def test_valid_boundary_1000(self):
        self.assertEqual(calculate_discount_price(1000), 1000.0)

    def test_valid_just_above_boundary(self):
        self.assertEqual(calculate_discount_price(1001), 900.9)

    def test_valid_discount_1500(self):
        self.assertEqual(calculate_discount_price(1500), 1350.0)

    def test_valid_discount_2500(self):
        self.assertEqual(calculate_discount_price(2500), 2250.0)

    def test_invalid_discount_on_500(self):
        self.assertEqual(calculate_discount_price(500), 450.0)

    def test_invalid_discount_on_boundary_1000(self):
        self.assertEqual(calculate_discount_price(1000), 900.0)

    def test_invalid_no_discount_on_1500(self):
        self.assertEqual(calculate_discount_price(1500), 1500.0)

    def test_invalid_wrong_percent_on_2000(self):
        self.assertEqual(calculate_discount_price(2000), 1600.0)

    def test_invalid_negative_amount(self):
        self.assertEqual(calculate_discount_price(-100), -100.0)


if __name__ == "__main__":
    unittest.main()
