from datetime import date
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class TransactionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    date: date
    amount: float
    details: str
    type: str
    session_id: UUID
    category_id: UUID | None
    ignored: bool
    title: str | None


class TransactionUpdateCategory(BaseModel):
    category_id: UUID | None


class TransactionUpdateTitle(BaseModel):
    title: str | None
