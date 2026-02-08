"""
StatementSession domain entity.

Represents a session of bank statement analysis, grouping related transactions.
"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4


@dataclass
class StatementSession:
    """
    A bank statement analysis session.

    Groups transactions imported from a single bank statement file.
    Each upload creates a new session.

    Attributes:
        id: Unique identifier for the session
        name: Optional name/description for the session
        created_at: Timestamp when the session was created
        file_name: Original name of the uploaded file
    """

    file_name: str
    id: Optional[UUID] = None
    name: Optional[str] = None
    created_at: Optional[datetime] = None

    def __post_init__(self):
        """Initialize session with defaults."""
        if self.id is None:
            self.id = uuid4()

        if self.created_at is None:
            self.created_at = datetime.now()

        if not self.file_name or not self.file_name.strip():
            raise ValueError("File name cannot be empty")
