from pydantic import BaseModel

class SubmissionIn(BaseModel):
    task_id: int
    answer: str
    is_correct: bool

class SubmissionOut(BaseModel):
    submission_id: int
    new_skill_score: int
    delta: int
