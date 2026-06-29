from __future__ import annotations

import asyncio
import logging

from config import configure_logging, validate_settings
from services.news_notifier_service import NewsNotifierService

logger = logging.getLogger(__name__)


async def main():
    configure_logging()
    validate_settings()
    service = NewsNotifierService()
    while True:
        await service.send_latest()
        logger.info("Notifier cycle completed")
        await asyncio.sleep(24 * 60 * 60)


if __name__ == "__main__":
    asyncio.run(main())
