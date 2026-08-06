import asyncio
from uuid import UUID

from app.services.job_service import JobService
from app.workers.celery_app import celery_app


@celery_app.task(name="taskforge.health_check")
def health_check() -> str:
    """
    Simple Celery task used to verify worker configuration.
    """
    return "TaskForge-AI worker is running."


@celery_app.task(name="process_job")
def process_job(job_id: str) -> None:
    """
    Celery entrypoint for processing an AI job.
    """
    asyncio.run(process_job_async(job_id))


async def process_job_async(job_id: str) -> None:
    """
    Execute the asynchronous job processing logic.
    """
    await JobService.process_job(UUID(job_id))