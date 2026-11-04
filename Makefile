build:
	docker compose -f local.yml up --build -d --remove-orphans

up:
	docker compose -f local.yml up -d

down:
	docker compose -f local.yml down

down-v:
	docker compose -f local.yml down -v

show-logs:
	docker compose -f local.yml logs -f

show-logs-api:
	docker compose -f local.yml logs api

show-logs-postgres:
	docker compose -f local.yml logs postgres

show-logs-mailhog:
	docker compose -f local.yml logs mailhog 

show-logs-nginx:
	docker compose -f local.yml logs nginx

show-logs-celery:
	docker compose -f local.yml logs celery

show-logs-flower:
	docker compose -f local.yml logs flower

makemigrations:
	docker compose -f local.yml run --rm api python manage.py makemigrations

makemigrations-running:
	docker compose -f local.yml exec api python manage.py makemigrations

migrate:
	docker compose -f local.yml run --rm api python manage.py migrate

migrate-running:
	docker compose -f local.yml exec api python manage.py migrate

collectstatic:
	docker compose -f local.yml run --rm api python manage.py collectstatic --noinput --clear

collectstatic-running:
	docker compose -f local.yml exec api python manage.py collectstatic --noinput --clear

create-superuser:
	docker compose -f local.yml run --rm api python manage.py createsuperuser

create-superuser-running:
	docker compose -f local.yml exec api python manage.py createsuperuser

psql:
	docker compose -f local.yml exec postgres psql -U textgrid -d textgrid-db

flake8:
	docker compose -f local.yml exec api flake8 .

black-check:
	docker compose -f local.yml exec api black --check --exclude=migrations .

black-diff:
	docker compose -f local.yml exec api black --diff --exclude=migrations .

black:
	docker compose -f local.yml exec api black --exclude=migrations .

isort-check:
	docker compose -f local.yml exec api isort . --check-only --skip .venv --skip migrations

isort-diff:
	docker compose -f local.yml exec api isort . --diff --skip .venv --skip migrations

isort:
	docker compose -f local.yml exec api isort . --skip .venv --skip migrations
