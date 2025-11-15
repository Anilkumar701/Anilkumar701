#!/usr/bin/env python3
"""
Main application entry point
"""

from src.app import Application


def main():
    """Main function to run the application"""
    app = Application()
    app.run()


if __name__ == "__main__":
    main()
