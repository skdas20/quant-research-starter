"""Local CSV adapters for a single daily close series."""

import csv
from dataclasses import dataclass
from datetime import date, datetime
from math import isfinite
from pathlib import Path


@dataclass(frozen=True)
class Close:
    day: date
    price: float


def _nse_date(raw: str) -> date:
    for pattern in ("%d-%b-%Y", "%d-%m-%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(raw, pattern).date()
        except ValueError:
            continue
    raise ValueError(f"unsupported NSE date: {raw!r}")


def load_csv(
    path: str | Path, *, nse: bool = False, symbol: str | None = None
) -> list[Close]:
    """Read date/close CSV or a local NSE equity or index history export."""
    observations: dict[date, float] = {}
    instruments: set[tuple[str, str]] = set()
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        headers = {key.strip().casefold(): key for key in reader.fieldnames or []}
        close_key = headers.get("close price", headers.get("close")) if nse else headers.get("close")
        date_key = headers.get("date")
        symbol_key = headers.get("symbol")
        series_key = headers.get("series")
        if not date_key or not close_key:
            raise ValueError("CSV requires date and close columns (NSE Close Price is accepted)")
        if symbol is not None and not symbol_key:
            raise ValueError("symbol filtering requires a Symbol column")
        for row in reader:
            ticker = (row.get(symbol_key, "") or "").strip().upper() if symbol_key else ""
            if symbol is not None and ticker != symbol.strip().upper():
                continue
            series = (row.get(series_key, "") or "").strip().upper() if series_key else ""
            instruments.add((ticker, series))
            if len(instruments) > 1:
                raise ValueError("use a CSV containing a single symbol and series")
            raw_date = (row[date_key] or "").strip()
            raw_close = (row[close_key] or "").strip()
            if not raw_date:
                raise ValueError(f"missing date on line {reader.line_num}")
            if not raw_close:
                raise ValueError(f"missing close on line {reader.line_num}")
            try:
                day = _nse_date(raw_date) if nse else date.fromisoformat(raw_date)
            except ValueError as error:
                raise ValueError(f"invalid date on line {reader.line_num}") from error
            try:
                price = float(raw_close.replace(",", ""))
            except ValueError as error:
                raise ValueError(f"invalid close on line {reader.line_num}") from error
            if day in observations or not isfinite(price) or price <= 0:
                raise ValueError(f"duplicate date or invalid close on line {reader.line_num}")
            observations[day] = price
    if not observations:
        raise ValueError("CSV contains no matching observations")
    return [Close(day, observations[day]) for day in sorted(observations)]
