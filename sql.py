import sqlite3
from datetime import datetime

from config import DB_PATH


def news_insert(title, url):
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()

        cur.execute('INSERT INTO T_News VALUES(NULL, datetime("now"), ?, ?);', (title, url))
        conn.commit()

    finally:
        conn.close()


def news_select(title):
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        t = datetime.now()
        t_string = t.strftime("%Y-%m-%d")
        query = 'SELECT * FROM T_News WHERE RegDT >= "{}"'.format(t_string)

        if title is not None:
            title = title.replace("'", "''").replace('"', '""')
            query = "SELECT * FROM T_News WHERE RegDT >= '{0}' AND Title = \'{1}\'".format(t_string, title)

        cur.execute(query)
        rows = cur.fetchall()
        return rows

    finally:
        conn.close()


def news_select_like(title):
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        t = datetime.now()
        t_string = t.strftime("%Y-%m-%d")
        query = 'SELECT * FROM T_News WHERE RegDT >= "{}"'.format(t_string)

        if title is not None:
            title = title.replace("'", "''").replace('"', '""')
            query = "SELECT * FROM T_News WHERE RegDT >= '{0}' AND Title LIKE \'%{1}%\'".format(t_string, title)

        cur.execute(query)
        rows = cur.fetchall()
        return rows

    finally:
        conn.close()


def news_select_group_by():
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        t = datetime.now()
        t_string = t.strftime("%Y-%m-%d")
        query = 'SELECT * FROM T_News WHERE RegDT >= "{}" GROUP BY Title ORDER BY RegDT DESC'.format(t_string)

        cur.execute(query)
        rows = cur.fetchall()
        return rows

    finally:
        conn.close()
