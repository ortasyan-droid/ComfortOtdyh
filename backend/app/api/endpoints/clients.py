
import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.api.dependencies import (
    get_current_admin,
    get_optional_current_user,
)

from app.models.client import Client
from app.models.tour import Tour
from app.models.user import User

from app.schemas.client import (
    CLIENT_STATUSES,
    ClientCreate,
    BookingCreate,
    ClientUpdate,
    ClientResponse,
)


router = APIRouter(
    prefix="/clients",
    tags=["Клиенты"],
)


def validate_client_status(status_value: str):
    if status_value not in CLIENT_STATUSES:
        raise HTTPException(
            status_code=400,
            detail="Недопустимый статус заявки",
        )


# просмотр заявок доступен только администраторам
@router.get("/", response_model=list[ClientResponse])
def get_clients(
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin),
):
    return db.query(Client).order_by(Client.id.desc()).all()


# создание клиента доступно только администраторам
@router.post(
    "/",
    response_model=ClientResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_client(
    client_data: ClientCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin),
):
    validate_client_status(client_data.status)

    existing = db.query(Client).filter(
        Client.client_number == client_data.client_number
    ).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Клиент с таким номером уже существует",
        )

    if client_data.tour_id is not None:
        tour = db.query(Tour).filter(
            Tour.id == client_data.tour_id
        ).first()

        if tour is None:
            raise HTTPException(
                status_code=404,
                detail="Выбранный тур не найден",
            )

    client = Client(**client_data.model_dump())

    db.add(client)
    db.commit()
    db.refresh(client)

    return client


# публичное бронирование тура
@router.post(
    "/booking",
    response_model=ClientResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_booking(
    booking_data: BookingCreate,
    db: Session = Depends(get_db),
    current_user: User | None = Depends(get_optional_current_user),
):
    tour = db.query(Tour).filter(
        Tour.id == booking_data.tour_id
    ).first()

    if tour is None:
        raise HTTPException(
            status_code=404,
            detail="Выбранный тур не найден",
        )

    client_number = f"BOOK-{uuid.uuid4().hex[:12].upper()}"

    client = Client(
        client_number=client_number,
        full_name=booking_data.full_name,
        phone=booking_data.phone,
        tour_id=booking_data.tour_id,
        status="Новая",
        user_id=current_user.id if current_user else None,
    )

    db.add(client)
    db.commit()
    db.refresh(client)

    return client


# изменение заявки доступно только администраторам
@router.put("/{client_id}", response_model=ClientResponse)
def update_client(
    client_id: int,
    client_data: ClientUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin),
):
    client = db.query(Client).filter(
        Client.id == client_id
    ).first()

    if client is None:
        raise HTTPException(
            status_code=404,
            detail="Клиент не найден",
        )

    validate_client_status(client_data.status)

    existing = db.query(Client).filter(
        Client.client_number == client_data.client_number,
        Client.id != client_id,
    ).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Клиент с таким номером уже существует",
        )

    if client_data.tour_id is not None:
        tour = db.query(Tour).filter(
            Tour.id == client_data.tour_id
        ).first()

        if tour is None:
            raise HTTPException(
                status_code=404,
                detail="Выбранный тур не найден",
            )

    for key, value in client_data.model_dump().items():
        setattr(client, key, value)

    db.commit()
    db.refresh(client)

    return client


# удаление заявки доступно только администраторам
@router.delete("/{client_id}")
def delete_client(
    client_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin),
):
    client = db.query(Client).filter(
        Client.id == client_id
    ).first()

    if client is None:
        raise HTTPException(
            status_code=404,
            detail="Клиент не найден",
        )

    db.delete(client)
    db.commit()

    return {"message": "Клиент успешно удалён"}
