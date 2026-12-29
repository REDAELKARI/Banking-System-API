build:
	docker compose -f local.yml up -d --build --remove-orphans

up:
	docker compose -f local.yml up -d

down-v:
	docker compose -f local.yml down -v

down:
	docker compose -f local.yml down

makemigration:
	docker compose -f local.yml exec -it api alembic revision --autogenerate -m "$(message)"

migrate:
	docker compose -f local.yml exec -it api alembic upgrade head

history:
	docker compose -f local.yml exec -it api alembic history

current-migration:
	docker compose -f local.yml exec -it api alembic current

downgrade:
	docker compose -f local.yml exec -it api alembic downgrade $(version)

inspect-network:
	docker network inspect banky_local_nw

psql:
	docker compose -f local.yml exec -it postgres psql -U admin -d banky

docker compose -f local.yml exec api python -m src.backend.app.core.management.commands.seed_db