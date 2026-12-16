from datetime import date

import pytest

from quant_starter.backtest import backtest, moving_average_signal
from quant_starter.data import Close, load_csv
from quant_starter.risk import historical_var, max_drawdown, sharpe


def test_signals_apply_only_to_the_next_return():
    prices = [Close(date(2025, 1, i), p) for i, p in enumerate([100, 150, 120, 120], 1)]
    signal = moving_average_signal(prices, 2)
    assert signal == [0, 1, 0, 0]
    result = backtest(prices, signal, cost_bps=100)
    assert result.returns == pytest.approx([0, 0.99 * 0.8 - 1, -0.01])


def test_nse_history_is_filtered_and_sorted(tmp_path):
    path = tmp_path / "history.csv"
    path.write_text('Symbol, Series, Date, Close Price\nABC,EQ,02-Jan-2025,"1,002"\n'
                    'DEF,EQ,01-Jan-2025,50\nABC,EQ,01-Jan-2025,1000\n')
    assert [p.price for p in load_csv(path, nse=True, symbol="abc")] == [1000, 1002]
    with pytest.raises(ValueError, match="single symbol"):
        load_csv(path, nse=True)


@pytest.mark.parametrize(
    ("row", "message"),
    [
        ("2025-01-02", "missing close"),
        ("2025-01-02,   ", "missing close"),
        (",105", "missing date"),
        ("   ,105", "missing date"),
        ("2025-01-02,abc", "invalid close"),
        ("not-a-date,105", "invalid date"),
    ],
)
def test_csv_reports_the_field_and_line_for_bad_rows(tmp_path, row, message):
    path = tmp_path / "prices.csv"
    path.write_text(f"date,close\n2025-01-01,100\n{row}\n")
    with pytest.raises(ValueError, match=f"^{message} on line 3$"):
        load_csv(path)


def test_risk_conventions():
    assert max_drawdown([1, 1.25, 1, 1.1]) == pytest.approx(0.2)
    assert historical_var([-0.2, -0.1, 0.05, 0.12], 0.75) == 0.1
    assert sharpe([0, 0]) is None
    assert sharpe([0.01, 0.03], periods_per_year=1) == pytest.approx(2**0.5)
