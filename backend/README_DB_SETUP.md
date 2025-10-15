# Database Setup (Beginner-Friendly)

You can start quickly with SQLite (no setup) or use PostgreSQL (recommended for production).

## Option A: Quick Start with SQLite (default)
1. Ensure `.env` has:
   ```
   DATABASE_URL=sqlite:///./skillsprint.db
   ```
2. Run the API:
   ```bash
   cd backend
   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```
3. Tables will be created automatically at startup.

## Option B: PostgreSQL via Docker (recommended)
1. Copy `.env.example` to `.env` and (optionally) adjust secrets.
2. Start services:
   ```bash
   cd backend
   docker compose up -d --build
   ```
   This launches Postgres and the API. The API uses:
   ```
   DATABASE_URL=postgresql+psycopg2://postgres:postgres@db:5432/skillsprint
   ```
3. The API will auto-create tables on first start.

## Option C: PostgreSQL installed locally
1. Install PostgreSQL, create a database and user:
   ```sql
   CREATE DATABASE skillsprint;
   CREATE USER skillsprint WITH PASSWORD 'skillsprint';
   GRANT ALL PRIVILEGES ON DATABASE skillsprint TO skillsprint;
   ```
2. In `.env`, set:
   ```
   DATABASE_URL=postgresql+psycopg2://skillsprint:skillsprint@localhost:5432/skillsprint
   ```
3. Run the API.

## Migrations (optional, recommended)
Once the schema stabilizes, integrate Alembic migrations:
```bash
alembic init alembic
# configure alembic.ini sqlalchemy.url to DATABASE_URL
# generate migrations as you evolve models
alembic revision --autogenerate -m "init"
alembic upgrade head
```
