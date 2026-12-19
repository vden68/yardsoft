# nginx

Шаблон — `infra/nginx/templates/portal.conf.template` (подставляется в конфигурацию nginx при
запуске контейнера; переменные `${BASE_DOMAIN}`, `${PUBLIC_SCHEME}`).

## Виртуальный сервер portal

```nginx
server {
    listen 80;
    server_name portal.${BASE_DOMAIN};

    location / {
        proxy_pass http://portal:8000;
        include /etc/nginx/snippets/proxy.conf;
    }
}
```

`portal.<домен>` проксируется в контейнер `portal:8000`; заголовки `X-Forwarded-*` задаёт общий
сниппет `proxy.conf`, uvicorn запущен с `--proxy-headers`.

## Редирект с голого домена и www

```nginx
server {
    listen 80;
    server_name ${BASE_DOMAIN} www.${BASE_DOMAIN};
    return 301 $public_scheme://portal.${BASE_DOMAIN}$request_uri;
}
```

Один канонический адрес сайта для поисковиков: голый домен и `www.` отдают 301 на
`portal.<домен>` с сохранением пути и query. Поэтому `PUBLIC_URL` и `<link rel="canonical">`
указывают именно на `portal.<домен>`.

TLS терминируется перед nginx (или сертификаты добавляются в `infra/nginx`). На проде
`PUBLIC_SCHEME=https`.

## Доступ

Сервис публичный, ограничений по IP или авторизации в nginx нет (в отличие от `admin`).
