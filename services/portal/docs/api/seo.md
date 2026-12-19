# SEO-маршруты

Роутер `src/portal/routers/seo.py`. Доступ публичный, без входа.
Поведение зависит от `Settings.allow_indexing` ([development/configuration.md](../development/configuration.md)).

## GET /robots.txt

`text/plain`.

| `ALLOW_INDEXING` | Ответ |
|---|---|
| `false` (по умолчанию) | `User-agent: *\nDisallow: /\n` — стенд закрыт от поисковиков |
| `true` (прод) | `User-agent: *\nAllow: /\nSitemap: <PUBLIC_URL>/sitemap.xml\n` |

## GET /sitemap.xml

`application/xml`. Строит `<urlset>` по списку `SITEMAP_PATHS` — сейчас там только `"/"`.
Адрес каждой страницы — `Settings.public_url` (без завершающего `/`) + путь.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>http://portal.localhost/</loc></url>
</urlset>
```

Новую публичную страницу нужно добавить в `SITEMAP_PATHS`, иначе её не будет в карте сайта.
От `ALLOW_INDEXING` содержимое `/sitemap.xml` не зависит.
