import unittest
import pandas as pd
from src.database.db_manager import DatabaseManager

class TestDatabaseManager(unittest.TestCase):
    def setUp(self):
        self.db_manager = DatabaseManager("000001")
        
    def test_save_and_get_kline_data(self):
        # Create test data
        test_data = pd.DataFrame({
            'timestamp': [1630000000],
            'open': [10.0],
            'high': [11.0],
            'low': [9.0],
            'close': [10.5],
            'volume': [1000000],
            'amount': [10500000]
        })
        
        # Save data
        self.db_manager.save_kline_data('1d', test_data)
        
        # Retrieve data
        result = self.db_manager.get_kline_data('1d', 1630000000, 1630000001)
        
        self.assertFalse(result.empty)
        self.assertEqual(len(result), 1)