from cleaners.base_cleaner import BaseCleaner
import pandas as pd

class StockCleaner(BaseCleaner):
    def clean(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        清洗股票数据
        1. 移除重复数据
        2. 处理缺失值
        3. 处理异常值
        """
        if data.empty:
            return data
            
        # 移除重复
        data = data.drop_duplicates()
        
        # 处理缺失值
        data = data.fillna(method='ffill')
        
        # 处理异常值
        data = self._handle_outliers(data)
        
        return data
        
    def _handle_outliers(self, data: pd.DataFrame) -> pd.DataFrame:
        """处理异常值"""
        # 可以添加具体的异常值处理逻辑
        return data