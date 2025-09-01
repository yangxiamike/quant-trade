from abc import ABC, abstractmethod
from database.db_manager import DatabaseManager
from utils.logger import Logger

class BaseUpdater(ABC):
    def __init__(self, symbol: str):
        self.symbol = symbol
        self.db_manager = DatabaseManager(symbol)
        self.logger = Logger(f"Updater_{symbol}")

    @abstractmethod
    def update(self, timeframe: str):
        """更新数据的抽象方法"""
        pass