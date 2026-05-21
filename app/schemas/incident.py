"""Pydantic schemas for incidents."""

from pydantic import BaseModel, Field


class IncidentCreate(BaseModel):
    title: str = Field(..., min_length=5, max_length=400)
    severity: str = Field(..., pattern="^P[1-4]$")
    description: str = Field(..., min_length=10)
    assigned_to: str | None = None
    related_bot_run_id: int | None = None


class IncidentOut(BaseModel):
    id: int
    title: str
    severity: str
    status: str
    assigned_to: str
    created_at: str

    model_config = {"from_attributes": True}
