# API Screenshots

This document lists the screenshots captured to demonstrate the functionality of TaskForge-AI.

---

## 1. Swagger UI

**File:**

```
swagger-home.png
```

Shows:

- FastAPI Swagger interface
- Available API endpoints
- Interactive documentation

---

## 2. Create Job Request

**File:**

```
create-job-request.png
```

Shows:

- POST `/jobs`
- Request body
- Execute button

Example request:

```json
{
  "input_text": "Explain the Repository Pattern in simple terms."
}
```

---

## 3. Create Job Response

**File:**

```
create-job-response.png
```

Shows:

- Generated Job ID
- Initial `PENDING` status
- Stored job information

---

## 4. Get Job Request

**File:**

```
get-job-request.png
```

Shows:

- GET `/jobs/{job_id}`
- Submitted Job ID

---

## 5. Successful Job Response

**File:**

```
get-job-success.png
```

Shows:

- Job status changed to `SUCCESS`
- AI-generated response
- Stored output retrieved from PostgreSQL

---

## 6. Celery Worker

**File:**

```
celery-worker.png
```

Shows:

- Worker startup
- Task received
- Gemini API request
- Job completed successfully

---

## 7. Docker Containers

**File:**

```
docker-containers.png
```

Shows running containers:

- PostgreSQL
- Redis

---

## 8. Database

**File:**

```
jobs-table.png
```

Shows:

- `jobs` table
- Stored records
- Job status
- Generated output

---

## Recommended Folder Structure

```
docs/
│
├── API_Screenshots.md
│
└── screenshots/
    ├── swagger-home.png
    ├── create-job-request.png
    ├── create-job-response.png
    ├── get-job-request.png
    ├── get-job-success.png
    ├── celery-worker.png
    ├── docker-containers.png
    └── jobs-table.png
```

---

## Verification

The screenshots demonstrate the complete workflow:

1. Client submits an AI request.
2. FastAPI creates a background job.
3. Celery processes the task asynchronously.
4. Gemini generates the response.
5. PostgreSQL stores the completed result.
6. Client retrieves the finished job successfully.