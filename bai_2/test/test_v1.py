import unittest
from pathlib import Path
import json
import subprocess
import sys
from starter_v1 import (
is_valid_amount,
validate_order,
calculate_automatic_discount,
calculate_shipping,
solve
)


# Project paths
ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"


class TestAmountValidation(unittest.TestCase):

    def test_zero_amount(self):
        self.assertTrue(is_valid_amount(0))

    def test_negative_amount(self):
        self.assertFalse(is_valid_amount(-1))

    def test_boolean_amount(self):
        self.assertFalse(is_valid_amount(True))

    def test_string_amount(self):
        self.assertFalse(is_valid_amount("30000"))

    def test_range_amount(self):
        self.assertTrue(is_valid_amount(1000000000))
        self.assertFalse(is_valid_amount(1000000001))

    def test_null_amount(self):
        self.assertFalse(is_valid_amount(None))


    def test_float_amount(self):
        self.assertFalse(is_valid_amount(30000.0))

class TestAutomaticDiscount(unittest.TestCase):

    def test_discount_threshold(self):
        actual = calculate_automatic_discount(580000)
        expected = 0

        self.assertEqual(actual, expected)

    def test_discount_activation(self):
        actual = calculate_automatic_discount(580001)
        expected = 69600

        self.assertEqual(actual, expected)

    def test_maximum_discount(self):
        actual = calculate_automatic_discount(10000000)
        expected = 110000

        self.assertEqual(actual, expected)


    def test_discount_rounding(self):
        actual = calculate_automatic_discount(916666)
        expected = 109999

        self.assertEqual(actual, expected)
      

class TestShippingCost(unittest.TestCase):

    def test_free_shipping_threshold(self):
        actual = calculate_shipping({'subtotal': 1170000, 'shipping': 50000})
        expected = 0

        self.assertEqual(actual, expected)

    def test_shipping_cost(self):
        actual = calculate_shipping({'subtotal': 1169999, 'shipping': 50000})
        expected = 50000

        self.assertEqual(actual, expected)

    def test_shipping_cost_higher(self):
        actual = calculate_shipping({'subtotal': 1170001, 'shipping': 50000})
        expected = 0
    
        self.assertEqual(actual, expected)


    def test_zero_shipping(self):
        order = {
            "subtotal": 500000,
            "shipping": 0
        }

        self.assertEqual(calculate_shipping(order), 0)

    def test_maximum_shipping(self):
        order = {
            "subtotal": 0,
            "shipping": 1000000000
        }

        self.assertEqual(
            calculate_shipping(order), 1000000000
        )

class TestValidateOrder(unittest.TestCase):

    def test_valid_order(self):
        order = {'subtotal': 100000, 'shipping': 50000}
        self.assertTrue(validate_order(order))

    def test_invalid_subtotal(self):
        order = {'subtotal': -100000, 'shipping': 50000}
        self.assertFalse(validate_order(order))


    def test_missing_subtotal(self):
        order = {'shipping': 50000}
        self.assertFalse(validate_order(order))

    def test_missing_shipping(self):
        order = {'subtotal': 100000}
        self.assertFalse(validate_order(order))


class TestSolve(unittest.TestCase):

    def test_valid_order(self):

        order = {
            "id": "T01",
            "subtotal": 600000,
            "shipping": 30000
        }

        expected = {
            "id": "T01",
            "automatic_discount": 72000,
            "voucher_discount": 0,
            "shipping": 30000,
            "total": 558000
        }

        actual = solve(order)

        self.assertEqual(actual, expected)

    def test_invalid_order(self):
        order = {
            "id": "T02",
            "subtotal": -100,
            "shipping": 30000
        }

        expected = {
            "id": "T02",
            "error": "INVALID_INPUT"
        }

        self.assertEqual(solve(order), expected)


    def test_missing_required_field(self):
        order = {
            "id": "T04",
            "subtotal": 600000
        }

        expected = {
            "id": "T04",
            "error": "INVALID_INPUT"
        }

        self.assertEqual(solve(order), expected)


class TestDataset(unittest.TestCase):

    def test_extended_dataset(self):

        # Load the input dataset
        with open(DATA_DIR / "custom_test_v1.json", encoding="utf-8") as file:
            orders = json.load(file)

        # Load independently verified expected results
        with open(DATA_DIR / "custom_test_results_v1.json", encoding="utf-8") as file:
            expected_results = json.load(file)

        # Ensure that no test cases are skipped
        self.assertEqual(len(orders), len(expected_results))
        self.assertEqual(len(orders), 28)

        # Compare each order against its expected result
        for order, expected in zip(orders, expected_results):

            with self.subTest(order_id=order["id"]):
                actual = solve(order)
                self.assertEqual(actual, expected)


class TestCLI(unittest.TestCase):

    def test_file_input(self):

        result = subprocess.run(
            [
                sys.executable,
                str(ROOT_DIR / "starter_v1.py"),
                str(DATA_DIR / "custom_test_v1.json")
            ],
            capture_output=True,
            text=True,
            check=True
        )

        actual = json.loads(result.stdout)

        with open(DATA_DIR / "custom_test_results_v1.json", encoding="utf-8") as file:
            expected = json.load(file)

        self.assertEqual(actual, expected)

    def test_stdin_input(self):

        with open(DATA_DIR / "custom_test_v1.json", encoding="utf-8") as file:
            orders = json.load(file)

        result = subprocess.run(
            [sys.executable, str(ROOT_DIR / "starter_v1.py")],
            input=json.dumps(orders),
            capture_output=True,
            text=True,
            check=True
        )

        actual = json.loads(result.stdout)

        with open(DATA_DIR / "custom_test_results_v1.json", encoding="utf-8") as file:
            expected = json.load(file)

        self.assertEqual(actual, expected)

    def test_empty_array(self):

        result = subprocess.run(
            [sys.executable, str(ROOT_DIR / "starter_v1.py")],
            input="[]",
            capture_output=True,
            text=True,
            check=True
        )

        self.assertEqual(json.loads(result.stdout), [])

if __name__ == "__main__":
    unittest.main()