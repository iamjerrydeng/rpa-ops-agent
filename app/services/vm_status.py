"""Business logic for VM status."""

import logging
from datetime import datetime, timezone

from app.config import get_settings
from app.repositories.vm_status import VMStatusRepository
from app.schemas.vm_status import VMStatusFilter, VMStatusOut

logger = logging.getLogger("rpa_ops_agent")


class VMStatusService:

    def __init__(self, repo: VMStatusRepository) -> None:
        self._repo = repo

    def check(self, filters: VMStatusFilter) -> dict:
        """Query VM status with health analysis."""
        rows = self._repo.find(filters)
        logger.info("Queried vm_status: filters=%s count=%d", filters.model_dump(), len(rows))

        if not rows:
            return {"count": 0, "vms": [], "summary": "No VMs found matching the given filters."}

        now = datetime.now(timezone.utc)
        stale_threshold = get_settings().heartbeat_stale_minutes
        vms: list[dict] = []
        offline_count = 0
        stale_count = 0

        for r in rows:
            is_stale = True
            if r.last_heartbeat:
                minutes_since = (now - r.last_heartbeat).total_seconds() / 60
                is_stale = minutes_since > stale_threshold

            if r.status == "Offline":
                offline_count += 1
            if is_stale:
                stale_count += 1

            vms.append(
                VMStatusOut(
                    vm_name=r.vm_name,
                    region=r.region,
                    status=r.status,
                    cpu_usage=float(r.cpu_usage) if r.cpu_usage is not None else None,
                    memory_usage=float(r.memory_usage) if r.memory_usage is not None else None,
                    pad_version=r.pad_version,
                    last_heartbeat=r.last_heartbeat.isoformat() if r.last_heartbeat else None,
                    is_stale_heartbeat=is_stale,
                ).model_dump()
            )

        summary_parts = [f"{len(vms)} VM(s) found."]
        if offline_count:
            summary_parts.append(f"⚠️ {offline_count} VM(s) are Offline.")
        if stale_count:
            summary_parts.append(f"⏰ {stale_count} VM(s) have stale heartbeats (>{stale_threshold} min).")
        if not offline_count and not stale_count:
            summary_parts.append("✅ All VMs are healthy.")

        return {"count": len(vms), "vms": vms, "summary": " ".join(summary_parts)}
