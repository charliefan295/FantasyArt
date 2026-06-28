"""创作会话模型"""
import uuid
from datetime import datetime
from sqlalchemy import String, DateTime, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db import Base


class Session(Base):
    __tablename__ = "sessions"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    template_id: Mapped[str] = mapped_column(String(36), ForeignKey("templates.id"), nullable=False)
    status: Mapped[str] = mapped_column(
        String(20), nullable=False, default="selecting",
        comment="selecting | drafting | generating | iterating | completed"
    )

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # 关系
    template = relationship("Template", lazy="selectin")
    iterations = relationship("Iteration", back_populates="session", lazy="selectin",
                              order_by="Iteration.iteration_number")
