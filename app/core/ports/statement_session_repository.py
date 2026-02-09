"""
Port: Statement session repository interface.
"""
from abc import ABC, abstractmethod
from uuid import UUID

from app.core.domain.statement_session import StatementSession


class StatementSessionRepository(ABC):
    """Abstract repository for persisting and retrieving statement sessions."""

    @abstractmethod
    def save(self, session: StatementSession) -> StatementSession:
        """Persist a session. Returns the session with id set."""
        ...

    @abstractmethod
    def find_by_id(self, session_id: UUID) -> StatementSession | None:
        """Return the session with the given id, or None if not found."""
        ...

    @abstractmethod
    def find_all(self) -> list[StatementSession]:
        """Return all sessions."""
        ...

    @abstractmethod
    def delete(self, session_id: UUID) -> bool:
        """Remove the session. Returns True if it existed and was removed."""
        ...
