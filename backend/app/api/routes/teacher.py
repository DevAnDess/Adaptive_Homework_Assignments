from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db, require_teacher
from app.models.task import Task
from app.schemas.task import TaskCreateIn, TaskOut

router = APIRouter(prefix="/teacher", tags=["teacher"])

@router.post("/tasks", response_model=TaskOut)
def create_task(data: TaskCreateIn, db: Session = Depends(get_db), teacher=Depends(require_teacher)):
    task = Task(
        title=data.title,
        body=data.body,
        difficulty=data.difficulty,
        topic=data.topic,
        answer_key=data.answer_key,
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return TaskOut.model_validate(task, from_attributes=True)

@router.get("/tasks", response_model=list[TaskOut])
def list_tasks(db: Session = Depends(get_db), teacher=Depends(require_teacher)):
    tasks = db.query(Task).order_by(Task.id.asc()).all()
    return [TaskOut.model_validate(t, from_attributes=True) for t in tasks]
