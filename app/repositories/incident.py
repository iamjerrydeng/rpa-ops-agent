"""Repository for incident data access."""

from app.db.models import Incident
from app.repositories.base import BaseRepository
from app.schemas.incident import IncidentCreate


class IncidentRepository(BaseRepository):

    def create(self, data: IncidentCreate) -> Incident:
        """Insert a new incident record."""
        incident = Incident(
            title=data.title,
            severity=data.severity,
            description=data.description,
            assigned_to=data.assigned_to or "CoE Team",
            related_bot_run_id=data.related_bot_run_id,
        )
        self._session.add(incident)
        self._session.commit()
        self._session.refresh(incident)
        return incident

    def find_open(self) -> list[Incident]:
        """Return all non-closed incidents ordered by severity."""
        return (
            self._session.query(Incident)
            .filter(Incident.status.notin_(["Closed", "Resolved"]))
            .order_by(Incident.severity, Incident.created_at)
            .all()
        )
