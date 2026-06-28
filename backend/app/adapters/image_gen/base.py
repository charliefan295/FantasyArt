"""生图适配器抽象基类"""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class JobStatus(str, Enum):
    QUEUED = "queued"
    GENERATING = "generating"
    COMPLETED = "completed"
    FAILED = "failed"
    RETRYING = "retrying"
    DEAD = "dead"


@dataclass
class JobResult:
    job_id: str
    status: JobStatus
    image_url: Optional[str] = None
    metadata: dict = field(default_factory=dict)
    error: Optional[str] = None
    estimated_seconds: int = 30


class ImageGenAdapter(ABC):
    """生图适配器抽象基类"""

    @abstractmethod
    async def generate(self, prompt: str, system_prompt: str = "",
                       negative_prompt: str = "", params: dict = None) -> JobResult:
        """触发生图任务

        Args:
            prompt: 主提示词
            system_prompt: 系统提示词（前置约束）
            negative_prompt: 负向提示词
            params: 额外参数 (size, quality, seed 等)

        Returns:
            JobResult: 任务结果
        """
        ...

    @abstractmethod
    async def get_status(self, job_id: str) -> JobStatus:
        """查询任务状态"""
        ...
