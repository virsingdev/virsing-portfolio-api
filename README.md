
# Virsing Portfolio API

**A modern, asynchronous REST API and headless CMS powering [virsing.com](https://virsing.com) — the personal portfolio of Virsing Vasava.**

Built with **FastAPI, Python, SQLAlchemy 2.0, Alembic, and PostgreSQL**, this API provides a secure, scalable backend for managing portfolio content, professional experience, projects, technical articles, media assets, and contact submissions.

Designed with performance, maintainability, and clean API architecture in mind.

<p align="center">

  ![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
  ![FastAPI](https://img.shields.io/badge/FastAPI-Async-009688?logo=fastapi&logoColor=white)
  ![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-D71F00?logo=sqlalchemy&logoColor=white)
  ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql&logoColor=white)
  ![Alembic](https://img.shields.io/badge/Alembic-Migrations-6BA81E)
  ![License](https://img.shields.io/badge/License-MIT-blue.svg)

</p>

---

## Overview

The Virsing Portfolio API is a standalone backend application that powers a dynamic personal portfolio and content management system.

It separates the frontend presentation layer from backend business logic, allowing the portfolio website to consume structured content through RESTful endpoints.

The API also provides authenticated administrative functionality for managing portfolio information without modifying frontend source code.

**Live Website:** https://virsing.com

**API Base URL:** `https://api.virsing.com` (configure according to deployment)

**API Documentation:**
- Swagger UI: `/docs`
- ReDoc: `/redoc`
- OpenAPI Schema: `/openapi.json`

---

## Key Features

### Authentication & Security

- JWT-based authentication for administrators.
- Secure password hashing using bcrypt.
- Protected administrative endpoints.
- Token-based authorization.
- Request validation using Pydantic v2.
- HTML sanitization to prevent unsafe content rendering.

### Portfolio Content Management

Manage all major sections of the personal portfolio:

- **Profile Management** – Personal information, professional summary, contact details, and social links.
- **Projects Management** – Project descriptions, technologies, features, images, and external links.
- **Experience Management** – Employment history, responsibilities, achievements, and timelines.
- **Education Management** – Academic qualifications and certifications.
- **Skills Management** – Technical skills, categories, and proficiency information.
- **Blog & Technical Posts** – Create and manage articles, tutorials, and technical content.
- **Resume Management** – Upload and manage resume documents and related media.
- **Media Management** – Handle portfolio images and uploaded assets.

### Contact Management

- Public contact form submission.
- Request validation and email verification.
- Per-IP rate limiting using SlowAPI.
- Secure storage of submitted messages.
- Protection against excessive or automated submissions.

### Content Processing

- Markdown-to-HTML conversion.
- HTML sanitization using Bleach.
- Safe content rendering.
- Image validation and media handling.

### Asynchronous Architecture

- Fully asynchronous FastAPI endpoints.
- SQLAlchemy 2.0 asynchronous ORM.
- Async database sessions.
- PostgreSQL support through asyncpg.
- SQLite support through aiosqlite.
- Database migrations managed with Alembic.

### Developer Experience

- Interactive Swagger API documentation.
- Environment-based configuration.
- Database migration support.
- Idempotent database seeding.
- Automated tests using pytest and pytest-asyncio.
- Docker-based deployment support.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Backend Framework | FastAPI |
| ASGI Server | Uvicorn |
| ORM | SQLAlchemy 2.0 Async |
| Database | PostgreSQL, SQLite |
| PostgreSQL Driver | asyncpg |
| SQLite Driver | aiosqlite |
| Migrations | Alembic |
| Data Validation | Pydantic v2 |
| Configuration | pydantic-settings |
| Authentication | JWT, python-jose |
| Password Hashing | Passlib, bcrypt |
| Markdown | Markdown |
| HTML Sanitization | Bleach |
| Media Processing | Pillow, aiofiles |
| Rate Limiting | SlowAPI |
| HTTP Client | HTTPX |
| Testing | Pytest, pytest-asyncio |
| Deployment | Docker, Uvicorn |

---

## Repository Structure

The project follows a modular FastAPI architecture, separating API endpoints, database models, validation schemas, core configuration, and automated tests.

```text

virsing-portfolio-api/
│
├── alembic/
│   ├── versions/
│   ├── env.py
│   └── README
│
├── app/
│   │
│   ├── api/
│   │   ├── v1/
│   │   │   ├── endpoints/
│   │   │   │   ├── auth.py
│   │   │   │   ├── contact.py
│   │   │   │   ├── profile.py
│   │   │   │   ├── projects.py
│   │   │   │   ├── posts.py
│   │   │   │   └── resume.py
│   │   │   │
│   │   │   └── router.py
│   │   │
│   │   └── deps.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── security.py
│   │   ├── exceptions.py
│   │   └── logging.py
│   │
│   ├── models/
│   │   ├── user.py
│   │   ├── profile.py
│   │   ├── project.py
│   │   ├── experience.py
│   │   ├── education.py
│   │   ├── skill.py
│   │   ├── post.py
│   │   └── message.py
│   │
│   ├── schemas/
│   │   ├── auth.py
│   │   ├── user.py
│   │   ├── profile.py
│   │   ├── project.py
│   │   ├── experience.py
│   │   ├── education.py
│   │   ├── skill.py
│   │   ├── post.py
│   │   ├── message.py
│   │   └── common.py
│   │
│   ├── repositories/
│   │   ├── base.py
│   │   ├── user_repository.py
│   │   ├── profile_repository.py
│   │   ├── project_repository.py
│   │   ├── experience_repository.py
│   │   ├── education_repository.py
│   │   ├── skill_repository.py
│   │   ├── post_repository.py
│   │   └── message_repository.py
│   │
│   ├── services/
│   │   ├── auth_service.py
│   │   ├── profile_service.py
│   │   ├── project_service.py
│   │   ├── experience_service.py
│   │   ├── education_service.py
│   │   ├── skill_service.py
│   │   ├── post_service.py
│   │   ├── contact_service.py
│   │   └── resume_service.py
│   │
│   ├── utils/
│   │   ├── sanitization.py
│   │   ├── file_handler.py
│   │   └── pagination.py
│   │
│   └── main.py
│
├── scripts/
│   ├── seed.py
│   └── create_admin.py
│
├── tests/
│   ├── conftest.py
│   ├── api/
│   │   ├── test_auth.py
│   │   ├── test_contact.py
│   │   └── test_projects.py
│   ├── services/
│   ├── repositories/
│   └── test_health.py
│
├── uploads/
│
├── .env.example
├── .gitignore
├── alembic.ini
├── Dockerfile
├── pytest.ini
├── requirements.txt
└── README.md

```

### Directory Responsibilities

| Directory / File | Responsibility |
|---|---|
| `app/api/` | FastAPI route handlers and API dependencies |
| `app/core/` | Application configuration, database connection, and security utilities |
| `app/models/` | SQLAlchemy database models |
| `app/schemas/` | Pydantic request and response schemas |
| `app/main.py` | FastAPI application initialization and router registration |
| `alembic/` | Database migration environment and revision history |
| `scripts/` | Maintenance and utility scripts |
| `tests/` | Automated authentication and health tests |
| `uploads/` | Uploaded media and documents |
| `.env.example` | Environment configuration template |
| `alembic.ini` | Alembic migration configuration |
| `pytest.ini` | Pytest configuration |
| `requirements.txt` | Python dependencies |
| `seed.py` | Database initialization and seeding |
| `Dockerfile` | Docker image build instructions |

*The tree documents the currently identified project files. Update it when additional modules or files are added.*

---

## Getting Started

### Prerequisites

Make sure the following tools are installed:

- Python 3.11 or higher
- PostgreSQL 14+ (optional if using SQLite)
- Git
- pip
- Docker (optional)

### 1. Clone the Repository

```bash
git clone https://github.com/virsingdev/virsing-portfolio-api.git

cd virsing-portfolio-api
```

### 2. Create a Virtual Environment

**Windows (PowerShell)**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create your environment file:

```bash
cp .env.example .env
```

For Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Configure the required values in `.env`:

```env
APP_NAME=Virsing Portfolio API
DEBUG=false
SECRET_KEY=your-secure-secret-key
ACCESS_TOKEN_EXPIRE_MINUTES=30

DATABASE_URL=postgresql+asyncpg://postgres:password@localhost:5432/virsing_portfolio

# SQLite alternative for local development:
# DATABASE_URL=sqlite+aiosqlite:///./virsing_portfolio.db

UPLOAD_DIR=uploads
MAX_UPLOAD_SIZE=5242880
```

**Security:** Generate a strong, unique `SECRET_KEY` for every environment. Never commit `.env` files or production credentials to Git.

*Adjust environment variable names to match your actual application settings.*

### 5. Run Database Migrations

Initialize the database schema:

```bash
alembic upgrade head
```

### 6. Seed Initial Data

Run the database seeder:

```bash
python seed.py
```

The seeder initializes the administrator account and sample portfolio content. It should be safe to execute multiple times without creating duplicate records.

### 7. Start the Development Server

```bash
uvicorn app.main:app --reload
```

The API will be available at:

| Resource | URL |
|---|---|
| API | http://127.0.0.1:8000 |
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| OpenAPI JSON | http://127.0.0.1:8000/openapi.json |

---

## Testing

The project uses **pytest** and **pytest-asyncio** for automated testing.

### Run All Tests

```bash
python -m pytest -v
```

### Run Individual Test Modules

```bash
# Authentication tests
python -m pytest tests/test_auth.py -v

# Health and database readiness tests
python -m pytest tests/test_health.py -v
```

### Test Coverage

| Test Module | Coverage |
|---|---|
| `test_auth.py` | Login success, invalid credentials, inactive users, JWT validation, and superuser authorization |
| `test_health.py` | Health endpoint and database readiness, including database failure handling |

### Latest Test Results

The current automated test suite passes all **14 tests**:

| Test Module | Passed |
|---|---:|
| Authentication | 11 |
| Health | 3 |
| **Total** | **14** |

**Result:** 14 passed, 0 failed.

Some third-party dependencies currently emit deprecation warnings. These do not affect test execution.

---

## API Modules

The API is organized into dedicated modules for portfolio content and administration.

| Module | Purpose | Access |
|---|---|---|
| Authentication | Admin login and token management | Public / Protected |
| Profile | Personal and professional information | Public / Admin |
| Projects | Portfolio project listings | Public / Admin |
| Experience | Professional employment history | Public / Admin |
| Education | Academic background | Public / Admin |
| Skills | Technical skills and expertise | Public / Admin |
| Posts | Blog articles and technical content | Public / Admin |
| Resume | Resume and document management | Public / Admin |
| Contact | Public contact form and messages | Public / Admin |

*Actual endpoint paths and authorization requirements are defined by the application routers.*
