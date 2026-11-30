# What does the simulation model?

Target exposures are 0 or 1. At date t, the row's target applies to the close-to-close return ending at t+1. A one-way fee reduces equity on an initial trade or position change. The simulation assumes a fill at the signal close, does not force a final liquidation, and has no intraday fills, slippage, taxes, dividends or financing. Supply an appropriately adjusted series when you need corporate actions reflected. Exchange closes may be unadjusted.

Sharpe annualizes the zero-risk-free mean divided by the sample standard deviation using 252 periods by default. An undefined Sharpe returns None. Drawdown is the largest positive decline from a prior equity peak. VaR is a one-period loss fraction using the nearest-rank empirical quantile, floored at zero. A small sample gives an unstable estimate.

Use chronological train and test periods for strategy comparison. The sample data is deterministic and fictional. It illustrates the mechanics and is not financial advice.
