from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.core.database import get_db
from app.models.user import User
from app.schemas.workspace import (
    WorkspaceCreate,
    WorkspaceResponse,
    WorkspaceUpdate,
)
from app.services import workspace as workspace_service

router = APIRouter(prefix="/workspaces", tags=["Workspaces"])


@router.post("/", response_model=WorkspaceResponse, status_code=status.HTTP_201_CREATED)
def create_new_workspace(
    workspace_in: WorkspaceCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return workspace_service.create_workspace(
        db=db,
        workspace_in=workspace_in,
        user=current_user,
    )


@router.get("/", response_model=list[WorkspaceResponse])
def read_workspaces(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return workspace_service.get_workspaces_by_user(
        db=db,
        user=current_user,
        skip=skip,
        limit=limit,
    )


@router.get("/{workspace_id}", response_model=WorkspaceResponse)
def read_workspace(
    workspace_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return workspace_service.get_workspace_by_id(
        db=db,
        workspace_id=workspace_id,
        user=current_user,
    )


@router.patch("/{workspace_id}", response_model=WorkspaceResponse)
def update_existing_workspace(
    workspace_id: int,
    workspace_in: WorkspaceUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    workspace = workspace_service.get_workspace_by_id(
        db=db,
        workspace_id=workspace_id,
        user=current_user,
    )
    return workspace_service.update_workspace(
        db=db,
        workspace=workspace,
        workspace_in=workspace_in,
    )


@router.delete("/{workspace_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_existing_workspace(
    workspace_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    workspace = workspace_service.get_workspace_by_id(
        db=db,
        workspace_id=workspace_id,
        user=current_user,
    )
    workspace_service.delete_workspace(db=db, workspace=workspace)
    return None
