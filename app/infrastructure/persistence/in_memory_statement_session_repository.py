"""
In-memory implementation of StatementSessionRepository.
"""
from uuid import UUID

from app.core.domain.statement_session import StatementSession
from app.core.ports.statement_session_repository import StatementSessionRepository


class InMemoryStatementSessionRepository(StatementSessionRepository):
    def __init__(self) -> None:
        self._store: dict[UUID, StatementSession] = {}

    def save(self, session: StatementSession) -> StatementSession:
        if session.id is None:
            raise ValueError("Session must have an id to save")
        self._store[session.id] = session
        return session

    def find_by_id(self, session_id: UUID) -> StatementSession | None:
        return self._store.get(session_id)

    def find_all(self) -> list[StatementSession]:
        return list(self._store.values())

    def delete(self, session_id: UUID) -> bool:
        if session_id in self._store:
            del self._store[session_id]
            return True
        return False
