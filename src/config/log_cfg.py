import os
import logging
from logging.handlers import TimedRotatingFileHandler
import datetime


class MyLogger:
    def __init__(self, log_path='logs/', log_level=logging.INFO):
        self.log_path = log_path
        os.makedirs(self.log_path, exist_ok=True)
        self.logger = self._configure_logger(log_level)

    def _configure_logger(self, log_level):
        my_logger = logging.getLogger()
        my_logger.setLevel(log_level)

        current_date = datetime.datetime.now().strftime('%Y-%m-%d')
        log_file_name = f'{self.log_path}/{current_date}.log'

        # 设置文件处理器，并指定编码为UTF-8
        handler = TimedRotatingFileHandler(log_file_name, when='midnight', backupCount=30, encoding='utf-8')
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        my_logger.addHandler(handler)
        return my_logger

    def info(self, message):
        self.logger.setLevel(logging.INFO)
        self.logger.info(message)

    def error(self, message):
        self.logger.setLevel(logging.ERROR)
        self.logger.error(message)

    def debug(self, message):
        self.logger.setLevel(logging.DEBUG)
        self.logger.debug(message)

    def warn(self, message):
        self.logger.setLevel(logging.WARNING)
        self.logger.warning(message)
