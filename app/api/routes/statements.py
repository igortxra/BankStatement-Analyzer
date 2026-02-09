"""Statement sessions: list and upload."""
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, UploadFile, Form

from app.api.dependencies import get_import_statement_service, get_statement_session_service
from app.api.schemas.statement import StatementSessionResponse
from app.core.services import ImportStatementService, StatementSessionService

router = APIRouter()


@router.get("", response_model=list[StatementSessionResponse])
def list_sessions(
    service: StatementSessionService = Depends(get_statement_session_service),
):
    """List all statement sessions."""
    return [StatementSessionResponse.model_validate(s) for s in service.list_all()]


@router.get("/{session_id}", response_model=StatementSessionResponse)
def get_session(
    session_id: UUID,
    service: StatementSessionService = Depends(get_statement_session_service),
):
    s = service.get_by_id(session_id)
    if not s:
        raise HTTPException(status_code=404, detail="Session not found")
    return StatementSessionResponse.model_validate(s)


@router.post("/upload", response_model=StatementSessionResponse)
async def upload_statement(
    file: UploadFile,
    plugin_id: str = Form(..., description="User-selected importer id (e.g. nubank_csv)"),
    service: ImportStatementService = Depends(get_import_statement_service),
):
    """
    Upload a bank statement file. The user must select which importer to use (plugin_id).
    """
    content = await file.read()
    filename = file.filename or "extrato.csv"
    try:
        session = service.import_file(content, filename, plugin_id)
        return StatementSessionResponse.model_validate(session)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
