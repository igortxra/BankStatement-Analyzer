"""
Transaction use cases: CRUD, update category/title, toggle ignored.
"""
from uuid import UUID

from app.core.domain.transaction import Transaction
from app.core.ports.transaction_repository import TransactionRepository


class TransactionService:
    def __init__(self, transaction_repository: TransactionRepository):
        self._repo = transaction_repository

    def get_by_id(self, transaction_id: UUID) -> Transaction | None:
        return self._repo.find_by_id(transaction_id)

    def find_by_session(self, session_id: UUID) -> list[Transaction]:
        return self._repo.find_by_session(session_id)

    def update_category(self, transaction_id: UUID, category_id: UUID | None) -> Transaction | None:
        t = self._repo.find_by_id(transaction_id)
        if not t:
            return None
        # dataclass is not frozen, so we can mutate
        t.category_id = category_id
        return self._repo.update(t)

    def update_title(self, transaction_id: UUID, title: str | None) -> Transaction | None:
        t = self._repo.find_by_id(transaction_id)
        if not t:
            return None
        t.title = title
        return self._repo.update(t)

    def toggle_ignored(self, transaction_id: UUID) -> Transaction | None:
        t = self._repo.find_by_id(transaction_id)
        if not t:
            return None
        t.ignored = not t.ignored
        return self._repo.update(t)

    def update(self, transaction: Transaction) -> Transaction | None:
        if self._repo.find_by_id(transaction.id) is None:
            return None
        return self._repo.update(transaction)
