# Quant Research Starter

![Demo comparing two backtests on fictional daily closes](docs/preview.png)

A Python starter for loading local market data, running daily-close backtests, and inspecting risk.

[Live demo](https://skdas20.github.io/quant-research-starter/) · [Backtest methodology](docs/methodology.md)

## How do I run my first backtest?

Clone the repo and run this from its root with Python 3.11 or newer:

```sh
python -m quant_starter examples/synthetic.csv
```

The example works offline with the standard library.

## Features

- CSV loaders for ISO dates and NSE India equity or index history exports.
- Single-asset, long-or-cash backtests with a configurable one-way transaction cost.
- Annualized Sharpe, maximum drawdown, and one-period historical VaR.
- [Two example notebooks](notebooks) and a pytest suite.

## How do I load NSE data?

Use a local [NSE historical export](https://www.nseindia.com/historical/security-wise-trades-data) you have permission to use. The adapter accepts Date and Close or Close Price, including day-month-name dates. Use a single symbol and series, or add `--symbol SYMBOL` for a file with a Symbol column.

```sh
python -m quant_starter path/to/history.csv --nse --window 10 --cost-bps 10
```

## FAQ

**How do I open the notebooks?** Install `pip install '.[notebooks]'` in a virtual environment, run `jupyter lab` from the root and open a notebook under `notebooks/`.

**Can this place trades?** The engine replays historical closes with a simplified fill model. It has no broker connection.

**How do I hide the demo credit?** Set `SHOW_CREDIT` to `False` in `examples/demo_config.py`. Please keep the credit if you can.

## Built with this template

- [Synthetic-data demo](https://skdas20.github.io/quant-research-starter/) runs the same backtest engine as the CLI.

Built a public research example? Open a PR with the link and a short description.

For education and research. **Not financial advice.**

[MIT](LICENSE)
