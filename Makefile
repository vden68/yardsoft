SERVICES := admin home office chat portal
DEV := docker compose -f compose.yaml -f compose.dev.yaml
s ?= home

.PHONY: help env dev up down logs ps build migrate migrate-all revision test lint lock

help:
	@echo "make env                    — создать .env из .env.example"
	@echo "make dev                    — поднять всё для разработки (postgres, keycloak, nginx, сервисы)"
	@echo "make up / down              — прод-конфигурация (внешний postgres)"
	@echo "make logs s=home            — логи сервиса"
	@echo "make migrate s=home         — применить миграции сервиса (make migrate-all — всех)"
	@echo "make revision s=home m=...  — создать миграцию по изменениям моделей"
	@echo "make test / lint / lock     — тесты, линтер, обновить uv.lock во всех сервисах"

env:
	test -f .env || cp .env.example .env

dev: env
	$(DEV) up -d --build

up:
	docker compose up -d

down:
	$(DEV) down

logs:
	$(DEV) logs -f $(s)

ps:
	$(DEV) ps

build:
	$(DEV) build

migrate:
	$(DEV) exec $(s) alembic upgrade head

migrate-all:
	for svc in $(SERVICES); do $(DEV) exec $$svc alembic upgrade head || exit 1; done

revision:
	$(DEV) exec $(s) alembic revision --autogenerate -m "$(m)"

test:
	for svc in $(SERVICES); do (cd services/$$svc && uv run pytest -q) || exit 1; done

lint:
	for svc in $(SERVICES); do (cd services/$$svc && uv run ruff check . && uv run ruff format --check .) || exit 1; done

lock:
	for svc in $(SERVICES); do (cd services/$$svc && uv lock) || exit 1; done
