from datetime import datetime
from uuid import UUID

from pydantic import BaseModel
from pydantic import ConfigDict

from app.enums.job_status import JobStatus


class JobCreate(BaseModel):
    """
    Request body used to submit a new AI job.
    """

    input_text: str
    idempotency_key: str | None = None


class JobResponse(BaseModel):
    """
    Response returned immediately after job creation.
    """

    id: UUID
    status: JobStatus

    model_config = ConfigDict(from_attributes=True)


class JobStatusResponse(BaseModel):
    """
    Full job status returned by the status endpoint.
    """

    id: UUID
    status: JobStatus
    input_text: str
    output_text: str | None
    error_message: str | None
    retry_count: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)