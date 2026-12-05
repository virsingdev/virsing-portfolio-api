# Virsing Portfolio Backend (`FastAPI`)

Asynchronous REST API and CMS backend for **Virsing Vasava's** personal portfolio (`virsing.com`), built with **FastAPI**, **SQLAlchemy 2.0 (Async)**, **Alembic**, and **PostgreSQL** (with **SQLite** support for local development).

## Tech Stack

- **Framework:** FastAPI + Uvicorn
- **ORM & Migrations:** SQLAlchemy (`asyncio`), `asyncpg` / `aiosqlite`, Alembic
- **Validation & Auth:** Pydantic v2 (`email-validator`), `pydantic-settings`, `python-jose`, `passlib[bcrypt]` (`bcrypt<4.1.0`)
- **Content & Media:** `markdown`, `bleach`, `Pillow`, `aiofiles`
- **Rate Limiting & HTTP:** `slowapi`, `httpx`

## Project Layout

```text
backend/
├── alembic/          # Database migrations
├── app/
│   ├── api/          # Auth & portfolio route handlers
│   ├── core/         # Config, async DB engine, JWT/password helpers
│   ├── models/       # SQLAlchemy ORM models (User, Profile, Project, etc.)
│   └── schemas/      # Pydantic request/response schemas
├── scripts/          # Utility scripts
├── tests/            # Pytest / HTTPX test suite
├── uploads/          # Uploaded images/files
├── .env.example
├── alembic.ini
├── Dockerfile
├── requirements.txt
└── seed.py