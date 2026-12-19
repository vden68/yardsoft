# Yardsoft

Платформа для коттеджных посёлков и СНТ. Монорепозиторий из независимых сервисов
(FastAPI + Jinja2 + Bootstrap), у каждого свои зависимости, `uv.lock`, БД, миграции и Docker-образ.

| Сервис | Назначение | Роль Keycloak | Dev-адрес |
|---|---|---|---|
| `services/admin` | супер-админка платформы | `platform-admin` | http://admin.localhost |
| `services/home` | кабинет жителя / садовода | `resident` | http://home.localhost |
| `services/office` | кабинет правления КП/СНТ | `board` | http://office.localhost |
| `services/chat` | чат посёлка (WebSocket) | `resident`, `board` | http://chat.localhost |
| `services/portal` | публичный сайт-витрина (SEO) | без входа | http://portal.localhost |
| Keycloak | вход (SSO) | — | http://auth.localhost |

## Документация

Оглавление платформы — [docs/index.md](docs/index.md): архитектура, ссылки на документацию сервисов,
развёртывание, разработка и эксплуатация. Журнал изменений документации — [docs/log.md](docs/log.md).

## Быстрый старт (dev)

```bash
make dev           # создаст .env, соберёт и поднимет postgres, keycloak, nginx и сервисы
make migrate-all   # миграции всех сервисов
```

`*.localhost` браузеры сами направляют на 127.0.0.1 — правка `/etc/hosts` не нужна.
Консоль Keycloak: http://auth.localhost/admin (admin / admin).

### Тестовые пользователи

Пароль у всех `dev`. Загружаются только в dev (`infra/keycloak/dev/`).
Ожидаемый доступ — можно использовать как чек-лист после изменений в авторизации:

| Сервис | Пользователь | Результат |
|---|---|---|
| admin | `dev-admin` | 200, «Здравствуйте, Разработчик Платформы!» |
| admin | `resident` | 403 «Недостаточно прав» — так и должно быть |
| home | `resident` | 200 |
| office | `chairman` | 200 |
| office | `resident` | 403 — так и должно быть |
| chat | `chairman` | 200, сообщение по WebSocket доходит |
| chat | `dev-admin` | 403 — так и должно быть |
| portal | — | 200; `localhost` перенаправляет на `portal.localhost` |

Код сервисов смонтирован в контейнеры, uvicorn перезапускается при изменениях.
`make help` — остальные команды.

## Структура

```
compose.yaml         базовая конфигурация (прод): сервисы, keycloak, nginx; Postgres внешний
compose.dev.yaml     dev-надстройка: postgres, bind mount, --reload, тестовые пользователи
services/<name>/     независимый сервис: Dockerfile, pyproject.toml, uv.lock, migrations/, src/, tests/
infra/nginx/         поддомены <service>.${BASE_DOMAIN} → контейнеры; голый домен и www → 301 на portal
infra/keycloak/      realm yardsoft (клиенты, роли); dev/ — тестовые пользователи
infra/postgres/init/ создание БД для dev
.github/workflows/   CI на сервис (lint, test, образ в GHCR) + проверка compose/nginx
.veai/skills/        навыки агента: по папке на навык с файлом SKILL.md
```

## Навыки

Лежат в `.veai/skills/<имя>/SKILL.md`, запускаются по имени или по триггерной фразе.

| Навык | Что делает | Триггерные фразы |
|---|---|---|
| `create-task` | Превращает запрос в подробную задачу: сверяется с `docs/` и кодом сервисов, задаёт вопросы, согласует черновик, пишет файл в `tasks/files/`, строку в `tasks/index.md` и запись в `tasks/log.md` | «составь задачу», «опиши задачу для разработки», «подготовь задачу на разработку», «оформи требование в задачу», «задокументируй задачу», «разбери запрос и запиши в tasks» |
| `send-task-to-service` | Берёт задачу в состоянии «новая» из `tasks/index.md`, определяет сервисы, при необходимости дробит на задачи по сервисам, заводит их в `services/<сервис>/tasks/` с обратной ссылкой и записями в журналах, переводит исходную задачу в состояние «передана в сервис» | «передай задачу 001 в сервис», «отправь задачу в сервис», «разнеси задачу по сервисам», «передай задачу на разработку в сервис», «раскидай задачи по сервисам» |
| `yardsoft-init` | Создаёт или дополняет `AGENTS.md` — руководство для контрибьюторов и агентов проекта | «создай AGENTS.md», «обнови AGENTS.md», «настрой агента для проекта» |
| `create-or-update-skill` | Создаёт или дорабатывает навык: собирает требования, пишет `SKILL.md` по правилам оформления и проверяет его ревьюером | «создай навык», «обнови навык», «проверь навык» |

## Прод

1. На внешнем Postgres создать БД и пользователей `admin`, `home`, `office`, `chat`, `portal`, `keycloak`.
2. В `.env`: `BASE_DOMAIN`, `PUBLIC_SCHEME=https`, `SESSION_HTTPS_ONLY=true`, `DB_HOST`,
   все пароли и секреты, `ADMIN_ACCESS_FILE` с allowlist для админки, `PORTAL_ALLOW_INDEXING=true`.
   DNS: поддомены `portal admin home office chat auth`, а также голый домен и `www`
   (редирект на `portal`).
3. TLS терминируется перед nginx (или добавьте сертификаты в `infra/nginx`).
4. `docker compose pull && docker compose up -d`, затем
   `docker compose exec <service> alembic upgrade head` для каждого сервиса.

Realm импортируется только при первом запуске Keycloak; дальнейшие изменения realm
вносятся в консоли и экспортируются обратно в `infra/keycloak/realm/`.

## Новый сервис

Скопировать `services/home` (без `.venv`), переименовать пакет в `src/`, поправить `pyproject.toml`,
`Dockerfile`, `config.py`, `migrations/env.py`; добавить сервис в `compose*.yaml`,
`infra/nginx/templates`, клиент в realm, БД в `infra/postgres/init`, workflow в `.github/workflows`
и имя в `SERVICES` в `Makefile`.
