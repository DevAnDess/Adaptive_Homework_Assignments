from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.task import Task
from app.models.learner_state import LearnerState
from app.schemas.task import TaskOut

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.get("/recommendation", response_model=TaskOut)
def recommendation(db: Session = Depends(get_db), user=Depends(get_current_user)):
    if user.role != "student":
        raise HTTPException(status_code=403, detail="Only students can get recommendations")

    state = db.query(LearnerState).filter(LearnerState.user_id == user.id).first()
    skill = state.skill_score if state else 50

    if skill < 40:
        diff = 1
    elif skill < 70:
        diff = 2
    else:
        diff = 3

    task = db.query(Task).filter(Task.difficulty == diff).first()
    if not task:
        raise HTTPException(status_code=404, detail="No tasks found for this difficulty")

    return TaskOut.model_validate(task, from_attributes=True)
