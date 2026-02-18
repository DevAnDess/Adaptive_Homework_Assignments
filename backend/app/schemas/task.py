from pydantic import BaseModel

class TaskOut(BaseModel):
    id: int
    title: str
    body: str
    difficulty: int
    topic: str
