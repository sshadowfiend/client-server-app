BIN := .venv/bin

run_backend:
	docker start postgres_db
	$(BIN)/alembic upgrade head
	$(BIN)/python3 -m backend.main