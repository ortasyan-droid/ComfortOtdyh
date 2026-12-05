
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.api.dependencies import get_current_admin
from app.models.tour import Tour
from app.models.country import Country
from app.schemas.tour import TourCreate, TourUpdate, TourResponse


router = APIRouter(
    prefix="/tours",
    tags=["Туры"]
)


# список туров доступен всем посетителям
@router.get("/", response_model=list[TourResponse])
def get_tours(
    db: Session = Depends(get_db)
):
    return db.query(Tour).order_by(Tour.id.desc()).all()


# добавление тура доступно только администраторам
@router.post(
    "/",
    response_model=TourResponse,
    status_code=status.HTTP_201_CREATED
)
def create_tour(
    tour_data: TourCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    existing = db.query(Tour).filter(
        Tour.tour_number == tour_data.tour_number
    ).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Тур с таким номером уже существует"
        )

    country = db.query(Country).filter(
        Country.id == tour_data.country_id
    ).first()

    if country is None:
        raise HTTPException(
            status_code=404,
            detail="Страна не найдена"
        )

    tour = Tour(**tour_data.model_dump())

    db.add(tour)
    db.commit()
    db.refresh(tour)

    return tour


# редактирование тура доступно только администраторам
@router.put("/{tour_id}", response_model=TourResponse)
def update_tour(
    tour_id: int,
    tour_data: TourUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    tour = db.query(Tour).filter(Tour.id == tour_id).first()

    if tour is None:
        raise HTTPException(
            status_code=404,
            detail="Тур не найден"
        )

    existing = db.query(Tour).filter(
        Tour.tour_number == tour_data.tour_number,
        Tour.id != tour_id
    ).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Тур с таким номером уже существует"
        )

    country = db.query(Country).filter(
        Country.id == tour_data.country_id
    ).first()

    if country is None:
        raise HTTPException(
            status_code=404,
            detail="Страна не найдена"
        )

    for key, value in tour_data.model_dump().items():
        setattr(tour, key, value)

    db.commit()
    db.refresh(tour)

    return tour


# удаление тура доступно только администраторам
@router.delete("/{tour_id}")
def delete_tour(
    tour_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    tour = db.query(Tour).filter(Tour.id == tour_id).first()

    if tour is None:
        raise HTTPException(
            status_code=404,
            detail="Тур не найден"
        )

    if tour.clients:
        raise HTTPException(
            status_code=409,
            detail="Нельзя удалить тур, к которому привязаны клиенты"
        )

    db.delete(tour)
    db.commit()

    return {"message": "Тур успешно удалён"}
