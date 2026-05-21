"""Pydantic schemas for bot runs."""

from datetime import datetime
from pydantic import BaseModel, Field


class BotRunFilter(BaseModel):
    status: str | None = None
    bot_name: str | None = None
    environment: str | None = None
    days_back: int = Field(default=7, ge=1, le=90)


class BotRunOut(BaseModel):
    id: int
    bot_name: str
    machine_name: str
    status: str
    environment: str
    start_time: str
    end_time: str | None = None
    error_message: str | None = None

    model_config = {"from_attributes": True}
