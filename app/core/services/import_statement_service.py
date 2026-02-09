"""
Import statement use case: upload file + chosen plugin_id -> create session and persist transactions.
"""
from typing import Callable
from uuid import UUID

from app.core.domain.statement_session import StatementSession
from app.core.ports.statement_session_repository import StatementSessionRepository
from app.core.ports.transaction_repository import TransactionRepository


class ImportStatementService:
    """Import a bank statement file using the user-selected plugin."""

    def __init__(
        self,
        transaction_repository: TransactionRepository,
        session_repository: StatementSessionRepository,
        get_plugin_by_id: Callable[[str], object],
    ):
        self._transactions = transaction_repository
        self._sessions = session_repository
        self._get_plugin_by_id = get_plugin_by_id

    def import_file(
        self,
        file_content: bytes,
        filename: str,
        plugin_id: str,
    ) -> StatementSession:
        """
        Parse the file with the chosen importer and persist session + transactions.

        Args:
            file_content: Raw file bytes.
            filename: Original filename (e.g. for session display).
            plugin_id: User-selected importer id (e.g. 'nubank_csv').

        Returns:
            The created StatementSession.

        Raises:
            ValueError: If plugin_id is unknown or file cannot be parsed.
        """
        plugin = self._get_plugin_by_id(plugin_id)
        if not plugin:
            raise ValueError(f"Unknown importer: {plugin_id}")

        session = StatementSession(file_name=filename or "extrato.csv")
        self._sessions.save(session)
        assert session.id is not None

        transactions = plugin.parse(file_content, filename, session_id=session.id)
        for t in transactions:
            self._transactions.save(t)

        return session
