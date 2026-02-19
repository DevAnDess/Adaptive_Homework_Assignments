from fastapi import FastAPI
from app.db.base import Base
from app.db.session import engine

# импортируем модели, чтобы они попали в metadata
from app.models.user import User
from app.models.task import Task
from app.models.learner_state import LearnerState
from app.models.submission import Submission
from app.api.routes import auth, tasks, submissions, progress, teacher
app = FastAPI(title="Adaptive Homework API")

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

@app.get("/health")
def health():
    return {"status": "ok"}
from app.api.routes import auth

app.include_router(auth.router)
from app.api.routes import auth, tasks, submissions, progress

app.include_router(auth.router)
app.include_router(tasks.router)
app.include_router(submissions.router)
app.include_router(progress.router)
app.include_router(teacher.router)