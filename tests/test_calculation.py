# Test Calcuation File

# Imports
import pytest
from decimal import Decimal
from datetime import datetime
from app.calculation import Calculation
from app.exceptions import OperationError
import re
import logging

# Tests for Calculations

# Base Calculation Test
class BaseCalculationTest:
    operation_name: str = None
    valid_test_cases = {}
    invalid_test_cases = {}

    def test_valid_cases(self):
        for name, case in self.valid_test_cases.items():
            calc = Calculation(
                operation=self.operation_name,
                operand1=Decimal(case["a"]),
                operand2=Decimal(case["b"]),
            )
    def test_invalid_cases(self):
        for name, case in self.invalid_test_cases.items():
            with pytest.raises(OperationError, match=re.escape(case["message"])):
                Calculation(
                    operation=self.operation_name,
                    operand1=Decimal(case["a"]),
                    operand2=Decimal(case["b"]),
                )

# Test Addition
class TestAddition(BaseCalculationTest):
    operation_name = "Addition"
    valid_test_cases = {
        "positive_numbers": {"a": "5", "b": "3", "expected": "8"},
        "negative_numbers": {"a": "-5", "b": "-3", "expected": "-8"},
        "mixed_signs": {"a": "-5", "b": "3", "expected": "-2"},
        "zero_sum": {"a": "5", "b": "-5", "expected": "0"},
        "decimals": {"a": "5.5", "b": "3.3", "expected": "8.8"},
        "large_numbers": {
            "a": "1e10",
            "b": "1e10",
            "expected": "20000000000",
        }
    }
    invalid_test_cases = {} # Addition has no invalid cases

# Test Subtraction
class TestSubtraction(BaseCalculationTest):
    operation_name = "Subtraction"
    valid_test_cases = {
        "positive_numbers": {"a": "5", "b": "3", "expected": "2"},
        "negative_numbers": {"a": "-5", "b": "-3", "expected": "-2"},
        "mixed_signs": {"a": "-5", "b": "3", "expected": "-8"},
        "zero_result": {"a": "5", "b": "5", "expected": "0"},
        "decimals": {"a": "5.5", "b": "3.3", "expected": "2.2"},
        "large_numbers": {
            "a": "1e10",
            "b": "1e9",
            "expected": "9000000000"
        },
    }
    invalid_test_cases = {} # Subtraction has no invalid cases

# Test Multiplication
class TestMultiplication(BaseCalculationTest):
    operation_name = "Multiplication"
    valid_test_cases = {
        "positive_numbers": {"a": "5", "b": "3", "expected": "15"},
        "negative_numbers": {"a": "-5", "b": "-3", "expected": "15"},
        "mixed_signs": {"a": "-5", "b": "3", "expected": "-15"},
        "multiply_by_zero": {"a": "5", "b": "0", "expected": "0"},
        "decimals": {"a": "5.5", "b": "3.3", "expected": "18.15"},
        "large_numbers": {
            "a": "1e5",
            "b": "1e5",
            "expected": "10000000000"
        },
    }
    invalid_test_cases = {} # Multiplication has no invalid cases

# Test Division
class TestDivision(BaseCalculationTest):
    operation_name = "Division"
    valid_test_cases = {
        "positive_numbers": {"a": "6", "b": "2", "expected": "3"},
        "negative_numbers": {"a": "-6", "b": "-2", "expected": "3"},
        "mixed_signs": {"a": "-6", "b": "2", "expected": "-3"},
        "decimals": {"a": "5.5", "b": "2", "expected": "2.75"},
        "divide_zero": {"a": "0", "b": "5", "expected": "0"},
    }
    invalid_test_cases = {
        "divide_by_zero": {
            "a": "5",
            "b": "0",
            "error": OperationError,
            "message": "Division by zero is not allowed"
        },
    }

# Test Power
class TestPower(BaseCalculationTest):
    operation_name = "Power"
    valid_test_cases = {
        "positive_base_and_exponent": {"a": "2", "b": "3", "expected": "8"},
        "zero_exponent": {"a": "5", "b": "0", "expected": "1"},
        "one_exponent": {"a": "5", "b": "1", "expected": "5"},
        "decimal_base": {"a": "2.5", "b": "2", "expected": "6.25"},
        "zero_base": {"a": "0", "b": "5", "expected": "0"},
    }
    invalid_test_cases = {
        "negative_exponent": {
            "a": "2",
            "b": "-3",
            "error": OperationError,
            "message": "Negative exponents are not supported."
        },
    }

# Test Root
class TestRoot(BaseCalculationTest):
    operation_name = "Root"
    valid_test_cases = {
        "square_root": {"a": "9", "b": "2", "expected": "3"},
        "cube_root": {"a": "27", "b": "3", "expected": "3"},
        "fourth_root": {"a": "16", "b": "4", "expected": "2"},
        "decimal_root": {"a": "2.25", "b": "2", "expected": "1.5"},
    }
    invalid_test_cases = {
        "negative_base": {
            "a": "-9",
            "b": "2",
            "error": OperationError,
            "message": "Cannot calculate root of negative number"
        },
        "zero_root": {
            "a": "9",
            "b": "0",
            "error": OperationError,
            "message": "Zero root is undefined"
        },
    }

# Test Modulus
class TestModulus(BaseCalculationTest):
    operation_name = "Modulus"
    valid_test_cases = {
        "positive_numbers": {"a": "10", "b": "3", "expected": "1"},
        "b_greater_than_a": {"a": "3", "b": "10", "expected": "3"},
        "negative_a": {"a": "-10", "b": "3", "expected": "-1"},
        "negative_b": {"a": "10", "b": "-3", "expected": "1"},
        "both_negative": {"a": "-10", "b": "-3", "expected": "-1"},
        "decimal_modulus": {"a": "5.5", "b": "2", "expected": "1.5"},
    }
    invalid_test_cases = {
        "modulus_by_zero": {
            "a": "10",
            "b": "0",
            "error": OperationError,
            "message": "Division by zero is not allowed"
        }
    }

# Test Integer Division
class TestIntegerDivision(BaseCalculationTest):
    operation_name = "IntegerDivision"
    valid_test_cases = {
        "positive_numbers": {"a": "10", "b": "3", "expected": "3"},
        "b_greater_than_a": {"a": "3", "b": "10", "expected": "0"},
        "negative_a": {"a": "-10", "b": "3", "expected": "-3"},
        "negative_b": {"a": "10", "b": "-3", "expected": "-3"},
        "both_negative": {"a": "-10", "b": "-3", "expected": "3"},
        "decimal_division": {"a": "5.5", "b": "2", "expected": "2"},
    }
    invalid_test_cases = {
        "division_by_zero": {
            "a": "10",
            "b": "0",
            "error": OperationError,
            "message": "Division by zero is not allowed"
        }
    }

# Test Percentage
class TestPercentage(BaseCalculationTest):
    operation_name = "Percentage"
    valid_test_cases = {
        "simple_percentage": {"a": "50", "b": "200", "expected": "25"},
        "a_greater_than_b": {"a": "250", "b": "200", "expected": "125"},
        "decimal_values": {"a": "2.5", "b": "5", "expected": "50"},
        "negative_a": {"a": "-50", "b": "200", "expected": "-25"},
        "negative_b": {"a": "50", "b": "-200", "expected": "-25"},
    }
    invalid_test_cases = {
        "percentage_by_zero": {
            "a": "50",
            "b": "0",
            "error": OperationError,
            "message": "Division by zero is not allowed."
        }
    }

# Test Absolute Difference
class TestAbsoluteDifference(BaseCalculationTest):
    operation_name = "AbsoluteDifference"
    valid_test_cases = {
        "positive_numbers": {"a": "10", "b": "3", "expected": "7"},
        "b_greater_than_a": {"a": "3", "b": "10", "expected": "7"},
        "negative_a": {"a": "-10", "b": "3", "expected": "13"},
        "negative_b": {"a": "10", "b": "-3", "expected": "13"},
        "both_negative": {"a": "-10", "b": "-3", "expected": "7"},
        "decimals": {"a": "5.5", "b": "2.2", "expected": "3.3"},
        "zero_difference": {"a": "5", "b": "5", "expected": "0"},
    }
    invalid_test_cases = {} # Absolute Difference has no invalid cases

# Test Unknown Operation
def test_unknown_operation():
    with pytest.raises(OperationError, match="Unknown operation"):
        Calculation(operation="Unknown", operand1=Decimal("2"), operand2=Decimal("3"))

# Test to Dictionary
def test_to_dict():
    calc = Calculation(operation="Addition", operand1=Decimal("2"), operand2=Decimal("3"))
    result_dict = calc._to_dict()
    assert result_dict ==  {
        "operation": "Addition",
        "operand1": "2",
        "operand2": "3",
        "result": "5",
        "timestamp": calc.timestamp.isoformat()
    }

# Test from Dictionary
def test_from_dict():
    data = {
        "operation": "Addition",
        "operand1": "2",
        "operand2": "3",
        "result": "5",
        "timestamp": datetime.now().isoformat()
    }
    calc = Calculation.from_dict(data)
    assert calc.operation == "Addition"
    assert calc.operand1 == Decimal("2")
    assert calc.operand2 == Decimal("3")
    assert calc.result == Decimal("5")

# Test Invalid from Dictionary
def test_invalid_from_dict():
    data = {
        "operation": "Addition",
        "operand1": "invalid",
        "operand2": "3",
        "result": "5",
        "timestamp": datetime.now().isoformat()
    }
    with pytest.raises(OperationError, match="Invalid calculation data"):
        Calculation.from_dict(data)

# Test Formating of Results
def test_format_result():
    calc = Calculation(operation="Division", operand1=Decimal("1"), operand2=Decimal("3"))
    assert calc.format_result(precision=2) == "0.33"
    assert calc.format_result(precision=10) == "0.3333333333"

# Test Equality
def test_equality():
    calc1 = Calculation(operation="Addition", operand1=Decimal("2"), operand2=Decimal("3"))
    calc2 = Calculation(operation="Addition", operand1=Decimal("2"), operand2=Decimal("3"))
    calc3 = Calculation(operation="Subtraction", operand1=Decimal("5"), operand2=Decimal("3"))
    assert calc1 == calc2
    assert calc1 != calc3

# Test for Logging Warning
def test_from_dict_result_mismatch(caplog):
    data = {
        "operation": "Addition",
        "operand1": "2",
        "operand2": "3",
        "result": "10",  # Incorrect result to trigger logging.warning
        "timestamp": datetime.now().isoformat()
    }

    with caplog.at_level(logging.WARNING):
        calc = Calculation.from_dict(data)

    assert "Loaded calculation result 10 differs from computed result 5" in caplog.text
