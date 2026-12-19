# Проверки здоровья

Роутер `src/office/routers/health.py`. Маршруты публичные, без авторизации, отвечают JSON.

## GET /health

Liveness: приложение отвечает. К базе не обращается.

```http
GET /health

200 OK
{"status": "ok"}
```

Используется в `HEALTHCHECK` образа — запрос каждые 30 с, таймаут 3 с, `start-period` 10 с
([deployment/docker.md](../deployment/docker.md)).

## GET /ready

Readiness: проверяет подключение к базе запросом `SELECT 1` через `engine`.

| Условие | Ответ |
|---|---|
| База доступна | 200 `{"status": "ok"}` |
| `SQLAlchemyError` или `OSError` (база недоступна) | 503 `{"status": "db unavailable"}` |

Ошибка соединения не бросается наружу: `/ready` всегда отвечает либо 200, либо 503.
