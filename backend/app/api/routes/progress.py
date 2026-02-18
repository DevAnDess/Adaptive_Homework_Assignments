from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.api.deps import get_db, get_current_user
from app.models.submission import Submission
from app.models.learner_state import LearnerState
from app.schemas.progress import StudentProgressOut

router = APIRouter(prefix="/progress", tags=["progress"])

@router.get("/me", response_model=StudentProgressOut)
def my_progress(db: Session = Depends(get_db), user=Depends(get_current_user)):
    if user.role != "student":
        raise HTTPException(status_code=403, detail="Only students")

    state = db.query(LearnerState).filter(LearnerState.user_id == user.id).first()
    skill = state.skill_score if state else 50

    total = db.query(func.count(Submission.id)).filter(Submission.user_id == user.id).scalar() or 0
    correct = db.query(func.count(Submission.id)).filter(
        Submission.user_id == user.id,
        Submission.is_correct == True
    ).scalar() or 0

    return StudentProgressOut(
        user_id=user.id,
        skill_score=skill,
        total_attempts=total,
        correct_attempts=correct
    )

@router.get("/student/{student_id}", response_model=StudentProgressOut)
def student_progress(student_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    if user.role != "teacher":
        raise HTTPException(status_code=403, detail="Only teachers")

    state = db.query(LearnerState).filter(LearnerState.user_id == student_id).first()
    skill = state.skill_score if state else 50

    total = db.query(func.count(Submission.id)).filter(Submission.user_id == student_id).scalar() or 0
    correct = db.query(func.count(Submission.id)).filter(
        Submission.user_id == student_id,
        Submission.is_correct == True
    ).scalar() or 0

    return StudentProgressOut(
        user_id=student_id,
        skill_score=skill,
        total_attempts=total,
        correct_attempts=correct
    )
