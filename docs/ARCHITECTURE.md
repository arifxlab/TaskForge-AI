# TaskForge-AI Architecture Diagram

```mermaid
flowchart TD

A[Client]

A -->|POST /jobs| B[FastAPI]

B --> C[Job Service]

C --> D[Job Repository]

D --> E[(PostgreSQL)]

C --> F[Celery Queue]

F --> G[(Redis Broker)]

G --> H[Celery Worker]

H --> I[Gemini Provider]

I --> J[Google Gemini API]

J --> I

I --> H

H --> D

D --> E

A -->|GET /jobs/{job_id}| B

B --> D

D --> E

E --> B

B --> A
```

---

## Request Flow

1. The client submits a prompt using **POST /jobs**.
2. FastAPI validates the request.
3. A new job is stored in PostgreSQL with a `PENDING` status.
4. Celery queues the job through Redis.
5. A Celery worker retrieves the queued job.
6. The worker calls the Gemini Provider.
7. The provider sends the prompt to the Google Gemini API.
8. The AI-generated response is returned to the worker.
9. The worker updates the job in PostgreSQL with the generated output and marks it as `SUCCESS` or `FAILED`.
10. The client polls **GET /jobs/{job_id}** to retrieve the latest job status and response.

---

## Components

| Component | Responsibility |
|-----------|----------------|
| FastAPI | Exposes REST API endpoints |
| PostgreSQL | Stores AI jobs and results |
| SQLAlchemy | ORM and database access |
| Repository Layer | Encapsulates database operations |
| Service Layer | Handles business logic |
| Celery | Executes background jobs |
| Redis | Message broker and result backend |
| Gemini Provider | Interfaces with Google's Gemini API |
| Google Gemini API | Generates AI responses |