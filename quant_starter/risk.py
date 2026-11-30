"""Risk measures over equally spaced returns."""

from collections.abc import Sequence
from math import ceil, isfinite, sqrt
from statistics import mean, stdev


def sharpe(returns: Sequence[float], periods_per_year: int = 252) -> float | None:
    """Annualized sample Sharpe using a zero risk-free return."""
    if periods_per_year < 1 or any(not isfinite(r) for r in returns):
        raise ValueError("expected finite returns and positive annualization")
    volatility = stdev(returns) if len(returns) >= 2 else 0
    return sqrt(periods_per_year) * mean(returns) / volatility if volatility else None


def max_drawdown(equity: Sequence[float]) -> float:
    """Largest peak-to-trough loss, expressed as a positive fraction."""
    if not equity or any(not isfinite(v) or v <= 0 for v in equity):
        raise ValueError("expected finite, positive equity")
    peak = equity[0]
    loss = 0.0
    for point in equity:
        peak = max(peak, point)
        loss = max(loss, 1 - point / peak)
    return loss


def historical_var(returns: Sequence[float], confidence: float = 0.95) -> float:
    """Historical one-period loss quantile using the nearest rank."""
    if not returns or any(not isfinite(r) for r in returns) or not 0 < confidence < 1:
        raise ValueError("expected finite returns and confidence within (0, 1)")
    losses = sorted(-r for r in returns)
    return max(0.0, losses[ceil(confidence * len(losses)) - 1])
