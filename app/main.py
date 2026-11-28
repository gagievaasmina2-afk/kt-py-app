import os

import psycopg
import redis
from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(
    title="FastAPI Docker CI/CD",
    description="Учебный проект: FastAPI + PostgreSQL + Redis + Celery",
    version="1.0.0",
)

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:secret@localhost:5432/appdb",
)
CELERY_BROKER_URL = os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0")


@app.get("/")
def root():
    return {"message": "Приложение успешно запущено!", "docs": "/docs"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/health/db")
def database_health():
    try:
        with psycopg.connect(DATABASE_URL, connect_timeout=3) as connection:
            connection.execute("SELECT 1")
        return {"database": "connected"}
    except Exception as exc:
        return JSONResponse(
            status_code=503,
            content={"database": "unavailable", "detail": str(exc)},
        )


@app.get("/health/redis")
def redis_health():
    try:
        client = redis.Redis.from_url(CELERY_BROKER_URL, socket_connect_timeout=3)
        client.ping()
        return {"redis": "connected"}
    except Exception as exc:
        return JSONResponse(
            status_code=503,
            content={"redis": "unavailable", "detail": str(exc)},
        )
