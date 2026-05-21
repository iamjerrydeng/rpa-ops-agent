"""Business logic for incidents."""

import logging

from app.repositories.incident import IncidentRepository
from app.schemas.incident import IncidentCreate, IncidentOut

logger = logging.getLogger("rpa_ops_agent")


class IncidentService:

    def __init__(self, repo: IncidentRepository) -> None:
        self._repo = repo

    def create(self, data: IncidentCreate) -> dict:
        """Create a new incident and return the result."""
        incident = self._repo.create(data)
        logger.info("Created incident id=%d severity=%s title=%s", incident.id, incident.severity, incident.title)

        return IncidentOut(
            id=incident.id,
            title=incident.title,
            severity=incident.severity,
            status=incident.status,
            assigned_to=incident.assigned_to,
            created_at=incident.created_at.isoformat(),
        ).model_dump()

    def list_open(self) -> dict:
        """List all open incidents."""
        rows = self._repo.find_open()
        results = [
            IncidentOut(
                id=r.id,
                title=r.title,
                severity=r.severity,
                status=r.status,
                assigned_to=r.assigned_to,
                created_at=r.created_at.isoformat(),
            ).model_dump()
            for r in rows
        ]
        return {"count": len(results), "incidents": results}
