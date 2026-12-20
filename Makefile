.PHONY: up down logs ps test lint format shell
up:
	docker compose up --build -d
down:
	docker compose down
logs:
	docker compose logs -f --tail=100
ps:
	docker compose ps
test:
	python -m pytest -q
lint:
	ruff check apps/api tests
format:
	ruff format apps/api tests
shell:
	docker compose exec api sh
