import json
from pathlib import Path

from sqlalchemy.orm import Session

from app.models.country import Country

SEED_FILE = Path(__file__).resolve().parent.parent / "data" / "countries_seed.json"


def seed_countries(db: Session):
    if db.query(Country).count() > 0:
        return

    with SEED_FILE.open("r", encoding="utf-8") as file:
        countries = json.load(file)

    for item in countries:
        db.add(Country(**item))

    db.commit()
