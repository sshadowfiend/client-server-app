#!/bin/sh
set -eu

echo "Applying database migrations..."
alembic upgrade head

echo "Seeding database..."
python -m backend.core.infrastructure.database.seed

echo "Starting uvicorn..."
exec uvicorn backend.main:app --host 0.0.0.0 --port "${APP_PORT:-8000}"
