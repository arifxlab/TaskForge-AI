# Submission Note

## Project

TaskForge-AI – Asynchronous AI Job Processing Backend

## Summary

TaskForge-AI is a production-oriented backend application built with FastAPI, PostgreSQL, Redis, Celery, and Google's Gemini API. The project demonstrates how long-running AI tasks can be processed asynchronously using a background worker while exposing a clean REST API for job submission and status retrieval.

## Key Features

- FastAPI REST API
- PostgreSQL persistence
- SQLAlchemy Async ORM
- Redis message broker
- Celery background workers
- Google Gemini AI integration
- Repository Pattern
- Service Layer architecture
- Asynchronous job processing
- OpenAPI / Swagger documentation

## Workflow

1. Client submits a prompt.
2. FastAPI creates a new job.
3. Job is stored in PostgreSQL.
4. Celery queues the task through Redis.
5. Worker processes the request.
6. Gemini generates the response.
7. Database is updated.
8. Client retrieves the completed result.

## Learning Outcomes

Through this project I gained practical experience with:

- Clean backend architecture
- Background task processing
- Asynchronous programming
- AI API integration
- Repository Pattern
- Service Layer Pattern
- Celery and Redis
- Production-style FastAPI development

Thank you for reviewing my submission.