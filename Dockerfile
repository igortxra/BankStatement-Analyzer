FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim

WORKDIR /app

# Install dependencies with uv (no requirements.txt)
COPY pyproject.toml ./
RUN uv lock && uv sync --frozen --no-dev --no-install-project

# Copy application
COPY app/ app/

ENV PYTHONPATH=/app
ENV PYTHONUNBUFFERED=1

EXPOSE 8000

CMD ["uv", "run", "uvicorn", "app.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
