"""Import countries from app/data/countries_seed.json into the database."""
from app.db.session import Base, SessionLocal, engine
from app.services.seed import seed_countries

Base.metadata.create_all(bind=engine)

db = SessionLocal()
try:
    seed_countries(db)
    print("Dataset import completed.")
finally:
    db.close()
