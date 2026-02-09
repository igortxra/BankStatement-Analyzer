"""Analytics for a statement session."""
from uuid import UUID

from fastapi import APIRouter, Depends

from app.api.dependencies import get_analytics_service
from app.api.schemas.analytics import (
    CategoryPercentageItem,
    DailyExpenseItem,
    IncomeVsExpenseResponse,
)
from app.core.services import AnalyticsService

router = APIRouter()


@router.get("/{session_id}/category-percentages", response_model=list[CategoryPercentageItem])
def get_category_percentages(
    session_id: UUID,
    service: AnalyticsService = Depends(get_analytics_service),
):
    """Expense share per category (0..1). Uncategorized = category_id null."""
    d = service.get_category_percentages(session_id)
    return [CategoryPercentageItem(category_id=k, percentage=v) for k, v in d.items()]


@router.get("/{session_id}/daily-expenses", response_model=list[DailyExpenseItem])
def get_daily_expenses(
    session_id: UUID,
    service: AnalyticsService = Depends(get_analytics_service),
):
    """Total expenses per day (non-ignored), sorted by date."""
    items = service.get_daily_expenses(session_id)
    return [DailyExpenseItem(date=d, amount=a) for d, a in items]


@router.get("/{session_id}/income-vs-expense", response_model=IncomeVsExpenseResponse)
def get_income_vs_expense(
    session_id: UUID,
    service: AnalyticsService = Depends(get_analytics_service),
):
    """Total income and total expense for the session (non-ignored)."""
    return IncomeVsExpenseResponse.model_validate(service.get_income_vs_expense(session_id))
