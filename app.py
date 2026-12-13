
from fastapi import FastAPI

app = FastAPI(
    title="Team DevOps Lab",
    description="A collaborative development practice project",
    version="1.0.0"
)

# Temporary in-memory task data
tasks = [
    {"id": 1, "title": "Learn Git", "completed": True},
    {"id": 2, "title": "Learn CI/CD", "completed": False},
    {"id": 3, "title": "Learn Docker", "completed": False}
]


@app.get("/")
def root():
    return {"message": "Welcome to Team DevOps Lab"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/tasks")
def get_tasks():
    return tasks
