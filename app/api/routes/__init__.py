from fastapi import APIRouter

from app.api.routes import analytics, categories, importers, statements, transactions

api = APIRouter(prefix="/api", tags=["api"])

api.include_router(importers.router, prefix="/importers", tags=["importers"])
api.include_router(statements.router, prefix="/statements", tags=["statements"])
api.include_router(transactions.router, prefix="/transactions", tags=["transactions"])
api.include_router(categories.router, prefix="/categories", tags=["categories"])
api.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
