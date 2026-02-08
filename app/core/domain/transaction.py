"""
Transaction domain entity.

Represents a single financial transaction from a bank statement.
"""
from dataclasses import dataclass
from datetime import date
from typing import Optional
from uuid import UUID, uuid4


@dataclass
class Transaction:
    """
    A financial transaction.

    Attributes:
        id: Unique identifier for the transaction
        date: Date when the transaction occurred
        amount: Transaction amount (always positive, type indicates direction)
        details: Description/details of the transaction
        type: "income" for money received, "expense" for money spent
        category_id: Optional category identifier
        ignored: Whether this transaction should be ignored in analysis
        title: Optional custom title/name for easier identification
        session_id: Identifier of the statement session this transaction belongs to
    """

    date: date
    amount: float
    details: str
    type: str  # "income" | "expense"
    session_id: UUID
    id: Optional[UUID] = None
    category_id: Optional[UUID] = None
    ignored: bool = False
    title: Optional[str] = None

    def __post_init__(self):
        """Validate transaction after initialization."""
        if self.id is None:
            self.id = uuid4()

        if self.type not in ("income", "expense"):
            raise ValueError(f"Transaction type must be 'income' or 'expense', got '{self.type}'")

        if self.amount < 0:
            raise ValueError(f"Transaction amount must be positive, got {self.amount}")

    @classmethod
    def from_amount(cls, date: date, amount: float, details: str, session_id: UUID, **kwargs) -> "Transaction":
        """
        Create a transaction with automatic type detection based on amount sign.

        Args:
            date: Transaction date
            amount: Transaction amount (positive for income, negative for expense)
            details: Transaction description
            session_id: Statement session identifier
            **kwargs: Additional fields (category_id, ignored, title, id)

        Returns:
            Transaction instance with type automatically set
        """
        transaction_type = "income" if amount >= 0 else "expense"
        absolute_amount = abs(amount)
        return cls(
            date=date,
            amount=absolute_amount,
            details=details,
            type=transaction_type,
            session_id=session_id,
            **kwargs
        )
