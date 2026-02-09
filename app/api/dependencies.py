"""
Dependency injection: provide repositories and services to routes.
"""
from app.core.ports.category_repository import CategoryRepository
from app.core.ports.statement_session_repository import StatementSessionRepository
from app.core.ports.transaction_repository import TransactionRepository
from app.core.services import (
    AnalyticsService,
    CategoryService,
    ImportStatementService,
    StatementSessionService,
    TransactionService,
)
from app.infrastructure.persistence import (
    InMemoryCategoryRepository,
    InMemoryStatementSessionRepository,
    InMemoryTransactionRepository,
)
from app.infrastructure.plugins import get_plugin_by_id

# Singleton instances (in-memory; one per process)
_transaction_repo: TransactionRepository | None = None
_category_repo: CategoryRepository | None = None
_session_repo: StatementSessionRepository | None = None


def get_transaction_repository() -> TransactionRepository:
    global _transaction_repo
    if _transaction_repo is None:
        _transaction_repo = InMemoryTransactionRepository()
    return _transaction_repo


def get_category_repository() -> CategoryRepository:
    global _category_repo
    if _category_repo is None:
        _category_repo = InMemoryCategoryRepository()
    return _category_repo


def get_session_repository() -> StatementSessionRepository:
    global _session_repo
    if _session_repo is None:
        _session_repo = InMemoryStatementSessionRepository()
    return _session_repo


def get_import_statement_service() -> ImportStatementService:
    return ImportStatementService(
        get_transaction_repository(),
        get_session_repository(),
        get_plugin_by_id,
    )


def get_statement_session_service() -> StatementSessionService:
    return StatementSessionService(get_session_repository())


def get_transaction_service() -> TransactionService:
    return TransactionService(get_transaction_repository())


def get_category_service() -> CategoryService:
    return CategoryService(get_category_repository())


def get_analytics_service() -> AnalyticsService:
    return AnalyticsService(get_transaction_repository())
