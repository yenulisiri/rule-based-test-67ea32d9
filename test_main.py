import unittest
from unittest.mock import patch, MagicMock
from io import StringIO

from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
    
    def test_add_positive_numbers(self):
        result = self.calculator.add(5, 3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)
    
    def test_add_negative_numbers(self):
        result = self.calculator.add(-5, -3)
        self.assertEqual(result, -8)
        self.assertEqual(self.calculator.getResult(), -8)

    def test_add_mixed_numbers(self):
        result = self.calculator.add(5, -3)
        self.assertEqual(result, 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_add_zero(self):
        result = self.calculator.add(5, 0)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(5, 3)
        self.assertEqual(result, 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-5, -3)
        self.assertEqual(result, -2)
        self.assertEqual(self.calculator.getResult(), -2)

    def test_subtract_mixed_numbers(self):
        result = self.calculator.subtract(5, -3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_subtract_zero(self):
        result = self.calculator.subtract(5, 0)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(5, 3)
        self.assertEqual(result, 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_multiply_negative_numbers(self):
        result = self.calculator.multiply(-5, -3)
        self.assertEqual(result, 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_multiply_mixed_numbers(self):
        result = self.calculator.multiply(5, -3)
        self.assertEqual(result, -15)
        self.assertEqual(self.calculator.getResult(), -15)

    def test_multiply_zero(self):
        result = self.calculator.multiply(5, 0)
        self.assertEqual(result, 0)
        self.assertEqual(self.calculator.getResult(), 0)

    def test_divide_positive_numbers(self):
        result = self.calculator.divide(10, 2)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-10, -2)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_divide_mixed_numbers(self):
        result = self.calculator.divide(10, -2)
        self.assertEqual(result, -5)
        self.assertEqual(self.calculator.getResult(), -5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10, 0)
        self.assertEqual(str(context.exception), "Cannot divide by zero")
        self.assertEqual(self.calculator.getResult(), -5)

    def test_clear_result(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0)

    def test_get_result(self):
        self.calculator.add(5, 3)
        self.assertEqual(self.calculator.getResult(), 8)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.ui = CalculatorUI()
        self.ui.calculator.result = 10  # Initialize with non-zero value

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_addition_operation(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Enter first number: ", mock_stdout.getvalue())
        self.assertIn("Enter second number: ", mock_stdout.getvalue())
        self.assertIn("5.0 + 3.0 = 8.0", mock_stdout.getvalue())
        self.assertIn("Thank you for using Calculator!", mock_stdout.getvalue())
        self.assertEqual(self.ui.calculator.getResult(), 8)

    @patch('builtins.input', side_effect=['2', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_subtraction_operation(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Enter first number: ", mock_stdout.getvalue())
        self.assertIn("Enter second number: ", mock_stdout.getvalue())
        self.assertIn("5.0 - 3.0 = 2.0", mock_stdout.getvalue())
        self.assertIn("Thank you for using Calculator!", mock_stdout.getvalue())
        self.assertEqual(self.ui.calculator.getResult(), 2)

    @patch('builtins.input', side_effect=['3', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_multiplication_operation(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Enter first number: ", mock_stdout.getvalue())
        self.assertIn("Enter second number: ", mock_stdout.getvalue())
        self.assertIn("5.0 * 3.0 = 15.0", mock_stdout.getvalue())
        self.assertIn("Thank you for using Calculator!", mock_stdout.getvalue())
        self.assertEqual(self.ui.calculator.getResult(), 15)

    @patch('builtins.input', side_effect=['4', '6', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_division_operation(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Enter first number: ", mock_stdout.getvalue())
        self.assertIn("Enter second number: ", mock_stdout.getvalue())
        self.assertIn("6.0 / 3.0 = 2.0", mock_stdout.getvalue())
        self.assertIn("Thank you for using Calculator!", mock_stdout.getvalue())
        self.assertEqual(self.ui.calculator.getResult(), 2)

    @patch('builtins.input', side_effect=['4', '6', '0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_division_by_zero_handling(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Enter first number: ", mock_stdout.getvalue())
        self.assertIn("Enter second number: ", mock_stdout.getvalue())
        self.assertIn("Error: Cannot divide by zero", mock_stdout.getvalue())
        self.assertIn("Thank you for using Calculator!", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_clear_operation(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Calculator cleared!", mock_stdout.getvalue())
        self.assertIn("Thank you for using Calculator!", mock_stdout.getvalue())
        self.assertEqual(self.ui.calculator.getResult(), 0)

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_choice(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Invalid choice! Please enter 1-6.", mock_stdout.getvalue())
        self.assertIn("Thank you for using Calculator!", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['a', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_number_input(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Please enter a valid number!", mock_stdout.getvalue())
        self.assertIn("Thank you for using Calculator!", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=[KeyboardInterrupt])
    @patch('sys.stdout', new_callable=StringIO)
    def test_keyboard_interrupt(self, mock_stdout, mock_input):
        self.ui.start()
        self.assertIn("Goodbye!", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['1', '5', '3'])
    def test_get_number_input_valid(self, mock_input):
        self.assertEqual(self.ui.getNumberInput("Enter a number: "), 5.0)

    @patch('builtins.input', side_effect=['invalid', '5'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_get_number_input_invalid(self, mock_stdout, mock_input):
         with patch.object(self.ui, 'getNumberInput', side_effect=[ValueError, 5.0]) as mock_get_number:
                self.ui.getNumberInput("Enter a number: ")

if __name__ == '__main__':
    unittest.main()