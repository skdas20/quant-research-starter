# What does the simulation model?

Target exposures are 0 or 1. At date t, the row's target applies to the close-to-close return ending at t+1. A one-way fee reduces equity on an initial trade or position change. The simulation assumes a fill at the signal close, does not force a final liquidation, and has no intraday fills, slippage, taxes, dividends or financing. Supply an appropriately adjusted series when you need corporate actions reflected. Exchange closes may be unadjusted.

Sharpe annualizes the zero-risk-free mean divided by the sample standard deviation using 252 periods by default. An undefined Sharpe returns None. Drawdown is the largest positive decline from a prior equity peak. VaR is a one-period loss fraction using the nearest-rank empirical quantile, floored at zero. A small sample gives an unstable estimate.

Use chronological train and test periods for strategy comparison. The sample data is deterministic and fictional. It illustrates the mechanics and is not financial advice.

## Cash-only example

Run this from the project root with Python 3.11 or later. The closes are fictional
and vary, but every target in this example is zero (cash).

```python
from datetime import date

from quant_starter.backtest import backtest
from quant_starter.data import Close
from quant_starter.risk import historical_var, max_drawdown, sharpe

closes = [
    Close(date(2025, 1, 1), 100.0),
    Close(date(2025, 1, 2), 105.0),
    Close(date(2025, 1, 3), 98.0),
]
result = backtest(closes, [0, 0, 0], cost_bps=10)
print("Sharpe:", sharpe(result.returns))
print("95% historical VaR:", historical_var(result.returns))
print("Maximum drawdown:", max_drawdown(result.equity))
```

```text
Sharpe: None
95% historical VaR: 0.0
Maximum drawdown: 0.0
```

No trades occur, so the simulated fees are zero and the equity stays at 1.0.
With zero returns and zero volatility, Sharpe is undefined (`None`), not zero.
There are no losses or declines from a peak, so VaR and maximum drawdown are
both `0.0`.
