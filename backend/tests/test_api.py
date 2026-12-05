
# тестирование основных маршрутов API

def test_root(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health(client):
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


# тестирование регистрации и авторизации

def test_register(client):
    response = client.post(
        "/api/auth/register",
        json={
            "email": "new@test.com",
            "full_name": "Новый пользователь",
            "password": "password123"
        }
    )

    assert response.status_code == 201
    assert response.json()["email"] == "new@test.com"
    assert response.json()["role"] == "client"


def test_register_duplicate_email(client):
    data = {
        "email": "new@test.com",
        "full_name": "Новый пользователь",
        "password": "password123"
    }

    client.post("/api/auth/register", json=data)
    response = client.post("/api/auth/register", json=data)

    assert response.status_code == 409


def test_login(client):
    client.post(
        "/api/auth/register",
        json={
            "email": "login@test.com",
            "full_name": "Пользователь",
            "password": "password123"
        }
    )

    response = client.post(
        "/api/auth/login",
        json={
            "email": "login@test.com",
            "password": "password123"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_login_wrong_password(client):
    client.post(
        "/api/auth/register",
        json={
            "email": "login@test.com",
            "full_name": "Пользователь",
            "password": "password123"
        }
    )

    response = client.post(
        "/api/auth/login",
        json={
            "email": "login@test.com",
            "password": "wrongpassword"
        }
    )

    assert response.status_code == 401


# тестирование стран

def test_get_countries(client, country):
    response = client.get("/api/countries/")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Италия"


def test_create_country(client, admin_headers):
    response = client.post(
        "/api/countries/",
        headers=admin_headers,
        json={"name": "Франция"}
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Франция"


def test_create_country_without_admin(client, user_headers):
    response = client.post(
        "/api/countries/",
        headers=user_headers,
        json={"name": "Франция"}
    )

    assert response.status_code == 403


def test_create_duplicate_country(client, admin_headers, country):
    response = client.post(
        "/api/countries/",
        headers=admin_headers,
        json={"name": "италия"}
    )

    assert response.status_code == 409


def test_delete_country(client, admin_headers, country):
    response = client.delete(
        f"/api/countries/{country.id}",
        headers=admin_headers
    )

    assert response.status_code == 200


def test_delete_country_with_tours(
    client,
    admin_headers,
    country,
    tour
):
    response = client.delete(
        f"/api/countries/{country.id}",
        headers=admin_headers
    )

    assert response.status_code == 409


def test_delete_missing_country(client, admin_headers):
    response = client.delete(
        "/api/countries/9999",
        headers=admin_headers
    )

    assert response.status_code == 404


# тестирование туров

def test_get_tours(client, tour):
    response = client.get("/api/tours/")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Отдых в Италии"


def test_create_tour(client, admin_headers, country):
    response = client.post(
        "/api/tours/",
        headers=admin_headers,
        json={
            "tour_number": "TOUR-002",
            "name": "Отдых во Франции",
            "description": "Тур по Франции",
            "price": 120000,
            "duration_days": 5,
            "country_id": country.id
        }
    )

    assert response.status_code == 201
    assert response.json()["tour_number"] == "TOUR-002"


def test_create_tour_duplicate_number(
    client,
    admin_headers,
    tour,
    country
):
    response = client.post(
        "/api/tours/",
        headers=admin_headers,
        json={
            "tour_number": "TOUR-001",
            "name": "Другой тур",
            "description": "Описание",
            "price": 100000,
            "duration_days": 5,
            "country_id": country.id
        }
    )

    assert response.status_code == 409


def test_create_tour_missing_country(client, admin_headers):
    response = client.post(
        "/api/tours/",
        headers=admin_headers,
        json={
            "tour_number": "TOUR-003",
            "name": "Новый тур",
            "description": "Описание",
            "price": 100000,
            "duration_days": 5,
            "country_id": 9999
        }
    )

    assert response.status_code == 404


def test_update_tour(client, admin_headers, tour, country):
    response = client.put(
        f"/api/tours/{tour.id}",
        headers=admin_headers,
        json={
            "tour_number": "TOUR-001",
            "name": "Обновлённый тур",
            "description": "Новое описание",
            "price": 170000,
            "duration_days": 10,
            "country_id": country.id
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Обновлённый тур"


def test_delete_tour(client, admin_headers, tour):
    response = client.delete(
        f"/api/tours/{tour.id}",
        headers=admin_headers
    )

    assert response.status_code == 200


def test_delete_tour_with_clients(
    client,
    admin_headers,
    db_session,
    tour
):
    from app.models.client import Client

    booking = Client(
        client_number="BOOK-TEST",
        full_name="Тестовый клиент",
        phone="+79990000000",
        status="Новая",
        tour_id=tour.id
    )

    db_session.add(booking)
    db_session.commit()

    response = client.delete(
        f"/api/tours/{tour.id}",
        headers=admin_headers
    )

    assert response.status_code == 409


# тестирование бронирования

def test_create_booking(client, tour):
    response = client.post(
        "/api/clients/booking",
        json={
            "full_name": "Иван Иванов",
            "phone": "+79990000000",
            "tour_id": tour.id
        }
    )

    assert response.status_code == 201
    assert response.json()["status"] == "Новая"
    assert response.json()["tour_id"] == tour.id
    assert response.json()["client_number"].startswith("BOOK-")


def test_booking_missing_tour(client):
    response = client.post(
        "/api/clients/booking",
        json={
            "full_name": "Иван Иванов",
            "phone": "+79990000000",
            "tour_id": 9999
        }
    )

    assert response.status_code == 404


def test_booking_with_authorized_user(
    client,
    user_headers,
    regular_user,
    tour
):
    response = client.post(
        "/api/clients/booking",
        headers=user_headers,
        json={
            "full_name": "Иван Иванов",
            "phone": "+79990000000",
            "tour_id": tour.id
        }
    )

    assert response.status_code == 201

    account_response = client.get(
        "/api/account/me",
        headers=user_headers
    )

    assert account_response.status_code == 200
    assert len(account_response.json()["bookings"]) == 1


# тестирование личного кабинета

def test_account_without_token(client):
    response = client.get("/api/account/me")

    assert response.status_code in (401, 403)


def test_account_with_token(client, user_headers, regular_user):
    response = client.get(
        "/api/account/me",
        headers=user_headers
    )

    assert response.status_code == 200
    assert response.json()["user"]["email"] == regular_user.email
    assert response.json()["bookings"] == []


# тестирование доступа администратора

def test_clients_list_without_admin(client, user_headers):
    response = client.get(
        "/api/clients/",
        headers=user_headers
    )

    assert response.status_code == 403


def test_clients_list_with_admin(client, admin_headers):
    response = client.get(
        "/api/clients/",
        headers=admin_headers
    )

    assert response.status_code == 200
    assert response.json() == []
