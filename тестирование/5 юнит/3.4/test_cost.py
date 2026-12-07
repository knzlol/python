import unittest
from cost import calculate_trip_cost


class TestCalculateTripCost(unittest.TestCase):
    def test_valid_trip_1(self):
        self.assertAlmostEqual(calculate_trip_cost(10, 50, 50), 500.0)

    def test_valid_trip_2(self):
        self.assertAlmostEqual(calculate_trip_cost(8, 100, 60), 960.0)

    def test_valid_trip_3(self):
        self.assertAlmostEqual(calculate_trip_cost(7.5, 40, 55), 330.0)

    def test_valid_zero_distance(self):
        self.assertAlmostEqual(calculate_trip_cost(9, 0, 58), 0.0)

    def test_valid_trip_4(self):
        self.assertAlmostEqual(calculate_trip_cost(12, 25, 50), 300.0)

    def test_invalid_one_way_only(self):
        self.assertAlmostEqual(calculate_trip_cost(10, 50, 50), 250.0)

    def test_invalid_wrong_cost_1(self):
        self.assertAlmostEqual(calculate_trip_cost(8, 100, 60), 480.0)

    def test_invalid_wrong_cost_2(self):
        self.assertAlmostEqual(calculate_trip_cost(7.5, 40, 55), 300.0)

    def test_invalid_negative_distance(self):
        self.assertAlmostEqual(calculate_trip_cost(10, -20, 50), 200.0)

    def test_invalid_negative_price(self):
        self.assertAlmostEqual(calculate_trip_cost(10, 50, -50), 500.0)


if __name__ == "__main__":
    unittest.main()
