"""Stable Diffusion (Replicate) 生图适配器"""
import logging
import httpx
from app.config import settings
from app.adapters.image_gen.base import ImageGenAdapter, JobResult, JobStatus

logger = logging.getLogger(__name__)


class ReplicateSDAdapter(ImageGenAdapter):
    """Replicate Stable Diffusion 适配器"""

    def __init__(self):
        self.api_token = settings.replicate_api_token
        self.base_url = "https://api.replicate.com/v1"
        self._job_results: dict[str, JobResult] = {}

    async def generate(self, prompt: str, system_prompt: str = "",
                       negative_prompt: str = "", params: dict = None) -> JobResult:
        """通过 Replicate 调用 SD 生图（异步任务）"""
        params = params or {}
        import uuid
        job_id = str(uuid.uuid4())

        if not self.api_token:
            result = JobResult(
                job_id=job_id,
                status=JobStatus.FAILED,
                error="REPLICATE_API_TOKEN not configured",
            )
            self._job_results[job_id] = result
            return result

        full_prompt = f"{system_prompt}. {prompt}" if system_prompt else prompt

        try:
            async with httpx.AsyncClient(timeout=60) as client:
                # 创建预测
                response = await client.post(
                    f"{self.base_url}/predictions",
                    headers={
                        "Authorization": f"Bearer {self.api_token}",
                        "Content-Type": "application/json",
                    },
                    json={
                        "version": params.get("model_version", ""),
                        "input": {
                            "prompt": full_prompt,
                            "negative_prompt": negative_prompt or params.get("negative_prompt", ""),
                            "width": params.get("width", 1024),
                            "height": params.get("height", 1024),
                            "num_outputs": 1,
                        },
                    },
                )

                if response.status_code in (200, 201):
                    data = response.json()
                    replicate_id = data.get("id", job_id)
                    # 轮询获取结果
                    status_url = data.get("urls", {}).get("get", "")
                    result = JobResult(
                        job_id=replicate_id,
                        status=JobStatus.GENERATING,
                        estimated_seconds=30,
                    )
                else:
                    result = JobResult(
                        job_id=job_id,
                        status=JobStatus.FAILED,
                        error=f"Replicate API error: {response.text}",
                    )
        except Exception as e:
            logger.error(f"Replicate SD 生图异常: {e}")
            result = JobResult(
                job_id=job_id,
                status=JobStatus.FAILED,
                error=str(e),
            )

        self._job_results[job_id] = result
        return result

    async def get_status(self, job_id: str) -> JobStatus:
        result = self._job_results.get(job_id)
        if result:
            return result.status
        return JobStatus.QUEUED
