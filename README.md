# sensor-telemetry-api

REST API for storing and querying sensor readings. Built with FastAPI and PostgreSQL.

## Stack

FastAPI, PostgreSQL, SQLAlchemy 2.0, Alembic, Pydantic, pytest, Docker

## Run

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
docker compose up -d
alembic upgrade head
fastapi dev app/main.py
```

API docs: http://127.0.0.1:8000/docs

## Test

Create a `sensor_telemetry_test` database first, then:

```bash
pytest
```