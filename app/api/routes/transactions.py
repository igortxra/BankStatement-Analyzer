"""Transaction CRUD and updates."""
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException

from app.api.dependencies import get_transaction_service
from app.api.schemas.transaction import (
    TransactionResponse,
    TransactionUpdateCategory,
    TransactionUpdateTitle,
)
from app.core.services import TransactionService

router = APIRouter()


@router.get("/session/{session_id}", response_model=list[TransactionResponse])
def list_transactions_by_session(
    session_id: UUID,
    service: TransactionService = Depends(get_transaction_service),
):
    """List all transactions for a statement session."""
    txs = service.find_by_session(session_id)
    return [TransactionResponse.model_validate(t) for t in txs]


@router.get("/{transaction_id}", response_model=TransactionResponse)
def get_transaction(
    transaction_id: UUID,
    service: TransactionService = Depends(get_transaction_service),
):
    t = service.get_by_id(transaction_id)
    if not t:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return TransactionResponse.model_validate(t)


@router.patch("/{transaction_id}/category", response_model=TransactionResponse)
def update_transaction_category(
    transaction_id: UUID,
    body: TransactionUpdateCategory,
    service: TransactionService = Depends(get_transaction_service),
):
    t = service.update_category(transaction_id, body.category_id)
    if not t:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return TransactionResponse.model_validate(t)


@router.patch("/{transaction_id}/title", response_model=TransactionResponse)
def update_transaction_title(
    transaction_id: UUID,
    body: TransactionUpdateTitle,
    service: TransactionService = Depends(get_transaction_service),
):
    t = service.update_title(transaction_id, body.title)
    if not t:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return TransactionResponse.model_validate(t)


@router.post("/{transaction_id}/toggle-ignored", response_model=TransactionResponse)
def toggle_transaction_ignored(
    transaction_id: UUID,
    service: TransactionService = Depends(get_transaction_service),
):
    t = service.toggle_ignored(transaction_id)
    if not t:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return TransactionResponse.model_validate(t)
