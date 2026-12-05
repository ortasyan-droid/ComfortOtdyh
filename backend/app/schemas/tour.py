
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.country import CountryBrief


class TourCreate(BaseModel):
    tour_number: str = Field(min_length=1, max_length=50)
    name: str = Field(min_length=2, max_length=150)
    description: str | None = None
    price: Decimal = Field(gt=0)
    duration_days: int = Field(gt=0)
    country_id: int = Field(gt=0)


class TourUpdate(TourCreate):
    pass


class TourResponse(BaseModel):
    id: int
    tour_number: str
    name: str
    description: str | None = None
    price: Decimal
    duration_days: int
    country_id: int
    image_path: str | None = None
    country: CountryBrief | None = None

    model_config = ConfigDict(from_attributes=True)
