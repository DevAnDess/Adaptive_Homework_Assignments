from fastapi import FastAPI

app = FastAPI(title="Adaptive Homework API")

@app.get("/")
def root():
    return {"message": "Backend is working"}

@app.get("/health")
def health():
    return {"status": "ok"}
