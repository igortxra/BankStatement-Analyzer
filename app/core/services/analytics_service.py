"""
Analytics use cases: category percentages, daily expenses, income vs expense.
"""
from collections import defaultdict
from datetime import date
from uuid import UUID

from app.core.ports.transaction_repository import TransactionRepository


class AnalyticsService:
    def __init__(self, transaction_repository: TransactionRepository):
        self._repo = transaction_repository

    def get_category_percentages(self, session_id: UUID) -> dict[UUID | None, float]:
        """
        For the session, return each category's share of total expenses (0..1).
        Uses category_id as key; None = uncategorized. Only non-ignored expenses.
        """
        txs = self._repo.find_by_session(session_id)
        expenses = [t for t in txs if t.type == "expense" and not t.ignored]
        total = sum(t.amount for t in expenses)
        if total == 0:
            return {}
        by_category: dict[UUID | None, float] = defaultdict(float)
        for t in expenses:
            by_category[t.category_id] += t.amount
        return {cat: amount / total for cat, amount in by_category.items()}

    def get_daily_expenses(self, session_id: UUID) -> list[tuple[date, float]]:
        """Total expense amount per day (non-ignored). Sorted by date."""
        txs = self._repo.find_by_session(session_id)
        by_day: dict[date, float] = defaultdict(float)
        for t in txs:
            if t.type == "expense" and not t.ignored:
                by_day[t.date] += t.amount
        return sorted(by_day.items())

    def get_income_vs_expense(self, session_id: UUID) -> dict[str, float]:
        """Total income and total expense for the session (non-ignored)."""
        txs = self._repo.find_by_session(session_id)
        income = sum(t.amount for t in txs if t.type == "income" and not t.ignored)
        expense = sum(t.amount for t in txs if t.type == "expense" and not t.ignored)
        return {"income": income, "expense": expense}
