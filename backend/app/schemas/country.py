
from pydantic import BaseModel, ConfigDict, Field


class CountryCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)


class CountryUpdate(BaseModel):
    name: str = Field(min_length=2, max_length=100)


class CountryResponse(BaseModel):
    id: int
    name: str
    image_path: str | None = None

    model_config = ConfigDict(from_attributes=True)


class CountryBrief(BaseModel):
    id: int
    name: str
    image_path: str | None = None

    model_config = ConfigDict(from_attributes=True)
