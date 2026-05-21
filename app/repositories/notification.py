"""Repository for notification data access."""

from app.db.models import Notification
from app.repositories.base import BaseRepository
from app.schemas.notification import NotificationCreate


class NotificationRepository(BaseRepository):

    def create(self, data: NotificationCreate) -> Notification:
        """Insert a new notification record."""
        notification = Notification(
            recipient=data.recipient,
            subject=data.subject,
            message=data.message,
            priority=data.priority,
        )
        self._session.add(notification)
        self._session.commit()
        self._session.refresh(notification)
        return notification
