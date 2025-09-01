import tushare as ts
from fetchers.base_fetcher import BaseFetcher
from config.settings import API_KEYS

class StockFetcher(BaseFetcher):
    def __init__(self, symbol: str):
        super().__init__(symbol)
        ts.set_token(API_KEYS['tushare'])
        self.pro = ts.pro_api()

    def fetch_data(self, timeframe: str, start_time: int, end_time: int):
        try:
            # 使用tushare获取数据
            df = self.pro.daily(ts_code=self.symbol, 
                              start_date=str(start_time),
                              end_date=str(end_time))
            
            # 数据清洗和转换
            df = self._process_data(df)
            
            # 保存数据
            self.db_manager.save_kline_data(timeframe, df)
            
        except Exception as e:
            self.logger.error(f"Error fetching data: {e}")

    def _process_data(self, df):
        """处理原始数据"""
        # 重命名列以匹配数据库结构
        df = df.rename(columns={
            'trade_date': 'timestamp',
            'vol': 'volume'
        })
        return df