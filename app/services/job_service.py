from uuid import UUID

from app.enums.job_status import JobStatus
from app.models.job import Job
from app.repositories.job_repository import JobRepository
from app.schemas.job import JobCreate


class JobService:
    """
    Business logic for background jobs.
    """

    def __init__(self, repository: JobRepository):
        self.repository = repository

    async def create_job(self, request: JobCreate) -> Job:
        """
        Create a new background job.
        """

        job = Job(
            input_text=request.input_text,
            idempotency_key=request.idempotency_key,
            status=JobStatus.PENDING,
        )

        return await self.repository.create(job)

    async def get_job(self, job_id: UUID) -> Job | None:
        """
        Retrieve a job by ID.
        """

        return await self.repository.get_by_id(job_id)

    async def update_job(self, job: Job) -> Job:
        """
        Persist changes to an existing job.
        """

        return await self.repository.update(job)