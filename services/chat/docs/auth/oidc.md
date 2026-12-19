# Вход через Keycloak (OIDC)

Реализация: `src/chat/auth.py` (Authlib + `starlette.middleware.sessions`).

## Настройки

Клиент `keycloak` регистрируется при импорте модуля:

- `client_id` = `OIDC_CLIENT_ID` (по умолчанию `chat`);
- `client_secret` = `OIDC_CLIENT_SECRET`;
- метаданные сервера — `{OIDC_ISSUER}/.well-known/openid-configuration`;
- scope: `openid profile email`;
- PKCE обязателен: `code_challenge_method=S256` (клиент в Keycloak настроен на S256).

## Последовательность входа

1. `GET /login` → `authorize_redirect` на Keycloak с callback `/auth/callback`.
2. `GET /auth/callback` → обмен кода на токен.
3. В сессию записываются:
   - `user`: `sub`, `name` (или `preferred_username`), `email`, `roles`;
   - `id_token`.
4. Редирект на `/`.

Роли берутся из claim `roles` ID-токена (realm roles mapper клиента).

## Проверка доступа

- `current_user(request)`:
  - нет `user` в сессии → исключение `LoginRequired`, обработчик в `main.py`
    перенаправляет на `/login`;
  - нет пересечения `user["roles"]` с `settings.allowed_roles`
    (`resident`, `board`) → `HTTPException(403, "Недостаточно прав")`.
- `CurrentUser = Annotated[dict, Depends(current_user)]` используется в
  `routers/pages.py`.
- WebSocket `/ws` проверяет те же условия вручную по `websocket.session` и
  закрывает соединение кодом `1008`.

## Сессия

- `SessionMiddleware`: `secret_key` = `SECRET_KEY`,
  `https_only` = `SESSION_HTTPS_ONLY` (по умолчанию `false`), `same_site="lax"`.
- Cookie-сессия отправляется и при WebSocket-рукопожатии, поэтому вход общий для
  HTTP и WS.

## Выход

`GET /logout` очищает сессию и перенаправляет на `end_session_endpoint` Keycloak
с `post_logout_redirect_uri=/` и `id_token_hint`, если `id_token` был сохранён.

## Документация

- [index.md](index.md) — индекс раздела.
- [log.md](log.md) — журнал изменений.
- [api/rest.md](../api/rest.md) — HTTP-эндпоинты входа/выхода.
