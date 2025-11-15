"""
Utility functions for the project
"""
from typing import List, Any, Dict
import json


def format_data(data: Dict[str, Any]) -> str:
    """
    Format data as JSON string.

    Args:
        data: Dictionary to format

    Returns:
        JSON formatted string
    """
    return json.dumps(data, indent=2)


def validate_input(value: Any, expected_type: type) -> bool:
    """
    Validate if a value is of expected type.

    Args:
        value: Value to validate
        expected_type: Expected type

    Returns:
        True if valid, False otherwise
    """
    return isinstance(value, expected_type)


def filter_even_numbers(numbers: List[int]) -> List[int]:
    """
    Filter even numbers from a list.

    Args:
        numbers: List of integers

    Returns:
        List containing only even numbers
    """
    return [num for num in numbers if num % 2 == 0]


def chunk_list(items: List[Any], chunk_size: int) -> List[List[Any]]:
    """
    Split a list into chunks of specified size.

    Args:
        items: List to split
        chunk_size: Size of each chunk

    Returns:
        List of chunks
    """
    return [items[i:i + chunk_size] for i in range(0, len(items), chunk_size)]
