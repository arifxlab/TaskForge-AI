from celery import Celery

from app.core.config import settings

REDIS_BROKER_URL = settings.REDIS_URL
REDIS_RESULT_BACKEND = settings.REDIS_URL

celery_app = Celery(
    "taskforge_ai",
    broker=REDIS_BROKER_URL,
    backend=REDIS_RESULT_BACKEND,
    include=["app.workers.tasks"],   # <-- Add this
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
)