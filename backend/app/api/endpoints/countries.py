
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.api.dependencies import get_current_admin
from app.models.country import Country
from app.schemas.country import CountryCreate, CountryResponse


router = APIRouter(
    prefix="/countries",
    tags=["Страны"]
)


# просмотр стран доступен всем посетителям
@router.get("/", response_model=list[CountryResponse])
def get_countries(
    db: Session = Depends(get_db)
):
    return db.query(Country).order_by(Country.name).all()


# добавление страны доступно только администраторам
@router.post(
    "/",
    response_model=CountryResponse,
    status_code=status.HTTP_201_CREATED
)
def create_country(
    country_data: CountryCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    name = country_data.name.strip()

    existing_countries = db.query(Country).all()

    existing_country = next(
        (
            country for country in existing_countries
            if country.name.casefold() == name.casefold()
        ),
        None
    )

    if existing_country:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Такая страна уже существует"
        )

    country = Country(name=name)

    db.add(country)
    db.commit()
    db.refresh(country)

    return country


# удаление страны доступно только администраторам
@router.delete("/{country_id}")
def delete_country(
    country_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    country = db.query(Country).filter(
        Country.id == country_id
    ).first()

    if country is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Страна не найдена"
        )

    if country.tours:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Нельзя удалить страну, к которой привязаны туры"
        )

    db.delete(country)
    db.commit()

    return {"message": "Страна успешно удалена"}
