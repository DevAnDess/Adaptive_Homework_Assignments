from sqlalchemy import String, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base
from typing import Optional

class Task(Base):
    __tablename__ = "tasks"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    body: Mapped[str] = mapped_column(Text)
    difficulty: Mapped[int] = mapped_column(Integer)  # 1/2/3
    topic: Mapped[str] = mapped_column(String(100), default="general")
    answer_key: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
