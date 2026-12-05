
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.api.dependencies import get_current_user
from app.models.country import Country
from app.models.tour import Tour


router = APIRouter(
    prefix="/images",
    tags=["Изображения"]
)

UPLOAD_DIR = Path(__file__).resolve().parents[3] / "uploads"

MAX_FILE_SIZE = 5 * 1024 * 1024

ALLOWED_TYPES = {
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".webp": "image/webp"
}


def validate_image(content: bytes, extension: str):
    if extension in (".jpg", ".jpeg"):
        return content.startswith(b"\xff\xd8\xff")

    if extension == ".png":
        return content.startswith(b"\x89PNG\r\n\x1a\n")

    if extension == ".webp":
        return (
            content[:4] == b"RIFF"
            and content[8:12] == b"WEBP"
        )

    return False


async def save_image(image: UploadFile, folder: str):
    extension = Path(image.filename or "").suffix.lower()

    if extension not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=400,
            detail="Допустимые форматы: JPG, PNG и WEBP"
        )

    if image.content_type != ALLOWED_TYPES[extension]:
        raise HTTPException(
            status_code=400,
            detail="Формат файла не соответствует его содержимому"
        )

    content = await image.read(MAX_FILE_SIZE + 1)

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Размер изображения не должен превышать 5 МБ"
        )

    if not validate_image(content, extension):
        raise HTTPException(
            status_code=400,
            detail="Загруженный файл не является корректным изображением"
        )

    destination_dir = UPLOAD_DIR / folder
    destination_dir.mkdir(parents=True, exist_ok=True)

    filename = f"{uuid4().hex}{extension}"
    destination = destination_dir / filename

    destination.write_bytes(content)

    return f"/uploads/{folder}/{filename}"


@router.post("/countries/{country_id}")
async def upload_country_image(
    country_id: int,
    image: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    country = db.query(Country).filter(
        Country.id == country_id
    ).first()

    if country is None:
        raise HTTPException(
            status_code=404,
            detail="Страна не найдена"
        )

    image_path = await save_image(image, "countries")

    country.image_path = image_path

    db.commit()

    return {
        "message": "Фотография страны сохранена",
        "image_path": image_path
    }


@router.post("/tours/{tour_id}")
async def upload_tour_image(
    tour_id: int,
    image: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    tour = db.query(Tour).filter(
        Tour.id == tour_id
    ).first()

    if tour is None:
        raise HTTPException(
            status_code=404,
            detail="Тур не найден"
        )

    image_path = await save_image(image, "tours")

    tour.image_path = image_path

    db.commit()

    return {
        "message": "Фотография тура сохранена",
        "image_path": image_path
    }
