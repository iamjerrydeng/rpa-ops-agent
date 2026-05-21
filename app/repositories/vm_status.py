"""Repository for VM status data access."""

from app.db.models import VMStatus
from app.repositories.base import BaseRepository
from app.schemas.vm_status import VMStatusFilter


class VMStatusRepository(BaseRepository):

    def find(self, filters: VMStatusFilter) -> list[VMStatus]:
        """Query VMs with optional filters."""
        query = self._session.query(VMStatus)

        if filters.vm_name:
            query = query.filter(VMStatus.vm_name.ilike(f"%{filters.vm_name}%"))
        if filters.region:
            query = query.filter(VMStatus.region == filters.region)
        if filters.status:
            query = query.filter(VMStatus.status == filters.status)

        return query.order_by(VMStatus.vm_name).all()

    def get_by_name(self, vm_name: str) -> VMStatus | None:
        """Lookup a single VM by exact name."""
        return (
            self._session.query(VMStatus)
            .filter(VMStatus.vm_name == vm_name)
            .first()
        )
