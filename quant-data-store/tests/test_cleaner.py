import unittest
import pandas as pd
from src.cleaners.stock_cleaner import StockCleaner
from src.database.db_manager import DatabaseManager

class TestStockCleaner(unittest.TestCase):
    def setUp(self):
        self.db_manager = DatabaseManager("000001")
        self.cleaner = StockCleaner(self.db_manager)
        
    def test_clean_data(self):
        # Create test data with duplicates and missing values
        test_data = pd.DataFrame({
            'timestamp': [1630000000, 1630000000, 1630000001],
            'open': [10.0, 10.0, None],
            'high': [11.0, 11.0, 12.0],
            'low': [9.0, 9.0, 8.0],
            'close': [10.5, 10.5, 11.0],
            'volume': [1000000, 1000000, 1200000],
            'amount': [10500000, 10500000, 13200000]
        })
        
        # Clean data
        cleaned_data = self.cleaner.clean(test_data)
        
        # Verify cleaning results
        self.assertEqual(len(cleaned_data), 2)  # Should remove duplicate
        self.assertFalse(cleaned_data['open'].isnull().any())  # Should handle missing values