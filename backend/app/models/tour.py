
from sqlalchemy import ForeignKey, String, Text, Numeric, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.session import Base


class Tour(Base):
    __tablename__ = "tours"

    id: Mapped[int] = mapped_column(primary_key=True)

    tour_number: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    price: Mapped[float] = mapped_column(
        Numeric(10, 2),
        nullable=False
    )

    duration_days: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    image_path: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True
    )

    country_id: Mapped[int] = mapped_column(
        ForeignKey("countries.id", ondelete="RESTRICT"),
        nullable=False
    )

    country: Mapped["Country"] = relationship(
        back_populates="tours"
    )

    clients: Mapped[list["Client"]] = relationship(
        back_populates="tour"
    )
