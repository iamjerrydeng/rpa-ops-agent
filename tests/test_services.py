"""Tests for service layer."""

from datetime import datetime, timezone

import pytest

from app.db.models import BotRun, VMStatus, Runbook
from app.repositories import BotRunRepository, VMStatusRepository, RunbookRepository
from app.schemas import BotRunFilter, VMStatusFilter, RunbookFilter
from app.services import BotRunService, VMStatusService, RunbookService


class TestBotRunService:

    def _seed_runs(self, session):
        """Insert test bot runs."""
        runs = [
            BotRun(
                bot_name="TestBot-A", machine_name="VM-Test-01",
                status="Failed", environment="Prod",
                start_time=datetime.now(timezone.utc),
                error_message="Connection timeout",
            ),
            BotRun(
                bot_name="TestBot-A", machine_name="VM-Test-01",
                status="Failed", environment="Prod",
                start_time=datetime.now(timezone.utc),
                error_message="Connection timeout",
            ),
            BotRun(
                bot_name="TestBot-A", machine_name="VM-Test-01",
                status="Failed", environment="Prod",
                start_time=datetime.now(timezone.utc),
                error_message="Connection timeout",
            ),
            BotRun(
                bot_name="TestBot-B", machine_name="VM-Test-02",
                status="Succeeded", environment="Prod",
                start_time=datetime.now(timezone.utc),
            ),
        ]
        session.add_all(runs)
        session.commit()

    def test_query_returns_correct_count(self, session):
        self._seed_runs(session)
        service = BotRunService(BotRunRepository(session))
        result = service.query(BotRunFilter(environment="Prod"))
        assert result["count"] == 4

    def test_query_filters_by_status(self, session):
        self._seed_runs(session)
        service = BotRunService(BotRunRepository(session))
        result = service.query(BotRunFilter(status="Failed"))
        assert result["count"] == 3
        assert all(r["status"] == "Failed" for r in result["runs"])

    def test_query_detects_recurring_failures(self, session):
        self._seed_runs(session)
        service = BotRunService(BotRunRepository(session))
        result = service.query(BotRunFilter(status="Failed"))
        assert "recurring" in result["summary"].lower()


class TestVMStatusService:

    def _seed_vms(self, session):
        vms = [
            VMStatus(
                vm_name="VM-Test-01", region="East", status="Online",
                cpu_usage=25.0, memory_usage=50.0, pad_version="2.65",
                last_heartbeat=datetime.now(timezone.utc),
            ),
            VMStatus(
                vm_name="VM-Test-02", region="West", status="Offline",
                cpu_usage=0.0, memory_usage=0.0, pad_version="2.60",
                last_heartbeat=None,
            ),
        ]
        session.add_all(vms)
        session.commit()

    def test_check_returns_all_vms(self, session):
        self._seed_vms(session)
        service = VMStatusService(VMStatusRepository(session))
        result = service.check(VMStatusFilter())
        assert result["count"] == 2

    def test_check_flags_offline(self, session):
        self._seed_vms(session)
        service = VMStatusService(VMStatusRepository(session))
        result = service.check(VMStatusFilter())
        assert "Offline" in result["summary"]


class TestRunbookService:

    def _seed_runbooks(self, session):
        runbooks = [
            Runbook(
                title="SQL Connectivity Guide",
                category="Connectivity",
                content="Step 1: Check DNS. Step 2: Test port 1433.",
                last_reviewed=datetime.now(timezone.utc),
            ),
            Runbook(
                title="PAD Upgrade Steps",
                category="PAD Upgrade",
                content="Step 1: Stop flows. Step 2: Run installer.",
                last_reviewed=datetime.now(timezone.utc),
            ),
        ]
        session.add_all(runbooks)
        session.commit()

    def test_search_by_category(self, session):
        self._seed_runbooks(session)
        service = RunbookService(RunbookRepository(session))
        result = service.search(RunbookFilter(category="Connectivity"))
        assert result["count"] == 1
        assert "SQL" in result["runbooks"][0]["title"]

    def test_search_by_keyword(self, session):
        self._seed_runbooks(session)
        service = RunbookService(RunbookRepository(session))
        result = service.search(RunbookFilter(keyword="installer"))
        assert result["count"] == 1
        assert "PAD" in result["runbooks"][0]["title"]

    def test_search_no_results(self, session):
        self._seed_runbooks(session)
        service = RunbookService(RunbookRepository(session))
        result = service.search(RunbookFilter(keyword="nonexistent"))
        assert result["count"] == 0
