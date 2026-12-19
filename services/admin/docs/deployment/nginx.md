# nginx и ограничение доступа

## Виртуальный сервер

`infra/nginx/templates/admin.conf.template` (шаблон nginx, переменная `BASE_DOMAIN`):

- `listen 80`, `server_name admin.${BASE_DOMAIN}`;
- `include /etc/nginx/admin-access.conf` — allowlist IP;
- `location /` → `proxy_pass http://admin:8000` с общим `infra/nginx/snippets/proxy.conf`
  (HTTP/1.1, `Host`, `X-Real-IP`, `X-Forwarded-For`, `X-Forwarded-Host`, `X-Forwarded-Port`, буферы 16k;
  `X-Forwarded-Proto` — схема от TLS-терминатора, а без него — собственная `$scheme`, см. `map` в
  `infra/nginx/templates/default.conf.template`).

TLS терминируется перед nginx (на проде), к контейнерам трафик идёт по HTTP.

## Allowlist IP

Второй рубеж поверх роли `platform-admin`: страницу увидит только тот, кто прошёл и проверку адреса,
и вход с нужной ролью.

| Среда | Файл | Содержимое |
|---|---|---|
| dev | `infra/nginx/admin-access.dev.conf` (по умолчанию) | `allow all;` |
| прод | свой файл, путь задаётся в `ADMIN_ACCESS_FILE` | `allow <адрес>; … deny all;` |

Файл монтируется в контейнер nginx только для чтения как `/etc/nginx/admin-access.conf`.
Если на проде оставить dev-файл, админка будет открыта всем, у кого есть аккаунт в realm.

## Доступ только через поддомен

Админка доступна только как `admin.<домен>`: голый домен и `www` отданы сайту (`portal.conf.template`
перенаправляет их на портал), запросы на неизвестные хосты отбрасываются (`default.conf.template`,
код 444). Для входа это обязательное условие: redirect URI в realm относительные, а сервис строит
их из адреса запроса ([architecture/auth.md](../architecture/auth.md)).

## Проверка конфигурации

`.github/workflows/compose-check.yml` запускается при изменении `compose*.yaml`, `.env.example`,
`infra/**`: выполняет `docker compose config -q` для обеих конфигураций и `nginx -t`
для шаблонов с `BASE_DOMAIN=localhost` и dev-файлом allowlist.
