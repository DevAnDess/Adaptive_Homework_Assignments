from app.db.session import SessionLocal
from app.models.task import Task

def run():
    db = SessionLocal()
    try:
        if db.query(Task).count() > 0:
            print("Tasks already exist")
            return

        db.add_all([
            Task(title="Easy #1", body="2+2=?", difficulty=1, topic="math", answer_key="4"),
            Task(title="Easy #2", body="3+1=?", difficulty=1, topic="math", answer_key="4"),
            Task(title="Medium #1", body="12/3 + 4 = ?", difficulty=2, topic="math", answer_key="8"),
            Task(title="Hard #1", body="Explain overfitting", difficulty=3, topic="ml", answer_key=None),
        ])
        db.commit()
        print("Seed done ✅")
    finally:
        db.close()

if __name__ == "__main__":
    run()
