from abc import ABC, abstractmethod
from database.db_manager import DatabaseManager
from utils.logger import Logger

class BaseFetcher(ABC):
    def __init__(self, symbol: str):
        self.symbol = symbol
        self.db_manager = DatabaseManager(symbol)
        self.logger = Logger(f"Fetcher_{symbol}")

    @abstractmethod
    def fetch_data(self, timeframe: str, start_time: int, end_time: int):
        """获取数据的抽象方法"""
        pass