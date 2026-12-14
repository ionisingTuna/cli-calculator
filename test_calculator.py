"""Tests for calculator.calculate. Run with: python3 -m unittest -v"""

import unittest

from calculator import calculate


class TestBasicOperations(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(calculate("2 + 2"), 4)

    def test_subtraction(self):
        self.assertEqual(calculate("10 - 4"), 6)

    def test_multiplication(self):
        self.assertEqual(calculate("6 * 7"), 42)

    def test_division(self):
        self.assertEqual(calculate("15 / 3"), 5.0)

    def test_division_decimal_result(self):
        self.assertAlmostEqual(calculate("10 / 4"), 2.5)

    def test_decimals(self):
        self.assertAlmostEqual(calculate("0.1 + 0.2"), 0.3, places=15)

    def test_precedence(self):
        self.assertEqual(calculate("2 + 3 * 4"), 14)

    def test_parentheses(self):
        self.assertEqual(calculate("10 * (5 + 3)"), 80)

    def test_nested_parentheses(self):
        self.assertEqual(calculate("((2 + 3) * (4 - 1))"), 15)

    def test_unary_minus(self):
        self.assertEqual(calculate("-5 + 3"), -2)

    def test_unary_plus(self):
        self.assertEqual(calculate("+5"), 5)

    def test_negative_result(self):
        self.assertEqual(calculate("3 - 10"), -7)

    def test_whitespace_variations(self):
        self.assertEqual(calculate("   2+2   "), 4)
        self.assertEqual(calculate("10*( 5+3 )"), 80)


class TestErrors(unittest.TestCase):
    def assert_invalid(self, expression):
        with self.assertRaises(ValueError, msg=f"should reject: {expression!r}"):
            calculate(expression)

    def test_division_by_zero(self):
        with self.assertRaises(ValueError) as ctx:
            calculate("1 / 0")
        self.assertIn("Division by zero", str(ctx.exception))

    def test_empty(self):
        self.assert_invalid("")
        self.assert_invalid("   ")

    def test_letters(self):
        self.assert_invalid("2 + a")

    def test_injection_attempts(self):
        # These must never reach eval/exec of any kind.
        self.assert_invalid("__import__('os').system('id')")
        self.assert_invalid("open('/etc/passwd').read()")
        self.assert_invalid("().__class__.__bases__")
        self.assert_invalid("1; import os")

    def test_unsupported_operators(self):
        self.assert_invalid("2 ** 3")  # exponentiation not supported
        self.assert_invalid("5 % 2")
        self.assert_invalid("5 // 2")
        self.assert_invalid("1 << 2")

    def test_malformed(self):
        self.assert_invalid("2 +")
        self.assert_invalid("(2 + 3")
        self.assert_invalid("2 2")
        self.assert_invalid("..5")
        self.assert_invalid("5..3")

    def test_too_long(self):
        self.assert_invalid("9" * 2000)

    def test_deep_nesting_rejected_gracefully(self):
        # Hundreds of nested parens must raise ValueError, never crash.
        self.assert_invalid("(" * 500 + "1" + ")" * 500)


class TestSafetyBounds(unittest.TestCase):
    def test_result_printable(self):
        # A result within Python's int->str digit limit stays printable.
        result = calculate("10 * 10 * 10")
        self.assertEqual(str(result), "1000")


if __name__ == "__main__":
    unittest.main()
