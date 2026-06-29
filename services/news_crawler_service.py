from __future__ import annotations

import logging
import re
import time
from dataclasses import dataclass
from difflib import SequenceMatcher

from selenium import webdriver
from selenium.webdriver.common.by import By

from config import NEWS_KEYWORD
from repositories.news_repository import NewsRepository

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class CrawledNews:
    title: str
    url: str
    summary: str
    date_text: str


class NaverNewsCrawlerService:
    def __init__(self, repository: NewsRepository | None = None) -> None:
        self.repository = repository or NewsRepository()

    def run(self) -> list[CrawledNews]:
        driver = webdriver.Chrome()
        try:
            driver.get(self._build_url(NEWS_KEYWORD))
            time.sleep(2)
            driver.execute_script("window.scrollTo(0, 1500)")
            time.sleep(1)
            news_contents = driver.find_elements(By.CSS_SELECTOR, ".news_area")

            saved_items: list[CrawledNews] = []
            for news in news_contents:
                title_element = news.find_element(By.CSS_SELECTOR, ".news_tit")
                title = title_element.text
                if not self._is_target_title(title):
                    continue
                if self._is_duplicate(title):
                    continue

                summary = news.find_element(By.CSS_SELECTOR, ".news_dsc").text
                news_info = news.find_elements(By.CLASS_NAME, "info")
                date_text = news_info[1].text if len(news_info) > 1 else ""
                url = str(title_element.get_attribute("href"))
                self.repository.insert(title, url)
                saved_items.append(CrawledNews(title=title, url=url, summary=summary, date_text=date_text))
            logger.info("Saved %s news rows", len(saved_items))
            return saved_items
        finally:
            driver.close()

    def _build_url(self, keyword: str) -> str:
        return "https://search.naver.com/search.naver?sm=tab_hty.top&where=news&ssc=tab.news.all&query={}&sm=tab_opt&sort=1".format(keyword)

    def _is_target_title(self, title: str) -> bool:
        return NEWS_KEYWORD in title and f"[{NEWS_KEYWORD}]" not in title

    def _is_duplicate(self, title: str) -> bool:
        similar_search_title = re.sub(r"\[[^\]]+\]", "", title).lstrip()
        similar_search_title_split = re.sub(r"[^\uAC00-\uD7A30-9a-zA-Z\s]", "", similar_search_title.split()[0])
        similar_db_title = self.repository.select_like(similar_search_title_split)
        if similar_db_title == []:
            return False
        return self._similar_check(similar_db_title[0][2], similar_search_title) > 0.4

    def _similar_check(self, db: str, input_text: str) -> float:
        return SequenceMatcher(None, db.encode("utf-8"), input_text.encode("utf-8")).ratio()
