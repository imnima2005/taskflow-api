from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.user import User
from app.models.workspace import Workspace
from app.schemas.workspace import WorkspaceCreate, WorkspaceUpdate


def get_workspaces_by_user(db: Session, user: User, skip: int = 0, limit: int = 20) -> list[Workspace]:
    return (
        db.query(Workspace)
        .filter(Workspace.owner_id == user.id)
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_workspace_by_id(db: Session, workspace_id: int, user: User) -> Workspace:
    workspace = (
        db.query(Workspace)
        .filter(Workspace.id == workspace_id, Workspace.owner_id == user.id)
        .first()
    )
    if not workspace:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workspace not found or you don't have access to it",
        )
    return workspace


def create_workspace(db: Session, workspace_in: WorkspaceCreate, user: User) -> Workspace:
    workspace = Workspace(
        name=workspace_in.name,
        description=workspace_in.description,
        owner_id=user.id,
    )
    db.add(workspace)
    db.commit()
    db.refresh(workspace)
    return workspace


def update_workspace(
    db: Session,
    workspace: Workspace,
    workspace_in: WorkspaceUpdate,
) -> Workspace:
    update_data = workspace_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(workspace, key, value)

    db.add(workspace)
    db.commit()
    db.refresh(workspace)
    return workspace


def delete_workspace(db: Session, workspace: Workspace) -> None:
    db.delete(workspace)
    db.commit()
