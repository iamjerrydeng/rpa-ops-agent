"""Business logic for notifications."""

import logging

from app.repositories.notification import NotificationRepository
from app.schemas.notification import NotificationCreate, NotificationOut

logger = logging.getLogger("rpa_ops_agent")


class NotificationService:

    def __init__(self, repo: NotificationRepository) -> None:
        self._repo = repo

    def send(self, data: NotificationCreate) -> dict:
        """Record and 'send' a notification."""
        notification = self._repo.create(data)
        logger.info(
            "Notification sent id=%d to=%s subject=%s priority=%s",
            notification.id, notification.recipient, notification.subject, notification.priority,
        )

        return NotificationOut(
            id=notification.id,
            recipient=notification.recipient,
            subject=notification.subject,
            priority=notification.priority,
            sent_at=notification.sent_at.isoformat(),
        ).model_dump()
