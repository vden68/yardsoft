# Страницы и клиентская часть

Шаблоны рендерятся Jinja2 (`src/chat/templating.py`); переменная `title`
доступна глобально из настроек (`Чат посёлка`).

## Шаблоны

| Файл | Назначение |
|---|---|
| `templates/base.html` | Каркас страницы: Bootstrap 5.3.3 (CDN), `css/app.css`, подключение `navbar.html`, блоки `title`, `content`, `scripts` |
| `templates/partials/navbar.html` | Навигационная панель: бренд-ссылка на `/`, имя пользователя и кнопка «Выйти» (`/logout`), если `user` передан |
| `templates/pages/index.html` | Страница чата: заголовок, контейнер `#messages`, форма `#chat-form` с `#chat-input` |

`user` передаётся только в `pages/index.html`; в `navbar.html` он используется,
только если определён (`{% if user %}`).

## Клиентский скрипт `static/js/chat.js`

- Открывает WebSocket `${ws|wss}://${location.host}/ws`.
- На `message` парсит JSON `{author, text}`, добавляет строку в `#messages`
  (текст вставляется через `textContent`, без HTML-инъекций) и прокручивает вниз.
- На `submit` формы отправляет значение поля и очищает его.
- Обработка ошибок соединения и переподключение не реализованы.

## Стили

- `static/css/app.css` — placeholder для сервис-специфичных стилей поверх Bootstrap.

## Документация

- [index.md](index.md) — индекс раздела.
- [log.md](log.md) — журнал изменений.
