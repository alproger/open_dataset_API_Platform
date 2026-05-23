from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.country import CountryCreate, CountryResponse, CountryStats, CountryUpdate
from app.services.auth import verify_api_key
from app.services.country_service import (
    create_country,
    delete_country,
    get_countries,
    get_country_by_id,
    get_regions,
    get_stats,
    update_country,
)

router = APIRouter(prefix="/countries", tags=["Countries"])


@router.get("")
def list_countries(
    search: str | None = Query(default=None, description="Search by country, capital, region, subregion, or language"),
    region: str | None = None,
    currency: str | None = None,
    language: str | None = None,
    min_population: int | None = None,
    max_population: int | None = None,
    sort_by: str = Query(default="name", pattern="^(name|population|area_km2|region)$"),
    order: str = Query(default="asc", pattern="^(asc|desc)$"),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
):
    return get_countries(
        db=db,
        search=search,
        region=region,
        currency=currency,
        language=language,
        min_population=min_population,
        max_population=max_population,
        sort_by=sort_by,
        order=order,
        limit=limit,
        offset=offset,
    )


@router.get("/stats", response_model=CountryStats)
def country_statistics(db: Session = Depends(get_db)):
    return get_stats(db)


@router.get("/regions")
def country_regions(db: Session = Depends(get_db)):
    return {"regions": get_regions(db)}


@router.get("/{country_id}", response_model=CountryResponse)
def retrieve_country(country_id: int, db: Session = Depends(get_db)):
    country = get_country_by_id(db, country_id)
    if not country:
        raise HTTPException(status_code=404, detail="Country not found")
    return country


@router.post("", response_model=CountryResponse, status_code=status.HTTP_201_CREATED, dependencies=[Depends(verify_api_key)])
def add_country(payload: CountryCreate, db: Session = Depends(get_db)):
    return create_country(db, payload)


@router.patch("/{country_id}", response_model=CountryResponse, dependencies=[Depends(verify_api_key)])
def edit_country(country_id: int, payload: CountryUpdate, db: Session = Depends(get_db)):
    country = get_country_by_id(db, country_id)
    if not country:
        raise HTTPException(status_code=404, detail="Country not found")
    return update_country(db, country, payload)


@router.delete("/{country_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(verify_api_key)])
def remove_country(country_id: int, db: Session = Depends(get_db)):
    country = get_country_by_id(db, country_id)
    if not country:
        raise HTTPException(status_code=404, detail="Country not found")
    delete_country(db, country)
    return None
