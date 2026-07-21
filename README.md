# naver_news_crawler

네이버 뉴스 검색 결과를 수집하고, 중복을 확인한 뒤, 텔레그램으로 알림을 보내는 프로젝트입니다.

> 해당 레포지토리는 2024년 기준으로 작성된 코드입니다.
> 실제 사용을 원하시는 경우 일부 Xpath 수정이 필요할 수 있습니다.

## 구성

- `crawler.py`
  - 네이버 뉴스 크롤링을 실행하는 진입점입니다.
- `telegram_send.py`
  - 뉴스 알림 발송을 실행하는 진입점입니다.
- `app.py`
  - 크롤러 스케줄 실행 진입점입니다.
- `config.py`
  - DB 경로, 검색 키워드, 텔레그램 설정을 관리합니다.
- `repositories/`
  - SQLite 접근 계층입니다.
  - `news_repository.py`가 포함됩니다.
- `services/`
  - 뉴스 수집, 중복 판별, 텔레그램 발송 로직을 담고 있습니다.
  - `news_crawler_service.py`, `news_notifier_service.py`가 포함됩니다.
- `init_db.py`
  - SQLite 스키마 생성 스크립트입니다.
- `schema.sql`
  - SQLite 테이블 정의입니다.
- `requirements.txt`
  - 이 프로젝트의 설치 의존성 목록입니다.
- `run.bat`
  - DB 초기화 후 크롤러와 텔레그램 발송기를 각각 별도 창에서 실행합니다.
- `news.db`
  - 이 프로젝트 전용 SQLite 데이터베이스입니다.

## 실행 전제

- Python 3.x
- `selenium`
- `schedule`
- `telegram`
- `sqlite3`는 표준 라이브러리
- 텔레그램 알림을 쓰려면 `python-telegram-bot` 또는 호환되는 `telegram` 패키지가 필요할 수 있습니다.

## 실행 방법

프로젝트 폴더로 이동한 뒤 실행합니다.

```bash
cd .\naver_news_crawler
python init_db.py
python crawler.py
python telegram_send.py
```

Windows에서는 `run.bat`로 한 번에 실행할 수 있습니다.

## 동작 방식

- `app.py`는 일정 주기로 네이버 뉴스 수집을 실행합니다.
- `services/news_crawler_service.py`가 검색 결과를 가져오고 중복을 판별합니다.
- `repositories/news_repository.py`가 `news.db`에 저장합니다.
- `services/news_notifier_service.py`가 저장된 항목을 텔레그램으로 전달합니다.

## 주의사항

- `repositories/news_repository.py`는 같은 폴더의 `news.db`를 직접 참조합니다.
- 따라서 `crawler.py`, `telegram_send.py`, `repositories/`, `services/`, `news.db`는 같은 폴더에 함께 있어야 합니다.
- 검색 키워드와 텔레그램 토큰, chat id는 코드에 하드코딩되어 있으므로 실제 사용 전 수정이 필요합니다.
- `news.db`는 Git에 올리지 않는 산출물로 취급하는 편이 좋습니다.

## 독립성 기준

이 폴더는 네이버 뉴스 크롤링과 알림 전송만 담당합니다.
다른 프로젝트의 모듈을 참조하지 않도록, `repositories/`와 `services/`를 분리한 자립형 구조로 구성했습니다.

## 흐름

`config.py` -> `services/` -> `repositories/` -> `news.db`
