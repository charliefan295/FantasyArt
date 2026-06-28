"""模板模型"""
import uuid
from datetime import datetime
from sqlalchemy import String, Boolean, DateTime, Text, JSON
from sqlalchemy.orm import Mapped, mapped_column
from app.db import Base


class Template(Base):
    __tablename__ = "templates"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    slug: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False, default="")
    category: Mapped[str] = mapped_column(String(50), nullable=False, index=True)

    # 提示词配置
    system_prompt: Mapped[str] = mapped_column(Text, nullable=False)
    negative_prompt: Mapped[str] = mapped_column(Text, nullable=False, default="")
    prompt_style_guide: Mapped[str] = mapped_column(Text, nullable=False, default="")

    # 生图参数
    model_provider: Mapped[str] = mapped_column(String(50), nullable=False, default="dalle")
    model_name: Mapped[str] = mapped_column(String(100), nullable=False, default="dall-e-3")
    default_params: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)
    aspect_ratio: Mapped[str] = mapped_column(String(10), nullable=False, default="1:1")
    locked_params: Mapped[list] = mapped_column(JSON, nullable=False, default=list)

    # UI
    preview_image_url: Mapped[str] = mapped_column(String(500), nullable=False, default="")
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
