# Client-server-app

Приложение для учёта студентов, преподавателей, кафедр, групп, предметов и оценок.

- **Backend**: FastAPI + SQLAlchemy (async) + Alembic
- **Frontend**: Vue 3 + Vite + Pinia
- **БД**: PostgreSQL

## Запуск через Docker Compose

### Требования

- Docker и Docker Compose (плагин `docker compose`)

### Быстрый старт

```bash
docker compose up --build
```

После запуска доступны:

| Сервис   | Адрес                        |
|----------|------------------------------|
| Frontend | http://localhost:5173        |
| Backend  | http://localhost:8000        |
| Swagger  | http://localhost:8000/docs   |
| Postgres | localhost:5432               |

Порядок старта:

1. `db` — PostgreSQL с healthcheck (`pg_isready`). База данных создаётся автоматически из `POSTGRES_DB` при первом запуске на пустом volume.
2. `backend` — после `db` становится healthy. Entrypoint (`backend/entrypoint.sh`) выполняет:
   - `alembic upgrade head` — применение миграций;
   - `python -m backend.core.infrastructure.database.seed` — заполнение кафедр и предметов (идемпотентно);
   - запуск `uvicorn` на порту `APP_PORT` (по умолчанию `8000`).
3. `frontend` — собирается (`npm ci && npm run build`) и раздаётся через `vite preview` на порту `5173`.

### Остановка и перезапуск

```bash
# Остановить без удаления данных
docker compose down

# Запустить заново (миграции и сид выполнятся повторно и ничего не сломают)
docker compose up -d

# Пересобрать образы после изменения зависимостей/кода
docker compose up -d --build

# Логи
docker compose logs -f backend
```

### Сброс базы данных

Данные PostgreSQL хранятся в volume `pgdata`. Чтобы удалить БД и начать с нуля:

```bash
docker compose down -v
docker compose up --build
```

При следующем старте база создастся заново, миграции применятся, сид заполнит кафедры и предметы.

### Переменные окружения

Compose работает с дефолтными значениями и без `.env`. При необходимости можно скопировать пример:

```bash
cp .env.example .env
```

Основные переменные (`.env` / `.env.example`):

| Переменная         | Значение по умолчанию | Назначение                              |
|--------------------|-----------------------|-----------------------------------------|
| `POSTGRES_USER`    | `postgres`            | пользователь PostgreSQL                 |
| `POSTGRES_PASSWORD`| `postgres`            | пароль PostgreSQL                       |
| `POSTGRES_DB`      | `client_server_app`   | имя базы данных                         |
| `APP_PORT`         | `8000`                | порт backend (наружу и внутри)          |
| `APP_NAME`         | `Client-server-app`   | название приложения                     |
| `FRONTEND_API_URL` | `http://localhost:8000` | `VITE_API_URL` на этапе сборки фронта |
| `FRONTEND_WS_URL`  | `ws://localhost:8000/ws` | `VITE_WS_URL` на этапе сборки фронта |

> `VITE_API_URL` и `VITE_WS_URL` вшиваются в бандл при сборке фронтенда. Если меняешь адрес backend, пересобери фронт: `docker compose build frontend`.

Переменные `ASYNC_DB_URL` и `SYNC_DB_URL` для контейнера backend compose формирует сам, подставляя в качестве хоста имя сервиса `db`. Значения из `.env` с `localhost` нужны для локального запуска без Docker.


```bash
docker stop postgres_db
```

После остановки compose-стека можно вернуть:

```bash
docker start postgres_db
```

### Миграции

История миграций сведена к одному baseline `migration/versions/fdf02c960cfd_initial_schema.py`, который создаёт актуальную схему на чистой БД. ID ревизии совпадает с прежним head, поэтому существующая локальная БД (с `alembic_version = fdf02c960cfd`) остаётся совместимой: `alembic upgrade head` для неё — no-op.

Новая миграция (при изменении моделей):

```bash
.venv/bin/alembic revision --autogenerate -m "описание изменений"
.venv/bin/alembic upgrade head
```

## Локальный запуск без Docker

```bash
cp .env.example .env   # если ещё не сделано
make run_backend       # поднимает postgres_db, применяет миграции, запускает uvicorn
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

## Структура Docker-файлов

| Файл                        | Назначение                                              |
|-----------------------------|---------------------------------------------------------|
| `docker-compose.yml`        | сервисы `db`, `backend`, `frontend`, volume `pgdata`    |
| `backend/Dockerfile`        | образ backend (Python 3.11)                             |
| `backend/entrypoint.sh`     | миграции → сид → uvicorn                                |
| `frontend/Dockerfile`       | сборка Vite и раздача через `vite preview`              |
| `.dockerignore`             | исключения контекста сборки backend                     |
| `frontend/.dockerignore`    | исключения контекста сборки frontend                    |
