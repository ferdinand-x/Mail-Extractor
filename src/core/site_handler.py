import datetime
import json
from typing import Optional

from curl_cffi import requests as curl_requests, Response, CurlError

from src import LOG, CONFIG
from src.config.app_cfg import Site
from src.core.strategy import BaseSiteStrategy, strategy, Article
from bs4 import BeautifulSoup
import time


def curl_request(site: Site, retries=5, timeout=200) -> Optional[Response]:
    retryable_errors = (CurlError, TimeoutError)
    retryable_status_codes = [500, 502, 503, 504]

    for attempt in range(retries):
        try:
            LOG.info(f'抓取[{site.name}]网站数据')
            response = curl_requests.get(
                site.url,
                impersonate='chrome110',
                timeout=timeout
            )
            if response.status_code == 200:
                response.encoding = 'utf-8'
                return response
            LOG.warn(f'[{site.name}] 状态码: {response.status_code}')
            retry_delay = min(2 ** attempt, 10)  # 指数退避，上限10秒
            LOG.warn(f'[{site.name}] 第[{attempt + 1}/{retries}]次重试,[{retry_delay}]秒后重试...')
        except retryable_errors as e:
            retry_delay = min(2 ** attempt, 10)  # 指数退避，上限10秒
            LOG.warn(f'[{site.name}] 第[{attempt + 1}/{retries}]次重试,[{retry_delay}]秒后重试,异常详情[{e}]')
            time.sleep(retry_delay)
        except Exception as e:
            LOG.error(f'[{site.name}] 非预期异常: {e}')
            return None

    LOG.error(f'[{site.name}] 所有重试均失败')
    return None


def parse_json(json_str: json, site: Site) -> list[Article]:
    try:
        articles = [Article(
            site_name=site.name,
            site_code=site.code,
            article_subject=a['title'],
            article_url=a['url'],
            date=datetime.datetime.fromtimestamp(a['date']).strftime('%Y-%m-%d')) for a in json_str['articles']]
        return articles
    except Exception as e:
        LOG.warn(f'[{site.name}] 解析Json出错,异常详情[{e}]')
        return []


@strategy('sz')
class SzSite(BaseSiteStrategy):

    def do_request(self, site: Site) -> list[Article]:
        response = curl_request(site)
        soup = BeautifulSoup(response.text, 'lxml')
        p = soup.find('div', 'listcontent_right')
        if p:
            tags = p.find_all('li')
            articles = [Article(site_name=site.name,
                                site_code=site.code,
                                article_subject=t.find('a').get('title'),
                                article_url=t.find('a').get('href'),
                                date='20' + t.find('span').getText()) for t in tags]
            return articles
        return []


@strategy('nan-shan')
class NanShanSite(BaseSiteStrategy):

    def do_request(self, site: Site) -> list[Article]:
        response = curl_request(site)
        json_str = json.loads(response.text)
        articles = parse_json(json_str, site)
        return articles


@strategy('bao-an')
class NanShanSite(BaseSiteStrategy):

    def do_request(self, site: Site) -> list[Article]:
        response = curl_request(site)
        json_str = json.loads(response.text)
        articles = parse_json(json_str, site)
        return articles


@strategy('fu-tian')
class NanShanSite(BaseSiteStrategy):

    def do_request(self, site: Site) -> list[Article]:
        response = curl_request(site)
        soup = BeautifulSoup(response.text, 'lxml')
        p = soup.find('div', 'Listcont')
        if p:
            tags = p.find_all('div', 'ListconC')
            articles = [Article(site_name=site.name,
                                site_code=site.code,
                                article_subject=t.find('a').get('title'),
                                article_url=t.find('a').get('href'),
                                date=t.find('span').getText()) for t in tags]
            return articles
        return []


@strategy('long-hua')
class NanShanSite(BaseSiteStrategy):

    def do_request(self, site: Site) -> list[Article]:
        response = curl_request(site)
        soup = BeautifulSoup(response.text, 'lxml')
        p = soup.find('div', 'article_list_box caidanList_guidang')
        if p:
            tags = p.find_all('li')
            articles = [Article(site_name=site.name,
                                site_code=site.code,
                                article_subject=t.find('a').get('title'),
                                article_url=t.find('a').get('href'),
                                date=t.find('a').find('i').getText()) for t in tags]
            return articles
        return []


@strategy('long-gang')
class NanShanSite(BaseSiteStrategy):

    def do_request(self, site: Site) -> list[Article]:
        response = curl_request(site)
        soup = BeautifulSoup(response.text, 'lxml')
        p = soup.find('div', 'news_list')
        if p:
            tags = p.find_all('li')
            articles = [Article(site_name=site.name,
                                site_code=site.code,
                                article_subject=t.find('a').getText(),
                                article_url=t.find('a').get('href'),
                                date=t.find('span').getText()) for t in tags]
            return articles
        return []


@strategy('da-peng')
class NanShanSite(BaseSiteStrategy):

    def do_request(self, site: Site) -> list[Article]:
        response = curl_request(site)
        json_str = json.loads(response.text)
        articles = parse_json(json_str, site)
        return articles


@strategy('guang-ming')
class NanShanSite(BaseSiteStrategy):

    def do_request(self, site: Site) -> list[Article]:
        response = curl_request(site)
        json_str = json.loads(response.text)
        articles = parse_json(json_str, site)
        return articles
