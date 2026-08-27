from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.core.database import get_db
from app.models.task import TaskPriority, TaskStatus
from app.models.user import User
from app.schemas.task import TaskCreate, TaskResponse, TaskUpdate
from app.services import task as task_service

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(
    task_in: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return task_service.create_task(db=db, task_in=task_in, user=current_user)


@router.get("/", response_model=list[TaskResponse])
def get_tasks(
    project_id: int = Query(..., description="شناسه پروژه"),
    status: TaskStatus | None = Query(None, description="فیلتر وضعیت تسک"),
    priority: TaskPriority | None = Query(None, description="فیلتر اولویت تسک"),
    search: str | None = Query(None, description="جستجو در عنوان تسک"),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return task_service.get_tasks_by_project(
        db=db,
        project_id=project_id,
        user=current_user,
        task_status=status,
        priority=priority,
        search=search,
        skip=skip,
        limit=limit,
    )


@router.get("/{task_id}", response_model=TaskResponse)
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return task_service.get_task_by_id(db=db, task_id=task_id, user=current_user)


@router.patch("/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task_in: TaskUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    task = task_service.get_task_by_id(db=db, task_id=task_id, user=current_user)
    return task_service.update_task(db=db, task=task, task_in=task_in)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    task = task_service.get_task_by_id(db=db, task_id=task_id, user=current_user)
    task_service.delete_task(db=db, task=task)
    return None
