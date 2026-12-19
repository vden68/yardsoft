# Аутентификация и доступ

Реализовано в `src/home/auth.py` на Authlib (`authlib.integrations.starlette_client.OAuth`).

## OIDC-клиент

- Провайдер: Keycloak, метаданные берутся с
  `{OIDC_ISSUER}/.well-known/openid-configuration`.
- `client_id` / `client_secret` — из настроек (`OIDC_CLIENT_ID`,
  `OIDC_CLIENT_SECRET`, по умолчанию `home`).
- Scope: `openid profile email`.
- PKCE обязателен: `code_challenge_method: S256` (требование клиента в realm).

## Сессия

- Cookie-сессия через Starlette `SessionMiddleware` с ключом `SECRET_KEY`,
  `same_site="lax"`, флаг `https_only` управляется `SESSION_HTTPS_ONLY`.
- В сессии хранятся `user` (`sub`, `name`, `email`, `roles`) и `id_token`.
- Роли берутся из claims `roles` ID-токена (маппер realm roles в Keycloak).

## Проверка доступа

- `current_user(request)` возвращает пользователя из сессии или бросает
  `LoginRequired`, если пользователя нет.
- Если роли пользователя не пересекаются с `ALLOWED_ROLES` (по умолчанию
  `["resident"]`), возвращается 403 «Недостаточно прав».
- `CurrentUser = Annotated[dict, Depends(current_user)]` — зависимость FastAPI
  для защищённых маршрутов.
- В `main.py` зарегистрирован обработчик `LoginRequired`, который делает редирект
  на `/login`.

## Выход

`/logout` сохраняет `id_token`, очищает сессию и редиректит на
`end_session_endpoint` Keycloak с `post_logout_redirect_uri` на главную и
`id_token_hint`.

## Журнал изменений

[log.md](log.md)
