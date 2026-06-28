"""Stub 生图适配器（开发/测试用，不实际调用 API）"""
import logging
import uuid
import asyncio
from app.adapters.image_gen.base import ImageGenAdapter, JobResult, JobStatus

logger = logging.getLogger(__name__)


class StubAdapter(ImageGenAdapter):
    """Stub 适配器 - 返回占位图片，用于开发测试"""

    def __init__(self):
        self._job_results: dict[str, JobResult] = {}

    async def generate(self, prompt: str, system_prompt: str = "",
                       negative_prompt: str = "", params: dict = None) -> JobResult:
        """模拟生图，返回占位图片 URL"""
        job_id = str(uuid.uuid4())
        logger.info(f"[StubAdapter] 模拟生图: {prompt[:80]}...")

        # 模拟延迟
        await asyncio.sleep(1)

        # 返回占位图（使用 picsum 或 placeholder）
        size = (params or {}).get("size", "1024x1024")
        width, _, height = size.partition("x")
        image_url = f"https://picsum.photos/{width}/{height}?random={hash(prompt) % 1000}"

        result = JobResult(
            job_id=job_id,
            status=JobStatus.COMPLETED,
            image_url=image_url,
            metadata={
                "model": "stub",
                "size": size,
                "note": "Stub 适配器 - 开发测试用",
            },
        )
        self._job_results[job_id] = result
        return result

    async def get_status(self, job_id: str) -> JobStatus:
        result = self._job_results.get(job_id)
        if result:
            return result.status
        return JobStatus.QUEUED
