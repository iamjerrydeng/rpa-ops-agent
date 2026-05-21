"""Pydantic schemas for runbooks."""

from pydantic import BaseModel


class RunbookFilter(BaseModel):
    category: str | None = None
    keyword: str | None = None


class RunbookOut(BaseModel):
    id: int
    title: str
    category: str
    content: str
    last_reviewed: str | None = None

    model_config = {"from_attributes": True}
