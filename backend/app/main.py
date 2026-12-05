
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy import text

from app.core.config import settings
from app.database.session import engine

from app.api.endpoints.auth import router as auth_router
from app.api.endpoints.countries import router as countries_router
from app.api.endpoints.tours import router as tours_router
from app.api.endpoints.clients import router as clients_router
from app.api.endpoints.images import router as images_router
from app.api.endpoints.account import router as account_router


# папка для загруженных изображений
UPLOAD_DIR = Path(__file__).resolve().parent.parent / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


# создание приложения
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


# подключение изображений
app.mount(
    "/uploads",
    StaticFiles(directory=UPLOAD_DIR),
    name="uploads"
)


# подключение маршрутов
app.include_router(auth_router, prefix="/api")
app.include_router(countries_router, prefix="/api")
app.include_router(tours_router, prefix="/api")
app.include_router(clients_router, prefix="/api")
app.include_router(images_router, prefix="/api")
app.include_router(account_router, prefix="/api")


# главная страница API
@app.get("/")
async def root():
    return {
        "message": "Добро пожаловать в ComfortOtdyh API",
        "status": "running"
    }


# информация об API
@app.get("/api")
async def api_info():
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "description": "REST API туристической компании КомфортОтдых"
    }


# проверка работоспособности сервера
@app.get("/api/health")
async def health_check():
    return {
        "status": "ok",
        "message": "Сервер работает"
    }


# проверка подключения к базе данных
@app.get("/api/health/db")
async def database_health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "ok",
            "database": "connected"
        }

    except Exception:
        return {
            "status": "error",
            "database": "disconnected"
        }
