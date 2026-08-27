from fastapi import FastAPI

app = FastAPI(
    title="TaskFlow API",
    version="0.1.0",
    description="RESTful API for project and task management."
)

@app.get("/health", tags=['Health'])
def health_check():
    return {
        "status": "ok"
    }