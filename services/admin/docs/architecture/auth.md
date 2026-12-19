# Аутентификация и авторизация

Отвечают `src/admin/auth.py` (OIDC-клиент, проверка доступа) и `src/admin/main.py`
(`SessionMiddleware`, обработчик `LoginRequired`). HTTP-поведение маршрутов — в [api/auth.md](../api/auth.md).

## Клиент Keycloak

| Параметр | Значение | Откуда |
|---|---|---|
| Issuer | `<scheme>://auth.<домен>/realms/yardsoft` (dev: `http://auth.localhost/realms/yardsoft`) | `OIDC_ISSUER`; метаданные — `/.well-known/openid-configuration` |
| Client ID | `admin` | `OIDC_CLIENT_ID` |
| Client secret | секрет конфиденциального клиента | `OIDC_CLIENT_SECRET` |
| Scope | `openid profile email` | `auth.py` |
| PKCE | S256, обязателен для клиента в realm (`pkce.code.challenge.method`) | `auth.py`, realm |
| Redirect URIs в realm | `/auth/callback`, `/` — относительно `rootUrl` = `<scheme>://admin.<домен>` | realm |

Адрес обратного вызова строится из запроса (`request.url_for("auth_callback")`), поэтому вход
работает только через поддомен сервиса `admin.<домен>`: при обращении по другому адресу Keycloak
отклонит `redirect_uri`.

## Схема входа (Authorization Code + PKCE)

1. Аноним запрашивает защищённую страницу — `current_user` бросает `LoginRequired`, приложение
   отвечает редиректом 307 на `/login`.
2. `GET /login`: Authlib генерирует `state`, `nonce` и `code_verifier`, сохраняет их в сессии
   под ключом `_state_keycloak_<state>` и отвечает 302 на authorization endpoint Keycloak.
3. Пользователь входит в Keycloak, тот возвращает браузер на `GET /auth/callback?code=…&state=…`.
4. `authorize_access_token` сверяет `state`, обменивает код на токены (запрос сервиса к Keycloak
   по issuer) и проверяет `id_token` (подпись, `nonce`, issuer, audience, время с запасом 120 с);
   claims из `id_token` попадают в `token["userinfo"]`.
5. В сессию записываются `user` и `id_token`, ответ — 307 на `/`.

Сервис обращается к Keycloak по тому же адресу, что и браузер: в compose у nginx есть сетевой
алиас `auth.${BASE_DOMAIN}`, иначе не совпадёт issuer токена.

## Схема выхода

`GET /logout`: сессия очищается, затем редирект 302 на `end_session_endpoint` Keycloak
с параметрами `id_token_hint` (если в сессии был `id_token`) и `post_logout_redirect_uri` — адрес
главной страницы. После выхода Keycloak возвращает на `/`, где аноним снова попадает на `/login`.

## Сессия

- Cookie `session`: JSON, подписанный `SECRET_KEY` (`itsdangerous.TimestampSigner`); флаги
  `httponly; samesite=lax`, при `SESSION_HTTPS_ONLY=true` добавляется `secure`. Срок жизни —
  14 дней (значение `SessionMiddleware` по умолчанию, в сервисе не меняется).
- Содержимое:
  - `user` — `sub`, `name` (claim `name` или `preferred_username`), `email`, `roles`;
  - `id_token` — для выхода.
- `roles` — realm-роли пользователя из claim `roles`, который добавляет маппер «realm roles»
  клиента `admin`. Роли читаются из сессии при каждом запросе: изменение ролей в Keycloak
  действует после повторного входа.

## Проверка доступа: `CurrentUser`

Защищённый роутер принимает аргумент `user: CurrentUser` (`Annotated[dict, Depends(current_user)]`).

| Ситуация | Результат |
|---|---|
| В сессии нет `user` | `LoginRequired` → обработчик в `main.py` → 307 на `/login` |
| `roles` не пересекается с `allowed_roles` (`["platform-admin"]`) | 403, JSON `{"detail": "Недостаточно прав"}` |
| Роль есть | словарь `user` передаётся в роутер |

403 — JSON-ответ FastAPI по умолчанию, отдельной HTML-страницы для отказа в доступе нет.

## Второй рубеж: allowlist IP

На проде nginx включает `/etc/nginx/admin-access.conf` (путь задаёт `ADMIN_ACCESS_FILE`) с директивами
`allow` / `deny`. В dev доступ открыт всем. Подробности — в [deployment/nginx.md](../deployment/nginx.md).

## Проверка входа вручную (dev)

Тестовые пользователи загружаются только в dev и только при первом запуске Keycloak; пароль у всех `dev`.

| Пользователь | Роли | Ожидаемый результат на `/` |
|---|---|---|
| `dev-admin` | `platform-admin` | 200, «Здравствуйте, Разработчик Платформы!» |
| `resident` | `resident` | 403 «Недостаточно прав» — так и должно быть |
| `chairman` | `board`, `resident` | 403 — так и должно быть |

Эти же проверки можно использовать как чек-лист после изменений в авторизации (`README.md` корня).
