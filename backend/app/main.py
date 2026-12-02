from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from app.core.config import settings
from app.database.session import engine
from app.api.endpoints.auth import router as auth_router


app = FastAPI(
    title="ComfortOtdyh API",
    description="REST API информационной системы туристической компании «КомфортОтдых»",
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)


# настройка cors
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# подключение маршрутов авторизации
app.include_router(
    auth_router,
    prefix="/api"
)


@app.get("/")
async def root():
    return {
        "message": "Добро пожаловать в ComfortOtdyh API",
        "status": "running"
    }


@app.get("/api")
async def api_info():
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "description": "REST API туристической компании КомфортОтдых"
    }


@app.get("/api/health")
async def health_check():
    return {
        "status": "ok",
        "message": "Сервер работает"
    }


@app.get("/api/health/db")
async def database_health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "ok",
            "database": "connected"
        }

    except Exception as error:
        return {
            "status": "error",
            "database": "disconnected",
            "details": str(error)
        }