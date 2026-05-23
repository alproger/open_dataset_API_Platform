from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.countries import router as countries_router
from app.api.health import router as health_router
from app.core.config import settings
from app.db.session import Base, SessionLocal, engine
from app.services.seed import seed_countries


def initialize_database():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_countries(db)
    finally:
        db.close()


@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    yield


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="A production-style API platform for exploring open datasets with search, filters, pagination, statistics, and protected write operations.",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "message": "Open Dataset API Platform",
        "docs": "/docs",
        "health": "/health",
        "dataset": "/countries",
    }


app.include_router(health_router)
app.include_router(countries_router)
