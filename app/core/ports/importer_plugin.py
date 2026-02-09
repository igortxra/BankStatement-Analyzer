"""
Port: Importer plugin interface.

Plugins are responsible only for: file -> list of Transaction.
The user selects which importer to use when uploading; the system does not auto-detect.
"""
from abc import ABC, abstractmethod
from typing import Union
from uuid import UUID

from app.core.domain.transaction import Transaction

# File can be path (str) or file content (bytes)
FilePathOrContent = Union[str, bytes]


class ImporterPlugin(ABC):
    """Abstract base for bank statement import plugins."""

    @property
    @abstractmethod
    def plugin_id(self) -> str:
        """Stable identifier for this importer (e.g. 'nubank_csv'). Used when user selects the importer."""
        ...

    @property
    @abstractmethod
    def display_name(self) -> str:
        """Human-readable name shown in the UI (e.g. 'Nubank (CSV)')."""
        ...

    def supports(self, file: FilePathOrContent, filename: str = "") -> bool:
        """
        Optional: return True if this plugin can parse the given file.
        Used for validation/hints only; selection is always by user choice.
        """
        return True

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
