# Сервис admin

Супер-админка платформы: централизованные настройки всей системы. Доступ — роль
`platform-admin`; на проде дополнительно закрыт allowlist'ом IP в nginx.

- Dev-адрес: http://admin.localhost, тестовый вход `dev-admin` / `dev`.
- Код: `services/admin/`, точка входа — `admin.main:app`.
- Документация: [services/admin/docs/index.md](../../services/admin/docs/index.md).
- Журнал документации: [services/admin/docs/log.md](../../services/admin/docs/log.md).
- Краткое описание: [services/admin/README.md](../../services/admin/README.md).
