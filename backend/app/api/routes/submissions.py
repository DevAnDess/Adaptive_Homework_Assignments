from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.submission import Submission
from app.models.task import Task
from app.models.learner_state import LearnerState
from app.schemas.submission import SubmissionIn, SubmissionOut

router = APIRouter(prefix="/submissions", tags=["submissions"])

@router.post("/", response_model=SubmissionOut)
def submit(data: SubmissionIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    if user.role != "student":
        raise HTTPException(status_code=403, detail="Only students can submit")

    task = db.query(Task).filter(Task.id == data.task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    answer = (data.answer or "").strip()

    if task.answer_key is not None:
        is_correct = answer == task.answer_key.strip()
    else:
        if data.is_correct is None:
            raise HTTPException(status_code=400, detail="is_correct is required for tasks without answer_key")
        is_correct = data.is_correct

    base = 5 * task.difficulty
    delta = base if is_correct else -base

    state = db.query(LearnerState).filter(LearnerState.user_id == user.id).first()
    if not state:
        state = LearnerState(user_id=user.id, skill_score=50)
        db.add(state)

    new_score = max(0, min(100, state.skill_score + delta))
    state.skill_score = new_score

    sub = Submission(
        user_id=user.id,
        task_id=task.id,
        answer=answer,
        is_correct=is_correct,
        score_delta=delta
    )
    db.add(sub)
    db.commit()
    db.refresh(sub)

    return SubmissionOut(submission_id=sub.id, new_skill_score=new_score, delta=delta)
