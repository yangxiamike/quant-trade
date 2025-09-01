import sys
from config.settings import TIMEFRAMES
from database.db_manager import DatabaseManager
from fetchers.stock_fetcher import StockFetcher
from utils.logger import Logger
import time

def init_data_fetch(symbols: list):
    """初始化数据获取程序"""
    logger = Logger("InitialFetch")
    logger.info("Starting initial data fetch...")
    
    # 设置时间范围（例如：获取近30天数据）
    end_time = int(time.time())
    start_time = end_time - 30 * 24 * 3600  # 30天前
    
    for symbol in symbols:
        try:
            fetcher = StockFetcher(symbol)
            for timeframe in TIMEFRAMES:
                logger.info(f"Fetching {timeframe} data for {symbol}")
                fetcher.fetch_data(timeframe, start_time, end_time)
                
        except Exception as e:
            logger.error(f"Error fetching data for {symbol}: {e}")
            continue

if __name__ == "__main__":
    # 示例股票列表
    symbols = [
        '000001.SZ',  # 平安银行
        '000002.SZ',  # 万科A
        # 添加更多股票代码
    ]
    
    init_data_fetch(symbols)