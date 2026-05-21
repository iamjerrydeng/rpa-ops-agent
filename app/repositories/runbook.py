"""Repository for runbook data access."""

from sqlalchemy import or_, func

from app.db.models import Runbook
from app.repositories.base import BaseRepository
from app.schemas.runbook import RunbookFilter


class RunbookRepository(BaseRepository):

    def find(self, filters: RunbookFilter) -> list[Runbook]:
        """Search runbooks by category and/or keyword."""
        query = self._session.query(Runbook)

        if filters.category:
            query = query.filter(Runbook.category == filters.category)

        if filters.keyword:
            pattern = f"%{filters.keyword}%"
            query = query.filter(
                or_(
                    Runbook.title.ilike(pattern),
                    Runbook.content.ilike(pattern),
                )
            )

        return query.order_by(Runbook.title).all()
