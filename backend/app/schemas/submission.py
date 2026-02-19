from pydantic import BaseModel
from typing import Optional


class SubmissionIn(BaseModel):
    task_id: int
    answer: str
    is_correct: bool


class SubmissionOut(BaseModel):
    submission_id: int
    new_skill_score: int
    delta: int


class SubmissionIn(BaseModel):
    task_id: int
    answer: str
    is_correct: Optional[bool] = None
