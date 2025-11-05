CONTAINER_NAME = fastapi_app
.DEFAULT_GOAL := up

.PHONY: up down build rebuild restart logs clean bash tests

up:
	docker compose up -d

down:
	docker compose down

build:
	docker compose build

rebuild:
	docker compose build --no-cache

restart:
	docker compose restart

logs:
	docker compose logs -f

clean:
	docker compose down -v

bash:
	docker exec -it $(CONTAINER_NAME) bash

tests:
	docker compose exec $(CONTAINER_NAME) pytest -v
