"""
Модульні тести для функції factorial.
"""

import unittest

# Безпечний імпорт для запуску як із кореня проєкту, так і через discover src
try:
    from src.lab13 import factorial
except ImportError:
    from lab13 import factorial


class TestFactorialValidValues(unittest.TestCase):
    """Тестовий набір для перевірки коректних вхідних даних."""

    def test_zero(self):
        """Перевірка базового випадку: 0! = 1."""
        self.assertEqual(factorial(0), 1)

    def test_one(self):
        """Перевірка базового випадку: 1! = 1."""
        self.assertEqual(factorial(1), 1)

    def test_small_positive_numbers(self):
        """Перевірка факторіала для малих додатних чисел."""
        self.assertEqual(factorial(2), 2)
        self.assertEqual(factorial(3), 6)
        self.assertEqual(factorial(5), 120)

    def test_larger_number(self):
        """Перевірка факторіала для більшого числа та типу результату."""
        result = factorial(10)
        self.assertEqual(result, 3628800)
        self.assertIsInstance(result, int)
        self.assertGreater(result, 0)


class TestFactorialInvalidValues(unittest.TestCase):
    """Тестовий набір для перевірки обробки помилкових даних."""

    def test_negative_number(self):
        """Від'ємні числа мають викликати ValueError."""
        with self.assertRaises(ValueError):
            factorial(-1)
        with self.assertRaises(ValueError):
            factorial(-5)

    def test_float_input(self):
        """Дробові числа мають викликати TypeError."""
        with self.assertRaises(TypeError):
            factorial(3.5)

    def test_string_input(self):
        """Рядки мають викликати TypeError."""
        with self.assertRaises(TypeError):
            factorial("5")

    def test_none_and_bool_input(self):
        """None та булеві значення мають викликати TypeError."""
        with self.assertRaises(TypeError):
            factorial(None)
        with self.assertRaises(TypeError):
            factorial(True)


def create_suite() -> unittest.TestSuite:
    """Формує загальний тестовий набір (TestSuite) з усіх тестів."""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    suite.addTests(loader.loadTestsFromTestCase(TestFactorialValidValues))
    suite.addTests(loader.loadTestsFromTestCase(TestFactorialInvalidValues))
    return suite


if __name__ == "__main__":
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(create_suite())