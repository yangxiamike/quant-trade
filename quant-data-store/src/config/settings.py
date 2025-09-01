
import os
from pathlib import Path

# 基础路径配置
BASE_DIR = Path(__file__).parent.parent.parent
DATA_DIR = os.path.join(BASE_DIR, 'data', 'stocks')

# 数据库配置
DATABASE_SETTINGS = {
    'stocks_path': DATA_DIR
}

# API配置
API_KEYS = {
    'tushare': 'your_tushare_token'
}

# 时间周期配置
TIMEFRAMES = ['1m', '5m', '15m', '1h', '4h', '1d']

# 日志配置
LOG_DIR = os.path.join(BASE_DIR, 'logs')