# filepath: src/cleaners/base_cleaner.py
from abc import ABC, abstractmethod
from database.db_manager import DatabaseManager
from utils.logger import Logger

class BaseCleaner(ABC):
    def __init__(self, db_manager: DatabaseManager):
        self.db_manager = db_manager
        self.logger = Logger(self.__class__.__name__)

    @abstractmethod
    def clean(self, data):
        """清洗数据的抽象方法"""
        pass

    def remove_duplicates(self, data):
        """移除重复数据"""
        pass

    def handle_missing_values(self, data):
        """处理缺失值"""
        pass