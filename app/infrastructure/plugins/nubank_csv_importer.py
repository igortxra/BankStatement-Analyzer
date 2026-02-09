"""
Nubank CSV statement importer.

Formato oficial do extrato Nubank (CSV):
- Data: DD/MM/YYYY
- Valor: numérico com ponto decimal; positivo = entrada, negativo = saída (ex.: 2425, -1031.82, -109.99)
- Identificador: UUID da transação (ignorado; o sistema gera próprio id)
- Descrição: texto livre (ex.: "Transferência Recebida - CAIXA ECONOMICA FEDERAL")
"""
from datetime import datetime
from io import BytesIO
from uuid import UUID

import pandas as pd

from app.core.domain.transaction import Transaction
from app.core.ports.importer_plugin import FilePathOrContent, ImporterPlugin
from app.infrastructure.plugins.base_plugin import read_file_content


# Colunas do CSV Nubank (Data, Valor, Identificador, Descrição) + aliases comuns
DATE_ALIASES = ("data", "date", "data transação", "data transacao")
DETAILS_ALIASES = ("descrição", "descricao", "description", "detalhes", "histórico", "historico", "titulo")
AMOUNT_ALIASES = ("valor", "value", "amount", "valor (r$)", "valor (rs)")


def _find_column(columns: list[str], aliases: tuple[str, ...]) -> str | None:
    """Return first column name that matches any alias (case-insensitive)."""
    lower_map = {c.strip().lower(): c for c in columns if isinstance(c, str)}
    for alias in aliases:
        if alias.lower() in lower_map:
            return lower_map[alias.lower()]
    return None


def _parse_date(value: str) -> datetime:
    """Parse date from common Brazilian formats (DD/MM/YYYY, DD-MM-YYYY)."""
    value = str(value).strip()
    for fmt in ("%d/%m/%Y", "%d-%m-%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    raise ValueError(f"Cannot parse date: {value}")


def _parse_amount(raw: str | float) -> float:
    """
    Parse Valor column from Nubank CSV.
    Formato: ponto como decimal, sinal indica entrada/saída (ex.: 2425, -1031.82, -109.99).
    Aceita também vírgula como decimal para compatibilidade.
    """
    if isinstance(raw, (int, float)):
        return float(raw)
    s = str(raw).strip().replace("R$", "").replace(" ", "")
    # Nubank usa ponto decimal; se vier vírgula (ex. locale), normaliza
    if "," in s and "." not in s:
        s = s.replace(",", ".")
    elif "," in s and "." in s:  # 1.234,56 (BR)
        s = s.replace(".", "").replace(",", ".")
    return float(s)


class NubankCSVImporter(ImporterPlugin):
    """Importer for Nubank-style CSV extratos."""

    @property
    def plugin_id(self) -> str:
        return "nubank_csv"

    @property
    def display_name(self) -> str:
        return "Nubank (CSV)"

    def supports(self, file: FilePathOrContent, filename: str = "") -> bool:
        try:
            content = read_file_content(file, filename)
        except (FileNotFoundError, OSError):
            return False
        name = filename or (file if isinstance(file, str) else "")
        if not (name.lower().endswith(".csv") or (isinstance(file, bytes) and b"," in content[:500])):
            return False
        try:
            df = pd.read_csv(BytesIO(content), nrows=1, encoding="utf-8", sep=",", on_bad_lines="skip")
        except Exception:
            try:
                df = pd.read_csv(BytesIO(content), nrows=1, encoding="latin-1", sep=";", on_bad_lines="skip")
            except Exception:
                return False
        cols = list(df.columns)
        return (
            _find_column(cols, DATE_ALIASES) is not None
            and _find_column(cols, DETAILS_ALIASES) is not None
            and _find_column(cols, AMOUNT_ALIASES) is not None
        )

    def parse(
        self,
        file: FilePathOrContent,
        filename: str = "",
        session_id: UUID | None = None,
    ) -> list[Transaction]:
        if session_id is None:
            raise ValueError("session_id is required to parse transactions")
        content = read_file_content(file, filename)
        try:
            df = pd.read_csv(BytesIO(content), encoding="utf-8", sep=",", on_bad_lines="skip")
        except Exception:
            df = pd.read_csv(BytesIO(content), encoding="latin-1", sep=";", on_bad_lines="skip")
        df = df.dropna(how="all")
        cols = list(df.columns)
        date_col = _find_column(cols, DATE_ALIASES)
        details_col = _find_column(cols, DETAILS_ALIASES)
        amount_col = _find_column(cols, AMOUNT_ALIASES)
        if not (date_col and details_col and amount_col):
            return []

        out: list[Transaction] = []
        for _i, row in df.iterrows():
            try:
                raw_amount = row[amount_col]
                if pd.isna(raw_amount):
                    continue
                amount = _parse_amount(raw_amount)
                if amount == 0:
                    continue
                details = str(row[details_col]).strip() if pd.notna(row[details_col]) else ""
                dt = _parse_date(str(row[date_col]))
                out.append(
                    Transaction.from_amount(
                        date=dt.date(),
                        amount=amount,
                        details=details or "(sem descrição)",
                        session_id=session_id,
                    )
                )
            except (ValueError, TypeError):
                continue
        return out
