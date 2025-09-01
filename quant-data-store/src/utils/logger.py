import logging
import os
from config.settings import LOG_DIR

class Logger:
    def __init__(self, name: str):
        self.logger = logging.getLogger(name)
        self.setup_logger()

    def setup_logger(self):
        if not self.logger.handlers:
            self.logger.setLevel(logging.INFO)
            
            # 确保日志目录存在
            os.makedirs(LOG_DIR, exist_ok=True)
            
            # 文件处理器
            fh = logging.FileHandler(os.path.join(LOG_DIR, 'app.log'))
            fh.setLevel(logging.INFO)
            
            # 控制台处理器
            ch = logging.StreamHandler()
            ch.setLevel(logging.INFO)
            
            # 格式化器
            formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            fh.setFormatter(formatter)
            ch.setFormatter(formatter)
            
            self.logger.addHandler(fh)
            self.logger.addHandler(ch)

    def info(self, message: str):
        self.logger.info(message)

    def error(self, message: str):
        self.logger.error(message)