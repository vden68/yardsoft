# Документация Yardsoft

Yardsoft — платформа для коттеджных посёлков и СНТ. Монорепозиторий из пяти независимых
сервисов на FastAPI (Jinja2 + Bootstrap), каждый со своей БД, зависимостями, миграциями
и Docker-образом. Общий вход — Keycloak (OIDC), внешний трафик распределяет nginx по
поддоменам `<service>.<домен>`.

- Быстрый старт и чек-лист «Новый сервис» — в [README.md](../README.md) корня.
- Соглашения монорепозитория — в [AGENTS.md](../AGENTS.md).
- Документация отдельных сервисов — в `services/<name>/docs/`, сводка ссылок ниже
  в разделе [Сервисы](#сервисы).

## Разделы

| Раздел | Описание | Документация |
|---|---|---|
| Архитектура | Устройство платформы, состав сервисов, путь запроса | [architecture/index.md](architecture/index.md) |
| Сервисы | Назначение и ссылки на документацию каждого сервиса | [services/index.md](services/index.md) |
| Развёртывание | Compose, nginx, Keycloak, Postgres, CI | [deployment/index.md](deployment/index.md) |
| Разработка | Локальный запуск, соглашения кода, новый сервис | [development/index.md](development/index.md) |
| Эксплуатация | Конфигурация, миграции, подводные камни | [operations/index.md](operations/index.md) |

## Сервисы

| Сервис | Назначение | Роль Keycloak | Документация |
|---|---|---|---|
| `admin` | супер-админка платформы | `platform-admin` | [services/admin/docs/index.md](../services/admin/docs/index.md) |
| `home` | кабинет жителя / садовода | `resident` | [services/home/docs/index.md](../services/home/docs/index.md) |
| `office` | кабинет правления КП/СНТ | `board` | [services/office/docs/index.md](../services/office/docs/index.md) |
| `chat` | чат посёлка (WebSocket) | `resident`, `board` | [services/chat/docs/index.md](../services/chat/docs/index.md) |
| `portal` | публичный сайт-витрина (SEO) | без входа | [services/portal/docs/index.md](../services/portal/docs/index.md) |

Подробнее о каждом сервисе и его документации — [services/index.md](services/index.md).

## Файлы документации

| Раздел | Индекс | Журнал изменений | Документы |
|---|---|---|---|
| architecture | [index.md](architecture/index.md) | [log.md](architecture/log.md) | [overview.md](architecture/overview.md), [request-flow.md](architecture/request-flow.md) |
| services | [index.md](services/index.md) | [log.md](services/log.md) | [admin.md](services/admin.md), [home.md](services/home.md), [office.md](services/office.md), [chat.md](services/chat.md), [portal.md](services/portal.md) |
| deployment | [index.md](deployment/index.md) | [log.md](deployment/log.md) | [compose.md](deployment/compose.md), [nginx.md](deployment/nginx.md), [keycloak.md](deployment/keycloak.md), [postgres.md](deployment/postgres.md), [ci.md](deployment/ci.md) |
| development | [index.md](development/index.md) | [log.md](development/log.md) | [setup.md](development/setup.md), [conventions.md](development/conventions.md), [new-service.md](development/new-service.md) |
| operations | [index.md](operations/index.md) | [log.md](operations/log.md) | [configuration.md](operations/configuration.md), [migrations.md](operations/migrations.md), [pitfalls.md](operations/pitfalls.md) |

Общий журнал изменений документации платформы — [log.md](log.md). В каждой поддиректории
есть собственный `index.md` и `log.md` с локальной историей изменений.

## Правила ведения

- Документация описывает текущее состояние кода и инфраструктуры и обновляется вместе
  с ними: изменилось поведение — обновить нужный файл и добавить строку в `log.md`
  в том же коммите.
- Текст — по-русски; маршруты, имена файлов, переменные и пути — как в коде.
- Ссылки между файлами относительные; пути к коду указываются от корня репозитория.
- Документация сервиса живёт в `services/<name>/docs/`; корневой `docs/` описывает
  платформу в целом и ссылается на сервисные разделы, не дублируя их.
