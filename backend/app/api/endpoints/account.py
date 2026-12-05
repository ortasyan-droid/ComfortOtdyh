
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session, joinedload

from app.database.session import get_db
from app.api.dependencies import get_current_user
from app.models.user import User
from app.models.client import Client
from app.models.tour import Tour

router = APIRouter(
    prefix="/account",
    tags=["Личный кабинет"]
)


@router.get("/me")
def get_my_account(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    bookings = (
        db.query(Client)
        .options(
            joinedload(Client.tour).joinedload(Tour.country)
        )
        .filter(Client.user_id == current_user.id)
        .order_by(Client.id.desc())
        .all()
    )

    booking_list = []

    for booking in bookings:
        tour_data = None

        if booking.tour:
            country_data = None

            if booking.tour.country:
                country_data = {
                    "id": booking.tour.country.id,
                    "name": booking.tour.country.name
                }

            tour_data = {
                "id": booking.tour.id,
                "name": booking.tour.name,
                "price": float(booking.tour.price),
                "duration_days": booking.tour.duration_days,
                "country": country_data
            }

        booking_list.append({
            "id": booking.id,
            "client_number": booking.client_number,
            "full_name": booking.full_name,
            "phone": booking.phone,
            "status": booking.status,
            "tour_id": booking.tour_id,
            "tour": tour_data
        })

    return {
        "user": {
            "id": current_user.id,
            "full_name": current_user.full_name,
            "email": current_user.email,
            "role": current_user.role
        },
        "bookings": booking_list
    }
