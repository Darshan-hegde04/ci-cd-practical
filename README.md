# CI/CD Practical API

A small FastAPI application used to learn CI/CD, Docker, image registries, and deployment.

## Run locally

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py -m uvicorn app.main:app --reload
```

Open http://localhost:8000 and http://localhost:8000/health.

## Run tests

```powershell
py -m pytest
```

## Build and run with Docker

```powershell
docker build -t ci-cd-practical:v1 .
docker run --rm -p 8000:8000 ci-cd-practical:v1
```

Or use Docker Compose:

```powershell
docker compose up --build
```

Open http://localhost:8000.

Stop the Compose app with:

```powershell
docker compose down
```
