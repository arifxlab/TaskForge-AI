from typing import Annotated

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from fastapi import status

from app.dependencies.services import get_job_service
from app.schemas.job import JobCreate
from app.schemas.job import JobResponse
from app.schemas.job import JobStatusResponse
from app.services.job_service import JobService

router = APIRouter(
    prefix="/jobs",
    tags=["Jobs"],
)


@router.post(
    "",
    response_model=JobResponse,
    status_code=status.HTTP_202_ACCEPTED,
)
async def create_job(
    request: JobCreate,
    service: Annotated[JobService, Depends(get_job_service)],
) -> JobResponse:
    """
    Submit a new background job.
    """

    job = await service.create_job(request)

    return JobResponse.model_validate(job)


@router.get(
    "/{job_id}",
    response_model=JobStatusResponse,
)
async def get_job(
    job_id: str,
    service: Annotated[JobService, Depends(get_job_service)],
) -> JobStatusResponse:
    """
    Retrieve job status.
    """

    job = await service.get_job(job_id)

    if job is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found.",
        )

    return JobStatusResponse.model_validate(job)