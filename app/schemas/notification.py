"""Pydantic schemas for notifications."""

from pydantic import BaseModel, Field


class NotificationCreate(BaseModel):
    recipient: str = Field(..., min_length=1)
    subject: str = Field(..., min_length=1, max_length=400)
    message: str = Field(..., min_length=1)
    priority: str = "Normal"


class NotificationOut(BaseModel):
    id: int
    recipient: str
    subject: str
    priority: str
    sent_at: str

    model_config = {"from_attributes": True}
