"""Repository for bot run data access."""

from datetime import datetime, timedelta, timezone

from sqlalchemy import desc

from app.db.models import BotRun
from app.repositories.base import BaseRepository
from app.schemas.bot_run import BotRunFilter


class BotRunRepository(BaseRepository):

    def find(self, filters: BotRunFilter) -> list[BotRun]:
        """Query bot runs with optional filters."""
        query = self._session.query(BotRun)

        cutoff = datetime.now(timezone.utc) - timedelta(days=filters.days_back)
        query = query.filter(BotRun.start_time >= cutoff)

        if filters.status:
            query = query.filter(BotRun.status == filters.status)
        if filters.bot_name:
            query = query.filter(BotRun.bot_name.ilike(f"%{filters.bot_name}%"))
        if filters.environment:
            query = query.filter(BotRun.environment == filters.environment)

        return query.order_by(desc(BotRun.start_time)).limit(50).all()

    def get_by_id(self, run_id: int) -> BotRun | None:
        """Get a single bot run by ID."""
        return self._session.get(BotRun, run_id)
