"""迭代记录模型"""
import uuid
from datetime import datetime
from sqlalchemy import String, DateTime, Text, ForeignKey, Integer, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db import Base


class Iteration(Base):
    __tablename__ = "iterations"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    session_id: Mapped[str] = mapped_column(String(36), ForeignKey("sessions.id"), nullable=False, index=True)
    iteration_number: Mapped[int] = mapped_column(Integer, nullable=False)

    # 用户输入
    user_input: Mapped[str] = mapped_column(Text, nullable=False)

    # 提示词处理
    polished_prompt: Mapped[str | None] = mapped_column(Text, nullable=True)    # 润色结果 (仅 iter 1)
    integrated_prompt: Mapped[str | None] = mapped_column(Text, nullable=True)  # 最终提交生图的提示词
    changes: Mapped[dict | None] = mapped_column(JSON, nullable=True)           # 修改分类结果 (iter 2+)

    # 生图结果
    image_url: Mapped[str | None] = mapped_column(String(1000), nullable=True)
    image_metadata: Mapped[dict | None] = mapped_column(JSON, nullable=True)

    # 反馈
    user_feedback: Mapped[str | None] = mapped_column(String(20), nullable=True)  # accepted | modified | null

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # 关系
    session = relationship("Session", back_populates="iterations")
