"""DALL-E 生图适配器"""
import logging
import httpx
from app.config import settings
from app.adapters.image_gen.base import ImageGenAdapter, JobResult, JobStatus

logger = logging.getLogger(__name__)


class DalleAdapter(ImageGenAdapter):
    """DALL-E 3 API 适配器"""

    def __init__(self):
        self.api_key = settings.openai_api_key
        self.base_url = "https://api.openai.com/v1"
        self._job_results: dict[str, JobResult] = {}  # 内存存储任务状态

    async def generate(self, prompt: str, system_prompt: str = "",
                       negative_prompt: str = "", params: dict = None) -> JobResult:
        """调用 DALL-E 3 API 生图"""
        params = params or {}

        # 合并 system_prompt + prompt
        full_prompt = prompt
        if system_prompt:
            full_prompt = f"{system_prompt}. {prompt}"

        size = params.get("size", "1024x1024")
        quality = params.get("quality", "standard")

        import uuid
        job_id = str(uuid.uuid4())

        if not self.api_key:
            logger.warning("OPENAI_API_KEY 未配置，使用 Stub 模式")
            result = JobResult(
                job_id=job_id,
                status=JobStatus.FAILED,
                error="OPENAI_API_KEY not configured",
            )
            self._job_results[job_id] = result
            return result

        try:
            async with httpx.AsyncClient(timeout=120) as client:
                response = await client.post(
                    f"{self.base_url}/images/generations",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json",
                    },
                    json={
                        "model": params.get("model_name", "dall-e-3"),
                        "prompt": full_prompt,
                        "n": 1,
                        "size": size,
                        "quality": quality,
                    },
                )

                if response.status_code == 200:
                    data = response.json()
                    image_url = data["data"][0]["url"]
                    result = JobResult(
                        job_id=job_id,
                        status=JobStatus.COMPLETED,
                        image_url=image_url,
                        metadata={
                            "model": "dall-e-3",
                            "size": size,
                            "quality": quality,
                            "revised_prompt": data["data"][0].get("revised_prompt", ""),
                        },
                    )
                else:
                    logger.error(f"DALL-E API 错误: {response.status_code} {response.text}")
                    result = JobResult(
                        job_id=job_id,
                        status=JobStatus.FAILED,
                        error=f"API error: {response.text}",
                    )

        except Exception as e:
            logger.error(f"DALL-E 生图异常: {e}")
            result = JobResult(
                job_id=job_id,
                status=JobStatus.FAILED,
                error=str(e),
            )

        self._job_results[job_id] = result
        return result

    async def get_status(self, job_id: str) -> JobStatus:
        """查询任务状态（DALL-E 是同步的，直接返回结果）"""
        result = self._job_results.get(job_id)
        if result:
            return result.status
        return JobStatus.QUEUED
