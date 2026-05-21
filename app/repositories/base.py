"""Base repository with shared database access logic."""

from sqlalchemy.orm import Session


class BaseRepository:
    """Base class providing a database session to all repositories."""

    def __init__(self, session: Session) -> None:
        self._session = session
