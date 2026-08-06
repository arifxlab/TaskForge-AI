# TaskForge-AI

TaskForge-AI is an asynchronous AI job processing backend built with FastAPI, PostgreSQL, Redis, Celery, and Google's Gemini API.

Instead of waiting for AI responses during an HTTP request, clients submit a job which is processed asynchronously by a Celery worker. The client can later retrieve the generated result using the job ID.

This project demonstrates production-style backend architecture including clean layering, repository pattern, asynchronous processing, background workers, dependency injection, and database persistence.

---

# Features

- FastAPI REST API
- PostgreSQL database
- SQLAlchemy Async ORM
- Celery background workers
- Redis broker & result backend
- Google Gemini AI integration
- Repository Pattern
- Service Layer Architecture
- Async job processing
- Docker Compose support
- OpenAPI / Swagger documentation

---

# Tech Stack

| Layer | Technology |
|--------|------------|
| Language | Python 3.11 |
| API | FastAPI |
| ORM | SQLAlchemy 2.x Async |
| Database | PostgreSQL |
| Background Jobs | Celery |
| Broker | Redis |
| AI Provider | Google Gemini |
| Validation | Pydantic v2 |
| Migrations | Alembic |
| Containerization | Docker Compose |

---

# Project Structure

```
app/
├── ai/
├── api/
├── core/
├── db/
├── enums/
├── models/
├── repositories/
├── schemas/
├── services/
├── workers/
├── main.py
```

---

# Architecture

Client

↓

FastAPI API

↓

PostgreSQL (stores job)

↓

Celery Queue

↓

Redis Broker

↓

Celery Worker

↓

Gemini API

↓

Update Database

↓

Client retrieves completed result

---

# Running the Project

## Clone

```bash
git clone https://github.com/YOUR_USERNAME/TaskForge-AI.git

cd TaskForge-AI
```

## Install

```bash
python -m venv .venv

.venv\Scripts\activate

pip install -r requirements.txt
```

## Environment

Create

```
.env
```

Example

```env
APP_NAME=TaskForge-AI
APP_VERSION=0.1.0
DEBUG=True

POSTGRES_USER=taskforge
POSTGRES_PASSWORD=taskforge
POSTGRES_DB=taskforge

DATABASE_URL=postgresql+asyncpg://taskforge:taskforge@localhost:5432/taskforge

REDIS_URL=redis://localhost:6379/0

GOOGLE_API_KEY=YOUR_API_KEY
```

---

## Start Services

```bash
docker compose up -d
```

---

## Database Migration

```bash
alembic upgrade head
```

---

## Run FastAPI

```bash
uvicorn app.main:app --reload
```

---

## Start Celery

Windows

```bash
celery -A app.workers.celery_app worker --pool=solo --loglevel=info
```

Linux / macOS

```bash
celery -A app.workers.celery_app worker --loglevel=info
```

---

# API Endpoints

## Create Job

```
POST /jobs
```

Request

```json
{
  "input_text": "Explain the Repository Pattern."
}
```

Returns

- Job ID
- Status

---

## Get Job

```
GET /jobs/{job_id}
```

Returns

- Status
- AI Response
- Error Message (if any)

---

# Example Workflow

1. Client submits text
2. Job stored in PostgreSQL
3. Celery queues task
4. Worker processes request
5. Gemini generates response
6. Database updated
7. Client retrieves completed job

---

# Future Improvements

- Retry mechanism
- Idempotency support
- Multiple AI providers
- Authentication
- Rate limiting
- Monitoring
- Metrics
- Unit testing
- CI/CD pipeline

---

# License

MIT License