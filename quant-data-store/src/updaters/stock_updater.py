import time
from updaters.base_updater import BaseUpdater
from fetchers.stock_fetcher import StockFetcher

class StockUpdater(BaseUpdater):
    def __init__(self, symbol: str):
        super().__init__(symbol)
        self.fetcher = StockFetcher(symbol)

    def update(self, timeframe: str):
        try:
            # 获取最新时间戳
            last_timestamp = self._get_last_timestamp(timeframe)
            current_timestamp = int(time.time())

            # 获取新数据
            self.fetcher.fetch_data(timeframe, last_timestamp, current_timestamp)
            
        except Exception as e:
            self.logger.error(f"Error updating data: {e}")

    def _get_last_timestamp(self, timeframe: str) -> int:
        """获取最后更新的时间戳"""
        df = self.db_manager.get_kline_data(timeframe, 0, int(time.time()))
        if df.empty:
            return 0
        return df['timestamp'].max()