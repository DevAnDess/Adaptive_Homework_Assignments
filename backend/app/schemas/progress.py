from pydantic import BaseModel

class StudentProgressOut(BaseModel):
    user_id: int
    skill_score: int
    total_attempts: int
    correct_attempts: int
