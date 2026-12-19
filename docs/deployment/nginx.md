# nginx

## Шаблоны

`infra/nginx/templates/` монтируется в контейнер nginx как `/etc/nginx/templates`;
при старте подставляется переменная `BASE_DOMAIN`:

| Шаблон | `server_name` | Назначение |
|---|---|---|
| `portal.conf.template` | `portal.${BASE_DOMAIN}` | сервис `portal` |
| `portal.conf.template` | `${BASE_DOMAIN}`, `www.${BASE_DOMAIN}` | 301 на `portal.${BASE_DOMAIN}` |
| `admin.conf.template` | `admin.${BASE_DOMAIN}` | сервис `admin`, include `/etc/nginx/admin-access.conf` |
| `home.conf.template` | `home.${BASE_DOMAIN}` | сервис `home` |
| `office.conf.template` | `office.${BASE_DOMAIN}` | сервис `office` |
| `chat.conf.template` | `chat.${BASE_DOMAIN}` | сервис `chat`; `location /ws` с `Upgrade` и таймаутом 1 час |
| `auth.conf.template` | `auth.${BASE_DOMAIN}` | Keycloak (порт 8080) |
| `default.conf.template` | `_` (default_server) | закрывает соединение для неизвестных хостов (444); задаёт `$public_scheme` |

## Проксирование

Все location используют `infra/nginx/snippets/proxy.conf`:

- `proxy_http_version 1.1`;
- заголовки `Host`, `X-Real-IP`, `X-Forwarded-For`, `X-Forwarded-Proto`,
  `X-Forwarded-Host`, `X-Forwarded-Port`;
- увеличенные буферы (`proxy_buffer_size 16k`, `proxy_buffers 8 16k`).

`$public_scheme` берётся из `X-Forwarded-Proto` (если перед nginx стоит TLS-терминатор),
иначе — схема самого nginx. Он подставляется в `X-Forwarded-Proto` и в 301-редирект
голого домена на `portal`.

## Allowlist admin

`admin.conf.template` подключает `/etc/nginx/admin-access.conf`. В compose этот файл
монтируется из `${ADMIN_ACCESS_FILE:-./infra/nginx/admin-access.dev.conf}`.
Dev-файл разрешает всех (`allow all`); на проде нужно скопировать его в
`admin-access.prod.conf`, прописать `allow <ip>; deny all;` и указать путь в
`ADMIN_ACCESS_FILE`. Это второй рубеж поверх роли `platform-admin`.

## Проверка конфигурации

`make dev` поднимает nginx с шаблонами; CI-workflow `compose-check.yml` проверяет
комбинации `docker compose config -q` и выполняет `nginx -t` с подстановкой
`BASE_DOMAIN=localhost` и dev-allowlist.
