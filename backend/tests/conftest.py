
import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from fastapi.testclient import TestClient

from app.main import app
from app.database.session import Base, get_db
from app.models.user import User
from app.models.country import Country
from app.models.tour import Tour
from app.models.client import Client
from app.core.security import create_access_token


@pytest.fixture
def engine():
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )

    Base.metadata.create_all(bind=test_engine)

    yield test_engine

    Base.metadata.drop_all(bind=test_engine)
    test_engine.dispose()


@pytest.fixture
def db_session(engine):
    TestingSessionLocal = sessionmaker(
        bind=engine,
        autoflush=False,
        autocommit=False
    )

    db = TestingSessionLocal()

    try:
        yield db
    finally:
        db.close()


@pytest.fixture
def client(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


@pytest.fixture
def regular_user(db_session):
    user = User(
        email="user@test.com",
        full_name="Тестовый пользователь",
        hashed_password="test_password",
        role="client",
        is_active=True
    )

    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)

    return user


@pytest.fixture
def admin_user(db_session):
    user = User(
        email="admin@test.com",
        full_name="Тестовый администратор",
        hashed_password="test_password",
        role="admin",
        is_active=True
    )

    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)

    return user


@pytest.fixture
def user_headers(regular_user):
    token = create_access_token(
        data={"sub": regular_user.email}
    )

    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def admin_headers(admin_user):
    token = create_access_token(
        data={"sub": admin_user.email}
    )

    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def country(db_session):
    item = Country(name="Италия")

    db_session.add(item)
    db_session.commit()
    db_session.refresh(item)

    return item


@pytest.fixture
def tour(db_session, country):
    item = Tour(
        tour_number="TOUR-001",
        name="Отдых в Италии",
        description="Тестовое описание тура",
        price=150000,
        duration_days=7,
        country_id=country.id
    )

    db_session.add(item)
    db_session.commit()
    db_session.refresh(item)

    return item
