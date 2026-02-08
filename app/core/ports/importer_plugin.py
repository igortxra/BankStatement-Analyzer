"""
Port: Importer plugin interface.

Plugins are responsible only for: file -> list of Transaction.
The core selects the appropriate plugin via supports().
"""
from abc import ABC, abstractmethod
from typing import Union
from uuid import UUID

from app.core.domain.transaction import Transaction

# File can be path (str) or file content (bytes)
FilePathOrContent = Union[str, bytes]


class ImporterPlugin(ABC):
    """Abstract base for bank statement import plugins."""

    @abstractmethod
    def supports(self, file: FilePathOrContent, filename: str = "") -> bool:
        """
        Return True if this plugin can parse the given file.

        Args:
            file: File path (str), or raw bytes of the file content.
            filename: Original filename (hint when file is bytes).

        Returns:
            True if this plugin supports the format.
        """
        ...

    @abstractmethod
    def parse(
        self,
        file: FilePathOrContent,
        filename: str = "",
        session_id: UUID | None = None,
    ) -> list[Transaction]:
        """
        Parse the file and return a list of transactions.

        Args:
            file: File path (str) or raw bytes of the file content.
            filename: Original filename (hint when file is bytes).
            session_id: Session to assign to all parsed transactions (required by caller).

        Returns:
            List of Transaction instances with session_id set.
        """
        ...
