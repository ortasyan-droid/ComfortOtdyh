
from pydantic import BaseModel, ConfigDict, Field


CLIENT_STATUSES = [
    "Новая",
    "Подтверждена",
    "Отменена"
]


class ClientCreate(BaseModel):
    client_number: str = Field(min_length=1, max_length=50)
    full_name: str = Field(min_length=2, max_length=150)
    phone: str = Field(min_length=5, max_length=30)
    tour_id: int | None = None
    status: str = "Новая"

    model_config = ConfigDict(str_strip_whitespace=True)


class BookingCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=150)
    phone: str = Field(min_length=5, max_length=30)
    tour_id: int

    model_config = ConfigDict(str_strip_whitespace=True)


class ClientUpdate(ClientCreate):
    pass


class ClientResponse(BaseModel):
    id: int
    client_number: str
    full_name: str
    phone: str
    tour_id: int | None
    status: str

    model_config = ConfigDict(from_attributes=True)
