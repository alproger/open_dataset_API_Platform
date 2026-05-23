from sqlalchemy import func, or_
from sqlalchemy.orm import Session

from app.models.country import Country
from app.schemas.country import CountryCreate, CountryUpdate


def get_countries(
    db: Session,
    search: str | None = None,
    region: str | None = None,
    currency: str | None = None,
    language: str | None = None,
    min_population: int | None = None,
    max_population: int | None = None,
    sort_by: str = "name",
    order: str = "asc",
    limit: int = 20,
    offset: int = 0,
):
    query = db.query(Country)

    if search:
        pattern = f"%{search}%"
        query = query.filter(
            or_(
                Country.name.ilike(pattern),
                Country.capital.ilike(pattern),
                Country.region.ilike(pattern),
                Country.subregion.ilike(pattern),
                Country.language.ilike(pattern),
            )
        )

    if region:
        query = query.filter(Country.region.ilike(region))
    if currency:
        query = query.filter(Country.currency.ilike(currency))
    if language:
        query = query.filter(Country.language.ilike(language))
    if min_population is not None:
        query = query.filter(Country.population >= min_population)
    if max_population is not None:
        query = query.filter(Country.population <= max_population)

    allowed_sort_fields = {
        "name": Country.name,
        "population": Country.population,
        "area_km2": Country.area_km2,
        "region": Country.region,
    }
    sort_column = allowed_sort_fields.get(sort_by, Country.name)

    if order.lower() == "desc":
        sort_column = sort_column.desc()

    total = query.count()
    items = query.order_by(sort_column).offset(offset).limit(limit).all()
    return {"total": total, "limit": limit, "offset": offset, "items": items}


def get_country_by_id(db: Session, country_id: int):
    return db.query(Country).filter(Country.id == country_id).first()


def create_country(db: Session, payload: CountryCreate):
    country = Country(**payload.model_dump())
    db.add(country)
    db.commit()
    db.refresh(country)
    return country


def update_country(db: Session, country: Country, payload: CountryUpdate):
    updates = payload.model_dump(exclude_unset=True)
    for key, value in updates.items():
        setattr(country, key, value)
    db.commit()
    db.refresh(country)
    return country


def delete_country(db: Session, country: Country):
    db.delete(country)
    db.commit()


def get_stats(db: Session):
    total_countries = db.query(func.count(Country.id)).scalar() or 0
    total_population = db.query(func.sum(Country.population)).scalar() or 0
    avg_population = db.query(func.avg(Country.population)).scalar() or 0
    total_area = db.query(func.sum(Country.area_km2)).scalar() or 0

    return {
        "total_countries": total_countries,
        "total_population": int(total_population),
        "average_population": round(float(avg_population), 2),
        "total_area_km2": round(float(total_area), 2),
    }


def get_regions(db: Session):
    return [row[0] for row in db.query(Country.region).distinct().order_by(Country.region).all()]
