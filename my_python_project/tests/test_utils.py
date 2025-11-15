"""
Tests for utility functions
"""
import pytest
from my_python_project.utils import (
    format_data,
    validate_input,
    filter_even_numbers,
    chunk_list
)


def test_format_data():
    """Test data formatting"""
    data = {"name": "Alice", "age": 30}
    result = format_data(data)
    assert '"name": "Alice"' in result
    assert '"age": 30' in result


def test_validate_input_string():
    """Test validation for string type"""
    assert validate_input("hello", str) is True
    assert validate_input(123, str) is False


def test_validate_input_int():
    """Test validation for integer type"""
    assert validate_input(42, int) is True
    assert validate_input("42", int) is False


def test_validate_input_list():
    """Test validation for list type"""
    assert validate_input([1, 2, 3], list) is True
    assert validate_input((1, 2, 3), list) is False


def test_filter_even_numbers():
    """Test filtering even numbers"""
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    result = filter_even_numbers(numbers)
    assert result == [2, 4, 6, 8, 10]


def test_filter_even_numbers_empty():
    """Test filtering with empty list"""
    result = filter_even_numbers([])
    assert result == []


def test_filter_even_numbers_all_odd():
    """Test filtering with all odd numbers"""
    numbers = [1, 3, 5, 7, 9]
    result = filter_even_numbers(numbers)
    assert result == []


def test_chunk_list():
    """Test chunking a list"""
    items = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    result = chunk_list(items, 3)
    assert result == [[1, 2, 3], [4, 5, 6], [7, 8, 9]]


def test_chunk_list_uneven():
    """Test chunking with uneven division"""
    items = [1, 2, 3, 4, 5]
    result = chunk_list(items, 2)
    assert result == [[1, 2], [3, 4], [5]]


def test_chunk_list_single():
    """Test chunking with chunk size 1"""
    items = [1, 2, 3]
    result = chunk_list(items, 1)
    assert result == [[1], [2], [3]]
