# BankStatement-Analyzer
A tool to upload bank statements and automatically analyze, classify expenses, and generate financial insights.

## Setup (uv)

Dependencies are managed with [uv](https://docs.astral.sh/uv/). No `requirements.txt` is used.

```bash
# Install uv if needed: https://docs.astral.sh/uv/getting-started/installation/
uv sync
uv run uvicorn app.api.main:app --reload
```

- `uv sync` installs dependencies from `pyproject.toml` (and creates/updates `uv.lock`).
- `uv run` runs the command in the project environment.
- For tests: `uv run pytest`
