from __future__ import annotations

import logging
import schedule
import time

from config import configure_logging, validate_settings
from services.news_crawler_service import NaverNewsCrawlerService

logger = logging.getLogger(__name__)


def main() -> None:
    configure_logging()
    validate_settings()
    service = NaverNewsCrawlerService()
    schedule.every(10).minutes.do(service.run)
    logger.info("News crawler scheduled every 10 minutes")
    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    main()
