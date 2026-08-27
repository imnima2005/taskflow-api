from pydantic import BaseModel, ConfigDict, Field


class WorkspaceBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=150, examples=["تیم بک‌اند"])
    description: str | None = Field(None, max_length=500, examples=["ورک‌اسپیس پروژه‌های سمت سرور"])


class WorkspaceCreate(WorkspaceBase):
    pass


class WorkspaceUpdate(BaseModel):
    name: str | None = Field(None, min_length=1, max_length=150)
    description: str | None = Field(None, max_length=500)


class WorkspaceResponse(WorkspaceBase):
    id: int
    owner_id: int

    model_config = ConfigDict(from_attributes=True)
