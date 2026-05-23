# Open Dataset API Platform

Open Dataset API Platform is a backend-only REST API project built with **FastAPI**.  
It shows how to turn an open dataset into a clean, searchable, documented, and production-style API.

The demo dataset contains country information, but the same structure can be reused for any public dataset such as universities, jobs, salaries, GitHub repositories, movies, or education data.

## What does it do?

This API allows users to explore a dataset through search, filters, sorting, pagination, and statistics endpoints.

It is designed as a portfolio project to demonstrate backend development skills, API design, database usage, documentation, and testing.

## Main Features

- REST API built with FastAPI
- SQLite database by default
- Automatic dataset seeding
- Search by country, capital, region, subregion, or language
- Filter by region, currency, language, and population range
- Sort by name, population, area, or region
- Pagination with `limit` and `offset`
- Dataset statistics endpoint
- Protected create, update, and delete endpoints using API key
- Swagger/OpenAPI documentation
- Docker support
- Pytest test setup
- Clean project structure

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Uvicorn
- Docker
- Pytest

## Project Structure

```bash
open-dataset-api-platform/
│
├── app/
│   ├── api/
│   │   ├── countries.py
│   │   └── health.py
│   ├── core/
│   │   └── config.py
│   ├── data/
│   │   └── countries_seed.json
│   ├── db/
│   │   └── session.py
│   ├── models/
│   │   └── country.py
│   ├── schemas/
│   │   └── country.py
│   ├── services/
│   │   ├── auth.py
│   │   ├── country_service.py
│   │   └── seed.py
│   └── main.py
│
├── docs/
│   └── API_EXAMPLES.md
├── scripts/
│   └── import_countries.py
├── tests/
│   └── test_api.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## How to Run Locally

Clone the repository:

```bash
git clone https://github.com/your-username/open-dataset-api-platform.git
cd open-dataset-api-platform
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

```bash
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the API:

```bash
uvicorn app.main:app --reload
```

Open the API in your browser:

```bash
http://127.0.0.1:8000
```

Swagger documentation:

```bash
http://127.0.0.1:8000/docs
```

## How to Run with Docker

```bash
docker compose up --build
```

Then open:

```bash
http://127.0.0.1:8000/docs
```

## Environment Variables

Create a `.env` file based on `.env.example`:

```env
APP_NAME="Open Dataset API Platform"
APP_VERSION="1.0.0"
DATABASE_URL="sqlite:///./open_dataset.db"
API_KEY="change-this-api-key"
```

The `API_KEY` is required for protected write operations.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Health check |
| GET | `/countries` | List countries with search, filters, sorting, and pagination |
| GET | `/countries/{country_id}` | Get one country by ID |
| GET | `/countries/stats` | Dataset statistics |
| GET | `/countries/regions` | List available regions |
| POST | `/countries` | Add a new country, requires API key |
| PATCH | `/countries/{country_id}` | Update a country, requires API key |
| DELETE | `/countries/{country_id}` | Delete a country, requires API key |

## Example Requests

List countries:

```bash
curl http://127.0.0.1:8000/countries
```

Search:

```bash
curl "http://127.0.0.1:8000/countries?search=korea"
```

Filter by region:

```bash
curl "http://127.0.0.1:8000/countries?region=Asia"
```

Sort by population:

```bash
curl "http://127.0.0.1:8000/countries?sort_by=population&order=desc"
```

Pagination:

```bash
curl "http://127.0.0.1:8000/countries?limit=5&offset=0"
```

Get statistics:

```bash
curl http://127.0.0.1:8000/countries/stats
```

Create new item:

```bash
curl -X POST http://127.0.0.1:8000/countries \
  -H "Content-Type: application/json" \
  -H "x-api-key: change-this-api-key" \
  -d '{
    "name": "Example Country",
    "capital": "Example City",
    "region": "Example Region",
    "subregion": "Example Subregion",
    "population": 1000000,
    "area_km2": 12345.6,
    "currency": "EXC",
    "language": "Example Language"
  }'
```

## Testing

Run tests:

```bash
pytest
```

## Portfolio Description

A backend-only Open Dataset API Platform built with FastAPI.  
The project demonstrates REST API design, SQLAlchemy database modeling, search, filtering, sorting, pagination, protected endpoints, automatic dataset seeding, Docker setup, Swagger documentation, and automated tests.

## Future Improvements

- PostgreSQL support by default
- Redis caching
- Rate limiting
- CSV upload endpoint
- Admin user authentication
- Background dataset refresh jobs
- Advanced analytics endpoints
- CI/CD with GitHub Actions

## Author

alproger
