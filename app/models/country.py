from sqlalchemy import Integer, String, Float
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base


class Country(Base):
    __tablename__ = "countries"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(120), unique=True, index=True, nullable=False)
    capital: Mapped[str] = mapped_column(String(120), nullable=False)
    region: Mapped[str] = mapped_column(String(80), index=True, nullable=False)
    subregion: Mapped[str] = mapped_column(String(120), index=True, nullable=False)
    population: Mapped[int] = mapped_column(Integer, index=True, nullable=False)
    area_km2: Mapped[float] = mapped_column(Float, nullable=False)
    currency: Mapped[str] = mapped_column(String(20), index=True, nullable=False)
    language: Mapped[str] = mapped_column(String(80), index=True, nullable=False)
