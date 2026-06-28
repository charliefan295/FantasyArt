"""模板 Pydantic schemas"""
from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class TemplateSummary(BaseModel):
    """模板卡片信息（列表展示用，不暴露 system_prompt）"""
    id: str
    slug: str
    name: str
    description: str
    category: str
    aspect_ratio: str
    preview_image_url: str
    model_provider: str
    model_name: str

    class Config:
        from_attributes = True


class TemplateDetail(BaseModel):
    """模板详情（创作页使用，不含 system_prompt，后端内部使用）"""
    id: str
    slug: str
    name: str
    description: str
    category: str
    aspect_ratio: str
    preview_image_url: str
    model_provider: str
    model_name: str
    default_params: dict
    locked_params: list[str]
    prompt_style_guide: str

    class Config:
        from_attributes = True


class TemplateListResponse(BaseModel):
    templates: list[TemplateSummary]
    total: int
