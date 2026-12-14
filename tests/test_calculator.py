"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        # Arrange
        calc = Calculator()
        a = 3
        b = 2
        expected = 1

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected



class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        # Arrange
        calc = Calculator()
        a = 6
        b = 7
        expected = 42

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected



class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        # Arrange
        calc = Calculator()
        a = 10
        b = 5
        expected = 2

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected


    def test_divide_zero(self):
        """Test dividing value zero."""
        # Arrange
        calc = Calculator()
        a = 10
        b = 0
        expected = ValueError

        # Raise error
        with pytest.raises(expected) as error_msg:
            calc.divide(a, b)
        assert str(error_msg.value) == "Cannot divide by zero"


class TestInputException:
    """Tests for InvalidInputException."""

    def test_raise_exception_pos_limit(self):
        """Test raise InvalidInputException."""
        calc = Calculator()
        expected = InvalidInputException
        a = 10000001
        b = 1
        with pytest.raises(expected) as excp_msg:
            calc.add(a,b)
        assert str(excp_msg.value) == "Input outside range"

    def test_raise_exception_neg_limit(self):
        """Test raise InvalidInputException."""
        calc = Calculator()
        expected = InvalidInputException
        a = -1
        b = -10000001
        with pytest.raises(expected) as excp_msg:
            calc.add(a, b)
        assert str(excp_msg.value) == "Input outside range"

    def test_boundary_values(self):
        """Test boundary values input for a and b, to kill mutants."""
        calc = Calculator()
        a = 1000000
        b = -1000000
        assert calc.add(a,b) == 0

    def test_subtract_invalid_values(self):
        """Test subtracting outside range values for a and b, to kill mutants."""
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.subtract(1000001, 1)
        with pytest.raises(InvalidInputException):
            calc.subtract(1, 1000001)

    def test_multiply_invalid_values(self):
        """Test multiplying outside range values for a and b, to kill mutants."""
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.multiply(1000001, 1)
        with pytest.raises(InvalidInputException):
            calc.multiply(1, 1000001)

    def test_divide_invalid_values(self):
        """Test dividing outside range values for a and b, to kill mutants."""
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.divide(1000001, 1)
        with pytest.raises(InvalidInputException):
            calc.divide(1, 1000001)
