"""
Tests for main module
"""
import pytest
from my_python_project.main import greet, calculate_sum


def test_greet_default():
    """Test greeting with a name"""
    result = greet("Alice")
    assert result == "Hello, Alice! Welcome to My Python Project."


def test_greet_empty():
    """Test greeting with empty string"""
    result = greet("")
    assert "Welcome to My Python Project" in result


def test_calculate_sum_positive():
    """Test sum calculation with positive numbers"""
    numbers = [1, 2, 3, 4, 5]
    result = calculate_sum(numbers)
    assert result == 15


def test_calculate_sum_negative():
    """Test sum calculation with negative numbers"""
    numbers = [-1, -2, -3]
    result = calculate_sum(numbers)
    assert result == -6


def test_calculate_sum_mixed():
    """Test sum calculation with mixed numbers"""
    numbers = [10, -5, 3, -2]
    result = calculate_sum(numbers)
    assert result == 6


def test_calculate_sum_empty():
    """Test sum calculation with empty list"""
    numbers = []
    result = calculate_sum(numbers)
    assert result == 0


def test_calculate_sum_floats():
    """Test sum calculation with floating point numbers"""
    numbers = [1.5, 2.5, 3.0]
    result = calculate_sum(numbers)
    assert result == 7.0
