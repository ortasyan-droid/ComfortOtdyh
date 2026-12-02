from sqlalchemy import text
from app.database.session import engine
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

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