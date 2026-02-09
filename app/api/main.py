"""
FastAPI application entry point.
"""
from fastapi import FastAPI

from app.api.routes import api

app = FastAPI(
    title="BankStatement Analyzer",
    description="Upload bank statements, classify expenses, and generate financial insights.",
    version="0.1.0",
)

app.include_router(api)


@app.get("/")
def root():
    return {"message": "BankStatement Analyzer", "status": "ok"}


def run():
    import uvicorn
    uvicorn.run("app.api.main:app", host="0.0.0.0", port=8000, reload=True)
