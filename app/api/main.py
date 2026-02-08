"""
FastAPI application entry point.
Full routes will be added in Etapa 7.
"""
from fastapi import FastAPI

app = FastAPI(
    title="BankStatement Analyzer",
    description="Upload bank statements, classify expenses, and generate financial insights.",
    version="0.1.0",
)


@app.get("/")
def root():
    return {"message": "BankStatement Analyzer", "status": "ok"}


def run():
    import uvicorn
    uvicorn.run("app.api.main:app", host="0.0.0.0", port=8000, reload=True)
