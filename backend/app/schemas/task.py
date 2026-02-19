from pydantic import BaseModel
from typing import Optional

class TaskOut(BaseModel):
    id: int
    title: str
    body: str
    difficulty: int
    topic: str

class TaskCreateIn(BaseModel):
    title: str
    body: str
    difficulty: int  # 1..3
    topic: str = "general"

class TaskCreateIn(BaseModel):
    title: str
    body: str
    difficulty: int
    topic: str = "general"
    answer_key: Optional[str] = None