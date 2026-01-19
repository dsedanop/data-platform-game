up:
	cp -n .env.example .env || true
	docker compose up -d postgres
	docker compose run --rm airflow-init
	docker compose up -d

down:
	docker compose down -v

logs:
	docker compose logs -f --tail=200

dbt-init:
	docker compose run --rm dbt dbt init demo_dbt --adapter duckdb

dbt-build:
	docker compose run --rm dbt dbt build

airflow-shell:
	docker compose exec airflow-webserver bash
