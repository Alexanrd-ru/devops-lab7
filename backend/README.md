# user_backend

Backend-приложение для управления пользователями.

## Стек

- Python 3.12
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic

## Установка зависимостей

Через pdm (как в `Dockerfile`):

    pdm install --prod

Или через pip (для локального запуска и CI):

    pip install -r requirements.txt

## Конфигурация

Скопируйте `.env.example` в `.env` и заполните параметры подключения к БД:

    cp .env.example .env

Параметры:

- `SERVER_ADDR`, `SERVER_PORT` — адрес и порт приложения;
- `DB_ADDR`, `DB_USER`, `DB_PASSWORD`, `DB_PORT`, `DB_NAME` — параметры PostgreSQL.

## Запуск

    python -m user_backend

## Тесты

    pytest tests/