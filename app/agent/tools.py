"""Tool definitions and dispatch registry for OpenAI function calling."""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass
from typing import Any, Callable

from sqlalchemy.orm import Session

from app.repositories import (
    BotRunRepository,
    IncidentRepository,
    VMStatusRepository,
    RunbookRepository,
    NotificationRepository,
)
from app.schemas import (
    BotRunFilter,
    IncidentCreate,
    VMStatusFilter,
    RunbookFilter,
    NotificationCreate,
)
from app.services import (
    BotRunService,
    IncidentService,
    VMStatusService,
    RunbookService,
    NotificationService,
)

logger = logging.getLogger("rpa_ops_agent")


# ── Tool definitions (OpenAI function calling schema) ────────────────────

TOOL_DEFINITIONS: list[dict[str, Any]] = [
    {
        "type": "function",
        "name": "query_bot_runs",
        "description": (
            "Query bot run history. Filter by status (Succeeded/Failed/Running/Queued), "
            "bot name (partial match), environment (Prod/NonProd/Dev), "
            "and lookback period in days."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "status": {"type": "string", "enum": ["Succeeded", "Failed", "Running", "Queued"]},
                "bot_name": {"type": "string", "description": "Bot name or partial match"},
                "environment": {"type": "string", "enum": ["Prod", "NonProd", "Dev"]},
                "days_back": {"type": "integer", "description": "Look back N days (default 7)", "default": 7},
            },
            "required": [],
        },
    },
    {
        "type": "function",
        "name": "create_incident",
        "description": (
            "Create a new incident ticket for a bot failure, VM issue, or other operational problem. "
            "Requires title, severity (P1-P4), and description."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "title": {"type": "string"},
                "severity": {"type": "string", "enum": ["P1", "P2", "P3", "P4"]},
                "description": {"type": "string"},
                "assigned_to": {"type": "string", "description": "Person or team to assign"},
                "related_bot_run_id": {"type": "integer", "description": "Link to a specific failed bot run"},
            },
            "required": ["title", "severity", "description"],
        },
    },
    {
        "type": "function",
        "name": "check_vm_status",
        "description": (
            "Check the health status of bot runner VMs. Filter by VM name, "
            "region (East/West), or status (Online/Offline/Maintenance). "
            "Returns CPU/memory usage, PAD version, and heartbeat freshness."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "vm_name": {"type": "string", "description": "VM name or partial match"},
                "region": {"type": "string", "enum": ["East", "West"]},
                "status": {"type": "string", "enum": ["Online", "Offline", "Maintenance"]},
            },
            "required": [],
        },
    },
    {
        "type": "function",
        "name": "get_runbook",
        "description": (
            "Search for a relevant SOP/runbook by category "
            "(Connectivity/PAD Upgrade/Bot Failure/VM Issue) and/or keyword."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "category": {"type": "string", "enum": ["Connectivity", "PAD Upgrade", "Bot Failure", "VM Issue"]},
                "keyword": {"type": "string", "description": "Keyword to search in title and content"},
            },
            "required": [],
        },
    },
    {
        "type": "function",
        "name": "send_notification",
        "description": (
            "Send a notification to a team or individual about an incident, "
            "status update, or maintenance window."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "recipient": {"type": "string", "description": "Team name or individual"},
                "subject": {"type": "string"},
                "message": {"type": "string"},
                "priority": {"type": "string", "enum": ["High", "Normal", "Low"], "default": "Normal"},
            },
            "required": ["recipient", "subject", "message"],
        },
    },
]


# ── Tool dispatch ────────────────────────────────────────────────────────

def _dispatch_query_bot_runs(session: Session, **kwargs: Any) -> dict:
    service = BotRunService(BotRunRepository(session))
    return service.query(BotRunFilter(**kwargs))


def _dispatch_create_incident(session: Session, **kwargs: Any) -> dict:
    service = IncidentService(IncidentRepository(session))
    return service.create(IncidentCreate(**kwargs))


def _dispatch_check_vm_status(session: Session, **kwargs: Any) -> dict:
    service = VMStatusService(VMStatusRepository(session))
    return service.check(VMStatusFilter(**kwargs))


def _dispatch_get_runbook(session: Session, **kwargs: Any) -> dict:
    service = RunbookService(RunbookRepository(session))
    return service.search(RunbookFilter(**kwargs))


def _dispatch_send_notification(session: Session, **kwargs: Any) -> dict:
    service = NotificationService(NotificationRepository(session))
    return service.send(NotificationCreate(**kwargs))


TOOL_DISPATCH: dict[str, Callable[..., dict]] = {
    "query_bot_runs": _dispatch_query_bot_runs,
    "create_incident": _dispatch_create_incident,
    "check_vm_status": _dispatch_check_vm_status,
    "get_runbook": _dispatch_get_runbook,
    "send_notification": _dispatch_send_notification,
}


def execute_tool(name: str, arguments: str, session: Session) -> str:
    """Parse arguments, dispatch to the correct service, return JSON string."""
    handler = TOOL_DISPATCH.get(name)
    if not handler:
        logger.error("Unknown tool requested: %s", name)
        return json.dumps({"error": f"Unknown tool: {name}"})

    try:
        kwargs = json.loads(arguments)
        result = handler(session=session, **kwargs)
        return json.dumps(result, default=str)
    except Exception as e:
        logger.exception("Tool execution failed: tool=%s", name)
        return json.dumps({"error": f"Tool '{name}' failed: {str(e)}"})
