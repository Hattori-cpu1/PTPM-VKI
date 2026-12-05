import unittest
from src.converter import Converter


class TestConverter(unittest.TestCase):


    #Положительные сценарии (x > 0)

    def test_positive_range_standard(self):
        # x = 65.7 -> int(65.7) = 65
        self.assertEqual(Converter.do(65.7), 65)

    def test_positive_range_close_to_zero(self):
        # x = 0.1 -> int(0.1) = 0
        self.assertEqual(Converter.do(0.1), 0)

    def test_positive_range_close_to_100(self):
        # x = 100.6 -> int(100.6) = 100
        self.assertEqual(Converter.do(100.6), 100)

    def test_upper_boundary(self):
        # x = 100.7 -> 1000
        self.assertEqual(Converter.do(100.7), 1000)

    def test_above_upper_boundary(self):
        # x = 150.5 -> 1000
        self.assertEqual(Converter.do(150.5), 1000)


    # Отрицательные сценарии (x < 0)

    def test_negative_range_standard(self):
        # Берем число в диапазоне от -30.4 до 0
        # x = -15.5 -> int(-15.5) - 5 = -15 - 5 = -20
        self.assertEqual(Converter.do(-15.5), -20)

    def test_negative_range_close_to_zero(self):
        # x = -0.1 -> int(-0.1) - 5 = 0 - 5 = -5
        self.assertEqual(Converter.do(-0.1), -5)

    def test_negative_lower_boundary(self):
        # x = -30.4 (включается в диапазон) -> int(-30.4) - 5 = -30 - 5 = -35
        self.assertEqual(Converter.do(-30.4), -35)


    # Диапазон от -30.5 и ниже

    def test_below_lower_boundary(self):
        # x = -30.5 (граница) -> -2000
        self.assertEqual(Converter.do(-30.5), -2000)

    def test_far_below_lower_boundary(self):
        # x = -94.5 (как было в задании) -> -2000
        self.assertEqual(Converter.do(-94.5), -2000)


    # Исключительные ситуации (x == 0)

    def test_zero_raises_value_error(self):
        with self.assertRaises(ValueError):
            Converter.do(0.0)


if __name__ == "__main__":
    unittest.main()