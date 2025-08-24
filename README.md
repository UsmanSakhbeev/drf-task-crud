# Task Manager (тестовое)

Небольшой сервис на **Django + DRF** с CRUD по задачам.
Идентификатор задачи — **UUID**. Статусы фиксированные: **«Создано»**, **«В работе»**, **«Завершено»**. Есть Swagger.

---

## Быстрый старт (локально)

```bash
python -m venv .venv
source .venv/bin/activate 
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

* Swagger UI: [http://127.0.0.1:8000/api/docs/](http://127.0.0.1:8000/api/docs/)
* OpenAPI схема: [http://127.0.0.1:8000/api/schema/](http://127.0.0.1:8000/api/schema/)

---

## Запуск через Docker

1. Собрать и запустить:

```bash
docker compose up --build
```

2. Приложение будет доступно на: [http://localhost:8000/](http://localhost:8000/)

Полезные ссылки в контейнере:

* Swagger UI: [http://localhost:8000/api/docs/](http://localhost:8000/api/docs/)
* OpenAPI: [http://localhost:8000/api/schema/](http://localhost:8000/api/schema/)

> Образ собирается из `Dockerfile`, настройки — в `docker-compose.yml`. При старте автоматически выполняются миграции.

---

## Модель задачи

```
id          — UUID (primary key)
title       — строка, обязательно
description — текст, обязательно
status      — "Создано" | "В работе" | "Завершено"
created_at  — дата создания (read-only)
```

---

## Эндпоинты

База: `/api`

* `GET  /api/tasks/` — список задач
* `POST /api/tasks/` — создать задачу
* `GET  /api/tasks/{id}/` — получить по UUID
* `PUT  /api/tasks/{id}/` — полное обновление
* `PATCH /api/tasks/{id}/` — частичное обновление
* `DELETE /api/tasks/{id}/` — удалить

### Пример тела запроса (POST)

```json
{
  "title": "Fix bug",
  "description": "Найти и исправить",
  "status": "Создано"
}
```

### Пример ответа (201)

```json
{
  "id": "a3b0f1d0-1b2c-4d5e-9f00-123456789abc",
  "title": "Fix bug",
  "description": "Найти и исправить",
  "status": "Создано",
  "created_at": "2025-08-24T10:11:12Z"
}
```

---

## Тесты

```bash
pytest -q
```

---

## Примечания

* Аутентификация/авторизация отключены (AllowAny), чтобы проще проверять CRUD.
* Ручные `APIView` + `Serializer` для наглядности. Можно заменить на `ModelViewSet + Router`.
