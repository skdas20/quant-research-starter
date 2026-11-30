import argparse
import json

from .backtest import backtest, moving_average_signal
from .data import load_csv
from .risk import historical_var, max_drawdown, sharpe


def main() -> None:
    parser = argparse.ArgumentParser(description="Run an educational daily-close backtest.")
    parser.add_argument("csv")
    parser.add_argument("--nse", action="store_true")
    parser.add_argument("--symbol")
    parser.add_argument("--window", type=int, default=10)
    parser.add_argument("--cost-bps", type=float, default=10)
    args = parser.parse_args()
    try:
        closes = load_csv(args.csv, nse=args.nse, symbol=args.symbol)
        result = backtest(closes, moving_average_signal(closes, args.window), cost_bps=args.cost_bps)
        print(json.dumps({
            "observations": len(closes),
            "total_return": result.equity[-1] - 1,
            "sharpe": sharpe(result.returns),
            "max_drawdown": max_drawdown(result.equity),
            "historical_var_95": historical_var(result.returns),
        }, indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
