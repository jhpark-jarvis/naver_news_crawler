from __future__ import annotations

import sqlite3
from datetime import datetime

from config import DB_PATH


class NewsRepository:
    def insert(self, title: str, url: str) -> None:
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                'INSERT INTO T_News VALUES(NULL, datetime("now"), ?, ?);',
                (title, url),
            )

    def select(self, title: str | None):
        with sqlite3.connect(DB_PATH) as conn:
            t_string = datetime.now().strftime("%Y-%m-%d")
            query = 'SELECT * FROM T_News WHERE RegDT >= "{}"'.format(t_string)

            if title is not None:
                title = title.replace("'", "''").replace('"', '""')
                query = "SELECT * FROM T_News WHERE RegDT >= '{0}' AND Title = \'{1}\'".format(t_string, title)

            return conn.execute(query).fetchall()

    def select_like(self, title: str | None):
        with sqlite3.connect(DB_PATH) as conn:
            t_string = datetime.now().strftime("%Y-%m-%d")
            query = 'SELECT * FROM T_News WHERE RegDT >= "{}"'.format(t_string)

            if title is not None:
                title = title.replace("'", "''").replace('"', '""')
                query = "SELECT * FROM T_News WHERE RegDT >= '{0}' AND Title LIKE \'%{1}%\'".format(t_string, title)

            return conn.execute(query).fetchall()

    def select_grouped_recent(self):
        with sqlite3.connect(DB_PATH) as conn:
            t_string = datetime.now().strftime("%Y-%m-%d")
            query = 'SELECT * FROM T_News WHERE RegDT >= "{}" GROUP BY Title ORDER BY RegDT DESC'.format(t_string)
            return conn.execute(query).fetchall()
