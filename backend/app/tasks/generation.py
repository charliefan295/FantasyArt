"""Celery 生图异步任务"""
import logging
from celery import Celery
from app.config import settings

logger = logging.getLogger(__name__)

# Celery 应用
celery_app = Celery(
    "promptcanvas",
    broker=settings.redis_url,
    backend=settings.redis_url,
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    task_acks_late=True,
    worker_prefetch_multiplier=1,
)


@celery_app.task(bind=True, max_retries=3, default_retry_delay=10)
def generate_image_task(self, prompt: str, system_prompt: str = "",
                         provider: str = "stub", params: dict = None):
    """Celery 任务：异步生图"""
    import asyncio

    async def _run():
        from app.adapters.image_gen.dalle import DalleAdapter
        from app.adapters.image_gen.replicate_sd import ReplicateSDAdapter
        from app.adapters.image_gen.stub import StubAdapter

        if provider == "dalle":
            adapter = DalleAdapter()
        elif provider == "replicate_sd":
            adapter = ReplicateSDAdapter()
        else:
            adapter = StubAdapter()

        return await adapter.generate(prompt, system_prompt, params=params)

    try:
        result = asyncio.run(_run())
        return {
            "job_id": result.job_id,
            "status": result.status.value,
            "image_url": result.image_url,
            "metadata": result.metadata,
            "error": result.error,
        }
    except Exception as exc:
        logger.error(f"Celery 生图任务异常: {exc}")
        raise self.retry(exc=exc)
