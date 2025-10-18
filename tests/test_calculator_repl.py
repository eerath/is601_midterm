# Tests for app/calculator_repl

# Imports
import pytest
from app.calculator_repl import calculator_repl
from unittest.mock import patch, Mock
from io import StringIO
import sys

# Test calculator_repl with simulated user input
def test_calculator_repl():
    # Define the sequence of user inputs
    inputs = ["help", 
              "add", "10", "5",
              "undo",
              "redo",
              "subtract", "10", "5",
              "history",
              "clear",
              "save",
              "load",
              "exit"]
    
    # Capture the printed output
    fake_output = StringIO()

    # Patch required methods to control behavior
    with patch("builtins.input", side_effect=inputs), \
    patch("sys.stdout", fake_output), \
    patch("app.calculator.Calculator.save_history") as mock_save, \
    patch("app.operations.OperationFactory.create_operation") as mock_factory, \
    patch("app.calculator.Calculator.show_history") as mock_history, \
    patch("app.calculator.Calculator.clear_history") as mock_clear_history, \
    patch("app.calculator.Calculator.undo") as mock_undo, \
    patch("app.calculator.Calculator.redo") as mock_redo, \
    patch("app.calculator.Calculator.load_history") as mock_load, \
    patch("app.calculator.Calculator.perform_operation", return_value=15):

        mock_operation = Mock()
        mock_factory.return_value = mock_operation
        mock_undo.return_value = False
        mock_redo.return_value = True
        mock_history.return_value = "10 + 5 = 15"
        mock_load.return_value = "History loaded successfully"

        calculator_repl()

    output = fake_output.getvalue()

    assert "Available commands:" in output
    assert "add, subtract, multiply, divide, power, root" in output
    assert "Result: 15" in output
    assert "Calculation History:" in output
    assert "History cleared" in output
    assert "Nothing to undo" in output
    assert "Operation redone" in output
    assert "History saved successfully" in output
    assert "History loaded successfully" in output
    assert "Goodbye!" in output

# Test calculator_repl exceptions
def test_calculator_repl_exceptions():
    # Define user inputs
    inputs = [
        "add", "cancel",
        "hello",
        "load",
        "save",
        "exit"
    ]

    # Capture printed output
    fake_output = StringIO()

    # Patch required methods
    with patch("builtins.input", side_effect=inputs), \
    patch("sys.stdout", fake_output), \
    patch("app.calculator.Calculator.load_history", side_effect=Exception("Error loading history")), \
    patch("app.operations.OperationFactory.create_operation") as mock_factory, \
    patch("app.calculator.Calculator.save_history", side_effect=Exception("Warning: Could not save history")):

        mock_operation = Mock()
        mock_factory.return_value = mock_operation

        calculator_repl()

    output = fake_output.getvalue()

    assert ("Warning: " in output) or ("Error" in output)
    assert "Error loading history" in output
    assert "Unknown command" in output
    assert "Operation cancelled" in output