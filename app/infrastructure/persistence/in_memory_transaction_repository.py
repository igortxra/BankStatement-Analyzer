"""
In-memory implementation of TransactionRepository.

Data is lost when the process ends. Used for MVP and testing.
"""
from uuid import UUID

from app.core.domain.transaction import Transaction
from app.core.ports.transaction_repository import TransactionRepository


class InMemoryTransactionRepository(TransactionRepository):
    """Store transactions in a dict keyed by transaction id."""

    def __init__(self) -> None:
        self._store: dict[UUID, Transaction] = {}

    def save(self, transaction: Transaction) -> Transaction:
        if transaction.id is None:
            raise ValueError("Transaction must have an id to save")
        self._store[transaction.id] = transaction
        return transaction

    def find_by_id(self, transaction_id: UUID) -> Transaction | None:
        return self._store.get(transaction_id)

    def find_all(self) -> list[Transaction]:
        return list(self._store.values())

    def find_by_session(self, session_id: UUID) -> list[Transaction]:
        return [t for t in self._store.values() if t.session_id == session_id]

    def update(self, transaction: Transaction) -> Transaction:
        if transaction.id is None:
            raise ValueError("Transaction must have an id to update")
        if transaction.id not in self._store:
            raise KeyError(f"Transaction {transaction.id} not found")
        self._store[transaction.id] = transaction
        return transaction

    def delete(self, transaction_id: UUID) -> bool:
        if transaction_id in self._store:
            del self._store[transaction_id]
            return True
        return False
