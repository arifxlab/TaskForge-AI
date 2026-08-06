from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies.database import get_db
from app.repositories.job_repository import JobRepository
from app.services.job_service import JobService


async def get_job_service(
    db: Annotated[AsyncSession, Depends(get_db)],
) -> JobService:
    """
    Build the JobService dependency.
    """

    repository = JobRepository(db)

    return JobService(repository)