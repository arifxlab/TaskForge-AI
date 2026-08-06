from enum import Enum


class JobStatus(str, Enum):
    """
    Represents the lifecycle of a background job.
    """

    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"