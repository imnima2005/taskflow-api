from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class ProjectBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=150, examples=["طراحی API"])
    description: str | None = Field(None, max_length=500, examples=["طراحی اندپوینت‌های بک‌اند"])


class ProjectCreate(ProjectBase):
    workspace_id: int = Field(..., description="شناسه ورک‌اسپیسی که پروژه به آن تعلق دارد")


class ProjectUpdate(BaseModel):
    name: str | None = Field(None, min_length=1, max_length=150)
    description: str | None = Field(None, max_length=500)


class ProjectResponse(ProjectBase):
    id: int
    workspace_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
