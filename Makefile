BIN := .venv/bin

dev:
	docker start postgres_db
	$(BIN)/alembic upgrade head
	$(BIN)/uvicorn src.main:app --host 127.0.0.1 --port 8000 --reload
	cd /frontend
	npm run dev