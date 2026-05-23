# API Examples

## List countries

```bash
curl http://127.0.0.1:8000/countries
```

## Search countries

```bash
curl "http://127.0.0.1:8000/countries?search=korea"
```

## Filter by region

```bash
curl "http://127.0.0.1:8000/countries?region=Asia"
```

## Sort by population

```bash
curl "http://127.0.0.1:8000/countries?sort_by=population&order=desc"
```

## Get statistics

```bash
curl http://127.0.0.1:8000/countries/stats
```

## Create a country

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
