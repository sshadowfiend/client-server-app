BIN := .venv/bin

run:
	docker start postgres_db
	$(BIN)/alembic upgrade head
	$(BIN)/uvicorn src.main:app --host 127.0.0.1 --port 8000 --reload