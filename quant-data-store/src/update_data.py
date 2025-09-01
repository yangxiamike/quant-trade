import schedule
import time
from config.settings import TIMEFRAMES
from updaters.stock_updater import StockUpdater
from utils.logger import Logger

class UpdateService:
    def __init__(self, symbols: list):
        self.symbols = symbols
        self.logger = Logger("UpdateService")

    def update_all_stocks(self):
        """更新所有股票数据"""
        self.logger.info("Starting data update...")
        
        for symbol in self.symbols:
            try:
                updater = StockUpdater(symbol)
                for timeframe in TIMEFRAMES:
                    updater.update(timeframe)
                    
            except Exception as e:
                self.logger.error(f"Error updating {symbol}: {e}")
                continue

    def schedule_updates(self):
        """设置更新计划"""
        # 每天更新日线数据
        schedule.every().day.at("15:30").do(self.update_all_stocks)
        
        # 实时更新分钟数据
        schedule.every(1).minutes.do(self.update_all_stocks)
        
        while True:
            try:
                schedule.run_pending()
                time.sleep(1)
            except KeyboardInterrupt:
                self.logger.info("Update service stopped by user")
                break
            except Exception as e:
                self.logger.error(f"Update service error: {e}")
                time.sleep(60)  # 发生错误时等待1分钟后继续

if __name__ == "__main__":
    # 示例股票列表
    symbols = [
        '000001.SZ',  # 平安银行
        '000002.SZ',  # 万科A
        # 添加更多股票代码
    ]
    
    service = UpdateService(symbols)
    service.schedule_updates()