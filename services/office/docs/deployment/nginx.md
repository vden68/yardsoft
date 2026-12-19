# nginx

## Виртуальный сервер

`infra/nginx/templates/office.conf.template` (шаблон nginx, переменная `BASE_DOMAIN`):

- `listen 80`, `server_name office.${BASE_DOMAIN}`;
- `location /` → `proxy_pass http://office:8000` с общим `infra/nginx/snippets/proxy.conf`
  (HTTP/1.1, `Host`, `X-Real-IP`, `X-Forwarded-For`, `X-Forwarded-Host`, `X-Forwarded-Port`, буферы 16k;
  `X-Forwarded-Proto` — схема от TLS-терминатора, а без него — собственная `$scheme`, см. `map` в
  `infra/nginx/templates/default.conf.template`).

TLS терминируется перед nginx (на проде), к контейнерам трафик идёт по HTTP. В отличие от админки,
allowlist'а IP у `office` нет: доступ ограничен только ролью `board` в Keycloak
([architecture/auth.md](../architecture/auth.md)).

## Доступ только через поддомен

Сервис доступен только как `office.<домен>`: голый домен и `www` отданы сайту (`portal.conf.template`
перенаправляет их на портал), запросы на неизвестные хосты отбрасываются (`default.conf.template`,
код 444). Для входа это обязательное условие: redirect URI в realm относительные, а сервис строит
их из адреса запроса ([architecture/auth.md](../architecture/auth.md)).

## Проверка конфигурации

`.github/workflows/compose-check.yml` запускается при изменении `compose*.yaml`, `.env.example`,
`infra/**`: выполняет `docker compose config -q` для обеих конфигураций и `nginx -t`
для шаблонов с `BASE_DOMAIN=localhost`.
