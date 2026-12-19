# Страницы

## Главная — `templates/pages/index.html`

Наследует `base.html`. Содержимое:

- шапка-блок `py-5 bg-body-tertiary`: `h1.display-5` с `{{ title }}` и `p.lead` с `{{ description }}`;
- блок из трёх колонок (`col-md-4`): «О посёлке», «Участки в продаже», «Новости» — пока
  текст-заглушка без ссылок и данных из базы.

Отдельные `<title>`, `description` и `scripts` страница не переопределяет — используются значения
по умолчанию из `Settings`.

## Соглашения для новых страниц

- Шаблон — `templates/pages/<страница>.html`, наследует `base.html`, содержимое в блоке `content`.
- При необходимости переопределить `title`, `description` (пойдёт в `<meta name="description">`
  и `og:description`) и `scripts`.
- Маршрут — в `src/portal/routers/pages.py`, имя функции задаёт endpoint для `url_for`.
- Публичную страницу добавить в `SITEMAP_PATHS` (`src/portal/routers/seo.py`)
  ([api/seo.md](../api/seo.md)).
- Тексты — по-русски.
