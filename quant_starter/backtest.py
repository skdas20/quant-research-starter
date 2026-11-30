"""Single-asset daily-close research model."""

from collections.abc import Sequence
from dataclasses import dataclass
from itertools import pairwise
from math import isfinite

from .data import Close


@dataclass(frozen=True)
class Result:
    equity: tuple[float, ...]
    returns: tuple[float, ...]


def moving_average_signal(closes: Sequence[Close], window: int) -> list[int]:
    """Use closes available at each date; stay in cash during warm-up."""
    if window < 2:
        raise ValueError("window must be at least 2")
    total = 0.0
    signals = []
    for index, close in enumerate(closes):
        total += close.price
        if index >= window:
            total -= closes[index - window].price
        signals.append(int(index + 1 >= window and close.price > total / window))
    return signals


def backtest(
    closes: Sequence[Close], signals: Sequence[int], *, cost_bps: float = 0
) -> Result:
    """Apply today's binary target to the next close-to-close return.

    Charge the one-way fee when exposure changes, including initial entry.
    The final signal has no following bar and does not trade.
    """
    if len(closes) != len(signals) or len(closes) < 2:
        raise ValueError("need matching prices and signals for at least two dates")
    if not isfinite(cost_bps) or not 0 <= cost_bps < 10_000:
        raise ValueError("cost_bps must be non-negative and below 10,000")
    if any(s not in (0, 1) for s in signals):
        raise ValueError("signals must be 0 (cash) or 1 (long)")
    if any(not isfinite(c.price) or c.price <= 0 for c in closes):
        raise ValueError("closes must be finite and positive")
    if any(a.day >= b.day for a, b in pairwise(closes)):
        raise ValueError("dates must be strictly increasing")

    equity = [1.0]
    returns = []
    prior_position = 0
    for previous, current, position in zip(closes, closes[1:], signals):
        fee = abs(position - prior_position) * cost_bps / 10_000
        gross = 1 + position * (current.price / previous.price - 1)
        net = (1 - fee) * gross
        returns.append(net - 1)
        equity.append(equity[-1] * net)
        prior_position = position
    return Result(tuple(equity), tuple(returns))
