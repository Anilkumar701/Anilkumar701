"""
Tests for main application
"""

import unittest
from src.app import Application


class TestApplication(unittest.TestCase):
    """Test cases for Application class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.app = Application()
    
    def test_initialization(self):
        """Test application initialization"""
        self.assertIsNotNone(self.app)
        self.assertIsNotNone(self.app.config)
        self.assertIsNotNone(self.app.logger)
    
    def test_process_data(self):
        """Test data processing"""
        result = self.app.process_data()
        self.assertEqual(result, 15)


if __name__ == '__main__':
    unittest.main()
