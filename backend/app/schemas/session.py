"""会话 Pydantic schemas"""
from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from app.schemas.template import TemplateSummary


class SessionCreate(BaseModel):
    template_id: str


class SessionResponse(BaseModel):
    id: str
    template_id: str
    status: str
    template: Optional[TemplateSummary] = None
    created_at: datetime
    updated_at: datetime
    iteration_count: int = 0

    class Config:
        from_attributes = True


class SessionListResponse(BaseModel):
    sessions: list[SessionResponse]
    total: int
