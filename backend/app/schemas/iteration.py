"""迭代 Pydantic schemas"""
from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from enum import Enum


class ChangeType(str, Enum):
    CORRECTION = "correction"
    ADDITION = "addition"
    REMOVAL = "removal"
    INTENSIFY = "intensify"
    DIMINISH = "diminish"
    STYLE_SHIFT = "style_shift"
    COMPOSITION = "composition"


class ClassifiedChange(BaseModel):
    """单个修改子句的分类结果"""
    type: ChangeType
    target_element: str
    new_value: str
    confidence: float


class IntegrationResult(BaseModel):
    """提示词整合结果"""
    integrated_prompt: str
    changes: list[ClassifiedChange]


class IterationResponse(BaseModel):
    id: str
    session_id: str
    iteration_number: int
    user_input: str
    polished_prompt: Optional[str] = None
    integrated_prompt: Optional[str] = None
    changes: Optional[list[ClassifiedChange]] = None
    image_url: Optional[str] = None
    image_metadata: Optional[dict] = None
    user_feedback: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class IterationListResponse(BaseModel):
    iterations: list[IterationResponse]
    total: int
