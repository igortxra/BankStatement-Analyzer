"""
Port: Transaction repository interface.

The application and services depend on this abstraction;
infrastructure provides the implementation.
"""
from abc import ABC, abstractmethod
from uuid import UUID

from app.core.domain.transaction import Transaction


class TransactionRepository(ABC):
    """Abstract repository for persisting and retrieving transactions."""

    @abstractmethod
    def save(self, transaction: Transaction) -> Transaction:
        """Persist a transaction. Returns the transaction with id set."""
        ...

    @abstractmethod
    def find_by_id(self, transaction_id: UUID) -> Transaction | None:
        """Return the transaction with the given id, or None if not found."""
        ...

    @abstractmethod
    def find_all(self) -> list[Transaction]:
        """Return all transactions."""
        ...

    @abstractmethod
    def find_by_session(self, session_id: UUID) -> list[Transaction]:
        """Return all transactions belonging to the given session."""
        ...

    @abstractmethod
    def update(self, transaction: Transaction) -> Transaction:
        """Update an existing transaction. Returns the updated transaction."""
        ...

    @abstractmethod
    def delete(self, transaction_id: UUID) -> bool:
        """Remove the transaction. Returns True if it existed and was removed."""
        ...
