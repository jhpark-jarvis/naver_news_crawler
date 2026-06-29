from __future__ import annotations

import datetime
import logging

import telegram

from config import TELEGRAM_CHAT_ID, TELEGRAM_TOKEN
from repositories.news_repository import NewsRepository

logger = logging.getLogger(__name__)


class NewsNotifierService:
    def __init__(self, repository: NewsRepository | None = None) -> None:
        self.repository = repository or NewsRepository()

    async def send_latest(self) -> None:
        bot = telegram.Bot(token=TELEGRAM_TOKEN)
        rows = self.repository.select_grouped_recent()
        message = self._build_message(rows)
        await self._send_chunked(bot, TELEGRAM_CHAT_ID, message)
        logger.info("Sent %s news rows to Telegram", len(rows))

    def _build_message(self, rows) -> str:
        result = "----------------------------"
        for row in rows:
            result += "\nTitle : " + row[2]
            result += "\nUrl : " + row[3]
            result += "\n----------------------------"
        t_string = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        result += "\n실행시각 : " + t_string
        return result

    async def _send_chunked(self, bot, chat_id: str, message: str) -> None:
        if len(message) > 4096:
            for i in range(0, len(message), 4096):
                await bot.send_message(chat_id, message[i:i + 4096])
        else:
            await bot.send_message(chat_id, message)
