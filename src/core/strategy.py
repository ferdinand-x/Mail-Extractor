from dataclasses import dataclass
from typing import Dict, Type
from abc import ABC, abstractmethod

from src import LOG
from src.config.app_cfg import Site

# 策略注册表（自动维护映射关系）
_strategy_registry: Dict[str, Type['BaseSiteStrategy']] = {}


def strategy(code: str):
    """注解装饰器：将策略类与特定域名绑定"""

    def decorator(cls: Type['BaseSiteStrategy']):
        _strategy_registry[code] = cls
        return cls

    return decorator


def load_strategy(code: str):
    if code not in _strategy_registry or not _strategy_registry[code]:
        LOG.error(f'未注册的域名策略: {code}')
        raise ValueError(f'未注册的域名策略: {code}')
    return _strategy_registry[code]


@dataclass
class Article:
    site_name: str
    site_code: str
    article_subject: str
    article_url: str
    date: str


class BaseSiteStrategy(ABC):
    @abstractmethod
    def do_request(self, site: Site) -> list[Article]:
        """统一请求构造接口"""
        pass
