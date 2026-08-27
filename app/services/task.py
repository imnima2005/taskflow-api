from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.project import Project
from app.models.task import Task, TaskPriority, TaskStatus
from app.models.user import User
from app.models.workspace import Workspace
from app.schemas.task import TaskCreate, TaskUpdate


def create_task(db: Session, task_in: TaskCreate, user: User) -> Task:
    # بررسی دسترسی به پروژه از طریق مالکیت ورک‌اسپیس
    project = (
        db.query(Project)
        .join(Workspace, Project.workspace_id == Workspace.id)
        .filter(Project.id == task_in.project_id, Workspace.owner_id == user.id)
        .first()
    )
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found or you don't have access to it",
        )

    task_data = task_in.model_dump()
    task = Task(**task_data)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_tasks_by_project(
    db: Session,
    project_id: int,
    user: User,
    task_status: TaskStatus | None = None,
    priority: TaskPriority | None = None,
    search: str | None = None,
    skip: int = 0,
    limit: int = 20,
) -> list[Task]:
    # اعتبارسنجی دسترسی
    project = (
        db.query(Project)
        .join(Workspace, Project.workspace_id == Workspace.id)
        .filter(Project.id == project_id, Workspace.owner_id == user.id)
        .first()
    )
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found or access denied",
        )

    query = db.query(Task).filter(Task.project_id == project_id)

    if task_status:
        query = query.filter(Task.status == task_status)
    if priority:
        query = query.filter(Task.priority == priority)
    if search:
        query = query.filter(Task.title.ilike(f"%{search}%"))

    return query.offset(skip).limit(limit).all()


def get_task_by_id(db: Session, task_id: int, user: User) -> Task:
    task = (
        db.query(Task)
        .join(Project, Task.project_id == Project.id)
        .join(Workspace, Project.workspace_id == Workspace.id)
        .filter(Task.id == task_id, Workspace.owner_id == user.id)
        .first()
    )
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or access denied",
        )
    return task


def update_task(db: Session, task: Task, task_in: TaskUpdate) -> Task:
    update_data = task_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(task, key, value)

    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task: Task) -> None:
    db.delete(task)
    db.commit()
