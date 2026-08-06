from app.workers.celery_app import celery_app


@celery_app.task(name="taskforge.health_check")
def health_check() -> str:
    """
    Simple Celery task used to verify
    worker configuration.
    """

    return "TaskForge-AI worker is running."