from sqlalchemy import Integer, ForeignKey, Boolean, Text
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base

class Submission(Base):
    __tablename__ = "submissions"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    task_id: Mapped[int] = mapped_column(ForeignKey("tasks.id"), index=True)
    answer: Mapped[str] = mapped_column(Text)
    is_correct: Mapped[bool] = mapped_column(Boolean, default=False)
    score_delta: Mapped[int] = mapped_column(Integer, default=0)
