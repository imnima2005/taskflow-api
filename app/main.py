from fastapi import FastAPI
from app.core.config import get_settings
from app.api.routers import auth, projects, users, workspaces, tasks

settings = get_settings()

app = FastAPI(
    title="TaskFlow API",
    version="0.1.0",
    description="RESTful API for project and task management."
)

app.include_router(auth.router, prefix="/api/v1")
app.include_router(users.router, prefix="/api/v1")
app.include_router(workspaces.router, prefix="/api/v1")
app.include_router(projects.router, prefix="/api/v1")
app.include_router(tasks.router, prefix="/api/v1")


@app.get("/health", tags=['Health'])
def health_check():
    return {
        "status": "ok",
        "environment": settings.environment
    }