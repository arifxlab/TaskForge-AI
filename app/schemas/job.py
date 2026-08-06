from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.enums.job_status import JobStatus


class JobCreate(BaseModel):
    """
    Request body for creating a new AI job.
    """

    input_text: str


class JobResponse(BaseModel):
    """
    Response returned for an AI job.
    """

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    status: JobStatus
    input_text: str
    output_text: str | None = None
    error_message: str | None = None
    retry_count: int
    idempotency_key: str | None = None
    created_at: datetime
    updated_at: datetime