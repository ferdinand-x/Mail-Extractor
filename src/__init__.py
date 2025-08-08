# mypackage/__init__.py
from .config.app_cfg import AppConfig
from .config.log_cfg import MyLogger

CONFIG: AppConfig = AppConfig.load_app_cfg('../config/app.yaml')
LOG: MyLogger = MyLogger(log_path=CONFIG.log.path)
