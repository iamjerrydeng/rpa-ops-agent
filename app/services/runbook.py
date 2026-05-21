"""Business logic for runbooks."""

import logging

from app.repositories.runbook import RunbookRepository
from app.schemas.runbook import RunbookFilter, RunbookOut

logger = logging.getLogger("rpa_ops_agent")


class RunbookService:

    def __init__(self, repo: RunbookRepository) -> None:
        self._repo = repo

    def search(self, filters: RunbookFilter) -> dict:
        """Search runbooks and return matching results."""
        rows = self._repo.find(filters)
        logger.info("Searched runbooks: filters=%s count=%d", filters.model_dump(), len(rows))

        results = [
            RunbookOut(
                id=r.id,
                title=r.title,
                category=r.category,
                content=r.content,
                last_reviewed=r.last_reviewed.isoformat() if r.last_reviewed else None,
            ).model_dump()
            for r in rows
        ]

        if not results:
            return {"count": 0, "runbooks": [], "summary": "No runbooks found. Try a broader search."}

        return {
            "count": len(results),
            "runbooks": results,
            "summary": f"{len(results)} runbook(s) found: {', '.join(r['title'] for r in results)}",
        }
