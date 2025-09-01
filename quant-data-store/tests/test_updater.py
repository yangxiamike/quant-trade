import unittest
from unittest.mock import MagicMock
from src.updaters.stock_updater import StockUpdater

class TestStockUpdater(unittest.TestCase):
    def setUp(self):
        self.updater = StockUpdater("000001")
        
    def test_update(self):
        # Mock fetcher
        self.updater.fetcher = MagicMock()
        
        # Test update process
        self.updater.update('1d')
        
        # Verify fetcher was called
        self.updater.fetcher.fetch_data.assert_called_once()