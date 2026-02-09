"""
Statement session use cases: list sessions, get by id, delete.
"""
from uuid import UUID

from app.core.domain.statement_session import StatementSession
from app.core.ports.statement_session_repository import StatementSessionRepository


class StatementSessionService:
    def __init__(self, session_repository: StatementSessionRepository):
        self._repo = session_repository

    def list_all(self) -> list[StatementSession]:
        return self._repo.find_all()

    def get_by_id(self, session_id: UUID) -> StatementSession | None:
        return self._repo.find_by_id(session_id)

    def delete(self, session_id: UUID) -> bool:
        return self._repo.delete(session_id)
