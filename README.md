# TaskForge-AI

**Asynchronous LLM job processing with FastAPI, Celery, Redis and Gemini.**

LLM calls are slow and sometimes fail, which makes them a poor fit for a request/response cycle. TaskForge-AI accepts a prompt, returns a job ID straight away, and runs the model call in a background worker. The client polls for the result.

**Stack:** Python 3.11 · FastAPI · PostgreSQL 17 · SQLAlchemy 2 (async) · Alembic · Celery · Redis · Google Gemini · Docker Compose

## How it works

```mermaid
sequenceDiagram
    participant C as Client
    participant A as FastAPI
    participant D as PostgreSQL
    participant Q as Redis
    participant W as Celery worker
    participant G as Gemini
    C->>A: POST /jobs
    A->>D: Save job (PENDING)
    A->>Q: Queue job ID
    A-->>C: Job ID
    Q->>W: Deliver task
    W->>D: PROCESSING
    W->>G: Generate content
    G-->>W: Text or error
    W->>D: SUCCESS + output, or FAILED + error
    C->>A: GET /jobs/{id}
    A-->>C: Status and result
```

- **PostgreSQL is the source of truth.** Only the job ID goes through the queue; the prompt, status, output and error live in the database.
- **Failures are visible.** If the provider raises an error, the job becomes `FAILED` and keeps the message.
- **The provider sits behind an interface.** `BaseAIProvider` defines the contract and `GeminiProvider` implements it.

## API

| Method | Route | Purpose |
|---|---|---|
| `POST` | `/jobs` | Create a job |
| `GET` | `/jobs/{job_id}` | Get status, output or error; `404` if unknown |
| `GET` | `/health` | Health check |

```bash
curl -X POST http://127.0.0.1:8000/jobs \
  -H "Content-Type: application/json" \
  -d '{"input_text": "Explain the Repository Pattern."}'
```

A job moves through `PENDING`, `PROCESSING`, then `SUCCESS` or `FAILED`.

## Run it locally

You need Python 3.11+, Docker, and a [Gemini API key](https://aistudio.google.com/apikey).

```bash
git clone https://github.com/arifxlab/TaskForge-AI.git
cd TaskForge-AI

python -m venv .venv
source .venv/bin/activate          # Windows: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

cp .env.example .env               # then set GOOGLE_API_KEY
docker compose up -d
alembic upgrade head
uvicorn app.main:app --reload
```

In a second terminal, start the worker:

```bash
celery -A app.workers.celery_app worker --loglevel=info   # Windows: add --pool=solo
```

API docs are at <http://127.0.0.1:8000/docs>. All settings are listed in [.env.example](.env.example).

## Project layout

```text
app/
├── ai/             Provider interface and Gemini implementation
├── api/            HTTP routes
├── core/           Settings and JSON logging
├── models/         SQLAlchemy models
├── repositories/   Database access
├── services/       Job processing logic
└── workers/        Celery app and tasks
```

## Status

The full job flow works. These parts are not done yet:

- **No automated tests.** The `test_*.py` files in the root are manual scripts that call the live Gemini API.
- **No retries.** A failed job stays failed. The `retry_count` and `idempotency_key` columns exist but are unused.
- **No authentication or rate limiting**, so do not expose the API publicly.
- Raw provider errors are returned to the client in `error_message`.

December 2026 check in a Linux container: migration, API, queue and worker ran end to end, and an invalid API key correctly produced a `FAILED` job.

## More detail

[Architecture](docs/ARCHITECTURE.md) · [API screenshots](docs/API_SCREENSHOTS.md) · [Build log](docs/BUILD_LOG.md) · [Reflection](docs/REFLECTION.md)

## License

[MIT](LICENSE)
