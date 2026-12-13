from fastapi import FastAPI

app = FastAPI(
    title="Team DevOps Lab",
    description="A collaborative development practice project",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to Team DevOps Lab"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }