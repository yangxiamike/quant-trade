import unittest
from unittest.mock import MagicMock
from src.fetchers.stock_fetcher import StockFetcher

class TestStockFetcher(unittest.TestCase):
    def setUp(self):
        self.fetcher = StockFetcher("000001")
        
    def test_fetch_data(self):
        # Mock the API response
        self.fetcher.api_client = MagicMock()
        self.fetcher.api_client.get_kline_data.return_value = {
            'data': [
                {
                    'timestamp': 1630000000,
                    'open': 10.0,
                    'high': 11.0,
                    'low': 9.0,
                    'close': 10.5,
                    'volume': 1000000,
                    'amount': 10500000
                }
            ]
        }
        
        # Test data fetching
        data = self.fetcher.fetch_data('1d', 1630000000, 1630000001)
        self.assertIsNotNone(data)
        self.assertEqual(len(data), 1)