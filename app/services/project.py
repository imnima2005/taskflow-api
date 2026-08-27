from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.project import Project
from app.models.user import User
from app.models.workspace import Workspace
from app.schemas.project import ProjectCreate, ProjectUpdate


def create_project(db: Session, project_in: ProjectCreate, user: User) -> Project:
    workspace = (
        db.query(Workspace)
        .filter(Workspace.id == project_in.workspace_id, Workspace.owner_id == user.id)
        .first()
    )
    if not workspace:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workspace not found or you don't have access to it",
        )

    project = Project(
        name=project_in.name,
        description=project_in.description,
        workspace_id=project_in.workspace_id,
    )
    db.add(project)
    db.commit()
    db.refresh(project)
    return project


def get_projects_by_workspace(
    db: Session,
    workspace_id: int,
    user: User,
    skip: int = 0,
    limit: int = 20,
) -> list[Project]:
    workspace = (
        db.query(Workspace)
        .filter(Workspace.id == workspace_id, Workspace.owner_id == user.id)
        .first()
    )
    if not workspace:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workspace not found or access denied",
        )

    return (
        db.query(Project)
        .filter(Project.workspace_id == workspace_id)
        .offset(skip)
        .limit(limit)
        .all()
    )


def get_project_by_id(db: Session, project_id: int, user: User) -> Project:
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
    return project


def update_project(db: Session, project: Project, project_in: ProjectUpdate) -> Project:
    update_data = project_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(project, key, value)

    db.add(project)
    db.commit()
    db.refresh(project)
    return project


def delete_project(db: Session, project: Project) -> None:
    db.delete(project)
    db.commit()
