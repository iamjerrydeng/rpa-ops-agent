"""Business logic for bot runs."""

import logging

from app.repositories.bot_run import BotRunRepository
from app.schemas.bot_run import BotRunFilter, BotRunOut

logger = logging.getLogger("rpa_ops_agent")


class BotRunService:

    def __init__(self, repo: BotRunRepository) -> None:
        self._repo = repo

    def query(self, filters: BotRunFilter) -> dict:
        """Query bot runs and return structured results with a summary."""
        rows = self._repo.find(filters)
        logger.info("Queried bot_runs: filters=%s count=%d", filters.model_dump(), len(rows))

        results = [
            BotRunOut(
                id=r.id,
                bot_name=r.bot_name,
                machine_name=r.machine_name,
                status=r.status,
                environment=r.environment,
                start_time=r.start_time.isoformat(),
                end_time=r.end_time.isoformat() if r.end_time else None,
                error_message=r.error_message,
            ).model_dump()
            for r in rows
        ]

        failed = [r for r in results if r["status"] == "Failed"]
        summary_parts = [f"{len(results)} bot run(s) found."]
        if failed:
            summary_parts.append(f"⚠️ {len(failed)} failure(s) detected.")
            # Detect recurring failures (same bot, 3+ failures)
            from collections import Counter
            fail_counts = Counter(r["bot_name"] for r in failed)
            recurring = {bot: cnt for bot, cnt in fail_counts.items() if cnt >= 3}
            if recurring:
                for bot, cnt in recurring.items():
                    summary_parts.append(f"🔁 {bot} has failed {cnt} times — recurring issue.")

        return {
            "count": len(results),
            "runs": results,
            "summary": " ".join(summary_parts),
        }
