from pydantic import BaseModel, Field
from typing import Optional


class TaskCreate(BaseModel):
    """Schema for creating a new task. All incoming data is validated here
    before it ever touches business logic (the 'Gatekeeper Rule')."""
    title: str = Field(..., min_length=1, max_length=100, description="Task title")
    description: Optional[str] = Field(None, max_length=500, description="Optional details")
    completed: bool = Field(False, description="Whether the task is done")


class TaskUpdate(BaseModel):
    """Schema for updating an existing task. Fields are optional so callers
    can send partial updates."""
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    completed: Optional[bool] = None


class Task(BaseModel):
    """Schema returned to the client. Includes the server-assigned id."""
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
