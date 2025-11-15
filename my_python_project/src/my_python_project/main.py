"""
Main application module
"""
import sys
import argparse
from typing import List, Optional
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def greet(name: str) -> str:
    """
    Generate a greeting message.

    Args:
        name: Name of the person to greet

    Returns:
        Greeting message
    """
    return f"Hello, {name}! Welcome to My Python Project."


def calculate_sum(numbers: List[float]) -> float:
    """
    Calculate the sum of a list of numbers.

    Args:
        numbers: List of numbers to sum

    Returns:
        Sum of all numbers
    """
    return sum(numbers)


def main(args: Optional[List[str]] = None) -> int:
    """
    Main entry point for the application.

    Args:
        args: Command line arguments (optional)

    Returns:
        Exit code (0 for success, non-zero for failure)
    """
    parser = argparse.ArgumentParser(
        description="My Python Project - A template application"
    )
    parser.add_argument(
        "--name",
        type=str,
        default="World",
        help="Name to greet (default: World)"
    )
    parser.add_argument(
        "--sum",
        type=float,
        nargs="+",
        help="Numbers to sum"
    )
    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="Enable verbose logging"
    )

    parsed_args = parser.parse_args(args)

    if parsed_args.verbose:
        logger.setLevel(logging.DEBUG)
        logger.debug("Verbose mode enabled")

    # Greet the user
    greeting = greet(parsed_args.name)
    print(greeting)
    logger.info(f"Greeted user: {parsed_args.name}")

    # Calculate sum if numbers provided
    if parsed_args.sum:
        result = calculate_sum(parsed_args.sum)
        print(f"Sum of {parsed_args.sum} = {result}")
        logger.info(f"Calculated sum: {result}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
