# Сервис portal

Публичный сайт-витрина посёлка для гостей и поисковиков. Работает без входа,
Keycloak не использует; кнопка «Войти» ведёт в кабинет жителя (`HOME_URL`).

- Dev-адрес: http://portal.localhost; голый домен и `www` перенаправляются сюда (301).
- Код: `services/portal/`, точка входа — `portal.main:app`.
- SEO: meta description, canonical, Open Graph, `robots.txt`, `sitemap.xml`;
  индексация открывается только на проде (`ALLOW_INDEXING=true`).
- Документация: [services/portal/docs/index.md](../../services/portal/docs/index.md).
- Журнал документации: [services/portal/docs/log.md](../../services/portal/docs/log.md).
- Краткое описание: [services/portal/README.md](../../services/portal/README.md).
