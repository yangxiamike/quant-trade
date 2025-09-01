import sqlite3
import pandas as pd
from pathlib import Path
from utils.logger import Logger
from config.settings import DATA_DIR, TIMEFRAMES

class DatabaseManager:
    def __init__(self, symbol: str):
        self.symbol = symbol
        self.db_path = Path(DATA_DIR) / f"{symbol}.db"
        self.logger = Logger(f"DB_Manager_{symbol}")
        self.ensure_db_exists()

    def ensure_db_exists(self):
        """确保数据库和表结构存在"""
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        
        with sqlite3.connect(str(self.db_path)) as conn:
            for tf in TIMEFRAMES:
                conn.execute(f"""
                CREATE TABLE IF NOT EXISTS kline_{tf} (
                    timestamp INTEGER PRIMARY KEY,
                    open REAL NOT NULL,
                    high REAL NOT NULL,
                    low REAL NOT NULL,
                    close REAL NOT NULL,
                    volume REAL NOT NULL,
                    amount REAL NOT NULL
                )
                """)
                conn.execute(f"CREATE INDEX IF NOT EXISTS idx_{tf}_timestamp ON kline_{tf}(timestamp)")

    def save