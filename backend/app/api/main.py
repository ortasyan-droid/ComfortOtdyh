
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from app.database.session import engine

from app.api.endpoints.auth import router as auth_router
from app.api.endpoints.countries import router as countries_router
from app.api.endpoints.tours import router as tours_router
from app.api.endpoints.clients import router as clients_router
from app.api.endpoints.account import router as account_router


# создание приложения
app = FastAPI(
    title="КомфортОтдых",
    description="Информационная система туристической компании КомфортОтдых",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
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


# подключение маршрутов
app.include_router(auth_router, prefix="/api")
app.include_router(countries_router, prefix="/api")
app.include_router(tours_router, prefix="/api")
app.include_router(clients_router, prefix="/api")
app.include_router(account_router, prefix="/api")


# главная страница api
@app.get("/")
async def root():
    return {
        "message": "Добро пожаловать в информационную систему КомфортОтдых!",
        "application": "ComfortOtdyh",
        "version": "1.0.0",
        "status": "success"
    }


# проверка работоспособности сервера
@app.get("/api/health")
async def health_check():
    return {
        "status": "ok",
        "message": "Сервер работает",
        "application": "ComfortOtdyh"
    }


# информация о доступных разделах
@app.get("/api")
async def api_info():
    return {
        "application": "ComfortOtdyh API",
        "modules": [
            "accounts",
            "countries",
            "clients",
            "tours",
            "hotels"
        ],
        "documentation": "/docs"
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
