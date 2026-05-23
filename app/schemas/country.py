from pydantic import BaseModel, ConfigDict


class CountryBase(BaseModel):
    name: str
    capital: str
    region: str
    subregion: str
    population: int
    area_km2: float
    currency: str
    language: str


class CountryCreate(CountryBase):
    pass


class CountryUpdate(BaseModel):
    capital: str | None = None
    region: str | None = None
    subregion: str | None = None
    population: int | None = None
    area_km2: float | None = None
    currency: str | None = None
    language: str | None = None


class CountryResponse(CountryBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


class CountryStats(BaseModel):
    total_countries: int
    total_population: int
    average_population: float
    total_area_km2: float
