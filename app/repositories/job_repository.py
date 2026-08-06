from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.job import Job


class JobRepository:
    """
    Repository responsible for database operations
    related to background jobs.
    """

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, job: Job) -> Job:
        """
        Persist a new job.
        """

        self.db.add(job)
        await self.db.commit()
        await self.db.refresh(job)
        return job

    async def get_by_id(self, job_id: UUID) -> Job | None:
        """
        Retrieve a job by its ID.
        """

        result = await self.db.execute(
            select(Job).where(Job.id == job_id)
        )

        return result.scalar_one_or_none()

    async def update(self, job: Job) -> Job:
        """
        Persist changes to an existing job.
        """

        await self.db.commit()
        await self.db.refresh(job)
        return job