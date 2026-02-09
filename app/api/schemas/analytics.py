from datetime import date
from uuid import UUID

from pydantic import BaseModel


class CategoryPercentageItem(BaseModel):
    category_id: UUID | None
    percentage: float


class DailyExpenseItem(BaseModel):
    date: date
    amount: float


class IncomeVsExpenseResponse(BaseModel):
    income: float
    expense: float
