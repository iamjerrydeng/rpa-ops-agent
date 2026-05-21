"""Pydantic schemas for VM status."""

from pydantic import BaseModel


class VMStatusFilter(BaseModel):
    vm_name: str | None = None
    region: str | None = None
    status: str | None = None


class VMStatusOut(BaseModel):
    vm_name: str
    region: str
    status: str
    cpu_usage: float | None = None
    memory_usage: float | None = None
    pad_version: str | None = None
    last_heartbeat: str | None = None
    is_stale_heartbeat: bool = False

    model_config = {"from_attributes": True}
