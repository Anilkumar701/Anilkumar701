"""
Main application class
"""

from src.utils.logger import setup_logger
from src.config import Config


class Application:
    """Main application class"""
    
    def __init__(self):
        self.config = Config()
        self.logger = setup_logger(__name__)
        self.logger.info("Application initialized")
    
    def run(self):
        """Run the application"""
        self.logger.info("Starting application...")
        print("=" * 50)
        print("Welcome to Python Project!")
        print("=" * 50)
        
        # Your application logic here
        self.process_data()
        
        self.logger.info("Application completed successfully")
    
    def process_data(self):
        """Process data - example method"""
        data = [1, 2, 3, 4, 5]
        result = sum(data)
        print(f"\nProcessing data: {data}")
        print(f"Result: {result}")
        return result
