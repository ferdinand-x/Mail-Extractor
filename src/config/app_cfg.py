import yaml
from dataclasses import dataclass


@dataclass
class Site:
    code: str
    name: str
    url: str
    method: str
    # urls: list[str]


@dataclass
class ExcelConfig:
    path: str
    filename: str
    sheet_name_sz: str
    sheet_name_ah: str
    keywords: list[str]


@dataclass
class LogConfig:
    path: str


# 主配置类
@dataclass
class AppConfig:
    sites: list[Site]
    excel: ExcelConfig
    log: LogConfig

    @staticmethod
    def load_app_cfg(file_path: str):
        if file_path:
            # YAML 文件解析与类映射
            with open(file_path, encoding='utf8') as f:
                yaml_data = yaml.safe_load(f)
                app_config = AppConfig(
                    sites=[Site(code=code,
                                name=param['name'],
                                url=param['url'],
                                method=param['method'])
                           for code, param in yaml_data['sites'].items()],

                    excel=ExcelConfig(path=yaml_data['excel']['path'],
                                      filename=yaml_data['excel']['filename'],
                                      sheet_name_sz=yaml_data['excel']['sheet_name_sz'],
                                      sheet_name_ah=yaml_data['excel']['sheet_name_ah'],
                                      keywords=yaml_data['excel']['keywords']),

                    log=LogConfig(path=yaml_data['log']['path']))
                return app_config
