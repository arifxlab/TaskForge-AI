from uuid import UUID

from app.ai.gemini import GeminiProvider
from app.db.session import AsyncSessionLocal
from app.enums.job_status import JobStatus
from app.repositories.job_repository import JobRepository


class JobService:
    """
    Service responsible for processing AI jobs.
    """

    @staticmethod
    async def process_job(job_id: UUID) -> None:
        async with AsyncSessionLocal() as session:
            repository = JobRepository(session)

            job = await repository.get_by_id(job_id)

            if job is None:
                return

            job.status = JobStatus.PROCESSING
            await repository.update(job)

            try:
                provider = GeminiProvider()

                response = await provider.generate(job.input_text)

                job.output_text = response.text
                job.status = JobStatus.SUCCESS
                job.error_message = None

            except Exception as exc:
                job.status = JobStatus.FAILED
                job.error_message = str(exc)

            await repository.update(job)