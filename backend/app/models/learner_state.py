from sqlalchemy import Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base

class LearnerState(Base):
    __tablename__ = "learner_states"
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), primary_key=True)
    skill_score: Mapped[int] = mapped_column(Integer, default=50)
