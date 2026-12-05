import unittest
from pathlib import Path
import json
import subprocess
import sys


# Project paths
ROOT_DIR = Path(__file__).resolve().parents[1]
PROJECT_DIR = ROOT_DIR.parent

# Version 1 paths
V1_DIR = PROJECT_DIR / "bai_2"
V1_DATA_DIR = V1_DIR / "data"

# Version 2 paths
V2_DIR = ROOT_DIR
DATA_DIR = V2_DIR / "data"

# Allow imports from both assignment folders
sys.path.insert(0, str(V1_DIR))
sys.path.insert(0, str(V2_DIR))


# Import the original version for regression testing
from starter_v1 import solve as solve_v1

# Import version 2 functions for automated testing
from starter_v2 import (
    is_valid_amount,
    validate_order,
    calculate_automatic_discount,
    calculate_shipping,
    solve
)

# Test monetary data types and permitted ranges
class TestAmountValidation(unittest.TestCase):

    def test_zero_amount(self):
        self.assertTrue(is_valid_amount(0))

    def test_negative_amount(self):
        self.assertFalse(is_valid_amount(-1))

    def test_boolean_amount(self):
        self.assertFalse(is_valid_amount(True))
        self.assertFalse(is_valid_amount(False))

    def test_string_amount(self):
        self.assertFalse(is_valid_amount("30000"))

    def test_range_amount(self):
        self.assertTrue(is_valid_amount(1000000000))
        self.assertFalse(is_valid_amount(1000000001))

    def test_null_amount(self):
        self.assertFalse(is_valid_amount(None))

    def test_float_amount(self):
        self.assertFalse(is_valid_amount(30000.0))
        self.assertFalse(is_valid_amount(30000.5))


# Test automatic discounts based on eligible product value
class TestAutomaticDiscount(unittest.TestCase):

    def test_zero_eligible(self):
        self.assertEqual(calculate_automatic_discount(0), 0)

    def test_below_discount_threshold(self):
        actual = calculate_automatic_discount(579999)
        expected = 0

        self.assertEqual(actual, expected)

    def test_discount_threshold(self):
        actual = calculate_automatic_discount(580000)
        expected = 0

        self.assertEqual(actual, expected)

    def test_discount_activation(self):
        actual = calculate_automatic_discount(580001)
        expected = 69600

        self.assertEqual(actual, expected)

    def test_standard_discount(self):
        actual = calculate_automatic_discount(600000)
        expected = 72000

        self.assertEqual(actual, expected)

    def test_maximum_discount(self):
        actual = calculate_automatic_discount(10000000)
        expected = 110000

        self.assertEqual(actual, expected)

    def test_discount_rounding(self):
        actual = calculate_automatic_discount(916666)
        expected = 109999

        self.assertEqual(actual, expected)

    def test_discount_cap_boundary(self):
        actual = calculate_automatic_discount(916667)
        expected = 110000

        self.assertEqual(actual, expected)


# Test shipping based on the full subtotal, not eligible
class TestShippingCost(unittest.TestCase):

    def test_free_shipping_threshold(self):
        order = {
            "subtotal": 1170000,
            "eligible": 600000,
            "shipping": 50000
        }

        self.assertEqual(calculate_shipping(order), 0)

    def test_shipping_cost(self):
        order = {
            "subtotal": 1169999,
            "eligible": 600000,
            "shipping": 50000
        }

        self.assertEqual(calculate_shipping(order), 50000)

    def test_shipping_cost_higher(self):
        order = {
            "subtotal": 1170001,
            "eligible": 600000,
            "shipping": 50000
        }

        self.assertEqual(calculate_shipping(order), 0)

    def test_zero_shipping(self):
        order = {
            "subtotal": 500000,
            "eligible": 300000,
            "shipping": 0
        }

        self.assertEqual(calculate_shipping(order), 0)

    def test_maximum_shipping(self):
        order = {
            "subtotal": 0,
            "eligible": 0,
            "shipping": 1000000000
        }

        self.assertEqual(calculate_shipping(order), 1000000000)

    def test_free_shipping_with_zero_eligible(self):
        order = {
            "subtotal": 1170000,
            "eligible": 0,
            "shipping": 30000
        }

        self.assertEqual(calculate_shipping(order), 0)


# Test required fields and the relationship between eligible and subtotal
class TestValidateOrder(unittest.TestCase):

    def test_valid_order(self):
        order = {
            "subtotal": 100000,
            "eligible": 80000,
            "shipping": 50000
        }

        self.assertTrue(validate_order(order))

    def test_invalid_subtotal(self):
        order = {
            "subtotal": -100000,
            "eligible": 0,
            "shipping": 50000
        }

        self.assertFalse(validate_order(order))

    def test_invalid_shipping(self):
        order = {
            "subtotal": 100000,
            "eligible": 80000,
            "shipping": -1
        }

        self.assertFalse(validate_order(order))

    def test_missing_subtotal(self):
        order = {
            "eligible": 80000,
            "shipping": 50000
        }

        self.assertFalse(validate_order(order))

    def test_missing_shipping(self):
        order = {
            "subtotal": 100000,
            "eligible": 80000
        }

        self.assertFalse(validate_order(order))

    def test_missing_eligible(self):
        order = {
            "subtotal": 100000,
            "shipping": 50000
        }

        self.assertFalse(validate_order(order))

    def test_zero_eligible(self):
        order = {
            "subtotal": 600000,
            "eligible": 0,
            "shipping": 30000
        }

        self.assertTrue(validate_order(order))

    def test_eligible_equal_subtotal(self):
        order = {
            "subtotal": 600000,
            "eligible": 600000,
            "shipping": 30000
        }

        self.assertTrue(validate_order(order))

    def test_eligible_exceeds_subtotal(self):
        order = {
            "subtotal": 600000,
            "eligible": 600001,
            "shipping": 30000
        }

        self.assertFalse(validate_order(order))

    def test_negative_eligible(self):
        order = {
            "subtotal": 600000,
            "eligible": -1,
            "shipping": 30000
        }

        self.assertFalse(validate_order(order))

    def test_invalid_eligible_types(self):
        invalid_values = [
            True,
            False,
            "300000",
            None,
            300000.0,
            300000.5
        ]

        for eligible in invalid_values:
            with self.subTest(eligible=eligible):
                order = {
                    "subtotal": 600000,
                    "eligible": eligible,
                    "shipping": 30000
                }

                self.assertFalse(validate_order(order))

    def test_maximum_eligible(self):
        order = {
            "subtotal": 1000000000,
            "eligible": 1000000000,
            "shipping": 30000
        }

        self.assertTrue(validate_order(order))

    def test_eligible_above_maximum(self):
        order = {
            "subtotal": 1000000000,
            "eligible": 1000000001,
            "shipping": 30000
        }

        self.assertFalse(validate_order(order))


# Test complete order processing and output structure
class TestSolve(unittest.TestCase):

    def test_valid_order(self):
        order = {
            "id": "T01",
            "subtotal": 600000,
            "eligible": 600000,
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
            "eligible": 0,
            "shipping": 30000
        }

        expected = {
            "id": "T02",
            "error": "INVALID_INPUT"
        }

        self.assertEqual(solve(order), expected)

    def test_missing_required_field(self):
        order = {
            "id": "T03",
            "subtotal": 600000,
            "eligible": 500000
        }

        expected = {
            "id": "T03",
            "error": "INVALID_INPUT"
        }

        self.assertEqual(solve(order), expected)

    def test_missing_eligible(self):
        order = {
            "id": "T04",
            "subtotal": 600000,
            "shipping": 30000
        }

        expected = {
            "id": "T04",
            "error": "INVALID_INPUT"
        }

        self.assertEqual(solve(order), expected)

    def test_partial_eligible_discount(self):
        order = {
            "id": "T05",
            "subtotal": 1000000,
            "eligible": 600000,
            "shipping": 30000
        }

        expected = {
            "id": "T05",
            "automatic_discount": 72000,
            "voucher_discount": 0,
            "shipping": 30000,
            "total": 958000
        }

        self.assertEqual(solve(order), expected)

    def test_eligible_below_discount_threshold(self):
        order = {
            "id": "T06",
            "subtotal": 1000000,
            "eligible": 580000,
            "shipping": 30000
        }

        expected = {
            "id": "T06",
            "automatic_discount": 0,
            "voucher_discount": 0,
            "shipping": 30000,
            "total": 1030000
        }

        self.assertEqual(solve(order), expected)

    def test_free_shipping_with_partial_eligible(self):
        order = {
            "id": "T07",
            "subtotal": 1170000,
            "eligible": 600000,
            "shipping": 30000
        }

        expected = {
            "id": "T07",
            "automatic_discount": 72000,
            "voucher_discount": 0,
            "shipping": 0,
            "total": 1098000
        }

        self.assertEqual(solve(order), expected)

    def test_free_shipping_without_discount(self):
        order = {
            "id": "T08",
            "subtotal": 1170000,
            "eligible": 0,
            "shipping": 30000
        }

        expected = {
            "id": "T08",
            "automatic_discount": 0,
            "voucher_discount": 0,
            "shipping": 0,
            "total": 1170000
        }

        self.assertEqual(solve(order), expected)

    def test_eligible_exceeds_subtotal(self):
        order = {
            "id": "T09",
            "subtotal": 600000,
            "eligible": 600001,
            "shipping": 30000
        }

        expected = {
            "id": "T09",
            "error": "INVALID_INPUT"
        }

        self.assertEqual(solve(order), expected)

    def test_ignore_extra_fields(self):
        order = {
            "id": "T10",
            "subtotal": 1000000,
            "eligible": 600000,
            "shipping": 30000,
            "voucher_discount": 50000,
            "note": "Extra information"
        }

        expected = {
            "id": "T10",
            "automatic_discount": 72000,
            "voucher_discount": 0,
            "shipping": 30000,
            "total": 958000
        }

        self.assertEqual(solve(order), expected)


# Test the official sample and extended v2 dataset
class TestDataset(unittest.TestCase):

    def test_official_sample(self):
        with open(DATA_DIR / "sample_v2.json", encoding="utf-8") as file:
            orders = json.load(file)

        expected_results = [
            {
                "id": "S1",
                "automatic_discount": 0,
                "voucher_discount": 0,
                "shipping": 30000,
                "total": 30000
            },
            {
                "id": "S2",
                "automatic_discount": 0,
                "voucher_discount": 0,
                "shipping": 30000,
                "total": 30001
            },
            {
                "id": "S3",
                "automatic_discount": 0,
                "voucher_discount": 0,
                "shipping": 30000,
                "total": 609999
            }
        ]

        actual_results = [solve(order) for order in orders]

        self.assertEqual(actual_results, expected_results)

    def test_extended_dataset(self):

        # Load the v2 input dataset
        with open(DATA_DIR / "custom_test_v2.json", encoding="utf-8") as file:
            orders = json.load(file)

        # Load independently verified expected results
        with open(DATA_DIR / "custom_test_results_v2.json", encoding="utf-8") as file:
            expected_results = json.load(file)

        # Ensure that no test cases are skipped
        self.assertEqual(len(orders), len(expected_results))
        self.assertEqual(len(orders), 25)

        # Compare each order against its expected result
        for order, expected in zip(orders, expected_results):
            with self.subTest(order_id=order["id"]):
                actual = solve(order)
                self.assertEqual(actual, expected)


# Test file input, standard input and JSON output
class TestCLI(unittest.TestCase):

    def test_file_input(self):
        result = subprocess.run(
            [
                sys.executable,
                str(ROOT_DIR / "starter_v2.py"),
                str(DATA_DIR / "custom_test_v2.json")
            ],
            capture_output=True,
            text=True,
            check=True,
            timeout=10
        )

        actual = json.loads(result.stdout)

        with open(DATA_DIR / "custom_test_results_v2.json", encoding="utf-8") as file:
            expected = json.load(file)

        self.assertEqual(actual, expected)

    def test_stdin_input(self):
        with open(DATA_DIR / "custom_test_v2.json", encoding="utf-8") as file:
            orders = json.load(file)

        result = subprocess.run(
            [sys.executable, str(ROOT_DIR / "starter_v2.py")],
            input=json.dumps(orders),
            capture_output=True,
            text=True,
            check=True,
            timeout=10
        )

        actual = json.loads(result.stdout)

        with open(DATA_DIR / "custom_test_results_v2.json", encoding="utf-8") as file:
            expected = json.load(file)

        self.assertEqual(actual, expected)

    def test_empty_array(self):
        result = subprocess.run(
            [sys.executable, str(ROOT_DIR / "starter_v2.py")],
            input="[]",
            capture_output=True,
            text=True,
            check=True,
            timeout=10
        )

        self.assertEqual(json.loads(result.stdout), [])


# Verify that v2 preserves v1 behaviour when eligible equals subtotal

# Verify that v2 preserves v1 behaviour when eligible equals subtotal
class TestRegression(unittest.TestCase):

    def test_sample_regression(self):

        # Load the original sample from bai_2
        with open(V1_DATA_DIR / "sample_v1.json", encoding="utf-8") as file:
            orders = json.load(file)

        self.assertEqual(len(orders), 3)

        for order in orders:
            with self.subTest(order_id=order["id"]):

                # Create a v2 order without modifying the original
                order_v2 = order.copy()
                order_v2["eligible"] = order["subtotal"]

                expected = solve_v1(order)
                actual = solve(order_v2)

                self.assertEqual(actual, expected)

    def test_extended_regression(self):

        # Load the original v1 dataset from bai_2
        with open(V1_DATA_DIR / "custom_test.json", encoding="utf-8") as file:
            orders = json.load(file)

        # Load the verified v1 expected results
        with open(V1_DATA_DIR / "custom_test_results.json", encoding="utf-8") as file:
            expected_results = json.load(file)

        # Ensure that all original v1 test cases are included
        self.assertEqual(len(orders), len(expected_results))
        self.assertEqual(len(orders), 28)

        for order, expected in zip(orders, expected_results):
            with self.subTest(order_id=order["id"]):

                # Preserve the original v1 order
                order_v2 = order.copy()

                # Add eligible while preserving invalid input values
                if "subtotal" in order:
                    order_v2["eligible"] = order["subtotal"]

                result_v1 = solve_v1(order)
                result_v2 = solve(order_v2)

                # Verify v1 against its original expected result
                self.assertEqual(result_v1, expected)

                # Verify that v2 preserves v1 behaviour
                self.assertEqual(result_v2, result_v1)


if __name__ == "__main__":
    unittest.main()
