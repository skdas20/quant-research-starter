import json
import math
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run_cli(*args):
    return subprocess.run(
        [sys.executable, "-m", "quant_starter", "examples/synthetic.csv", *args],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
        timeout=15,
    )


def test_synthetic_cli_returns_json():
    result = run_cli()
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    metrics = {"total_return", "sharpe", "max_drawdown", "historical_var_95"}
    assert set(report) == {"observations", *metrics}
    assert type(report["observations"]) is int
    assert report["observations"] == 120
    for key in metrics:
        assert type(report[key]) in (int, float), key
        assert math.isfinite(report[key]), key


def test_cli_rejects_window_below_two():
    result = run_cli("--window", "1")
    assert result.returncode == 2
    assert not result.stdout
    assert "window must be at least 2" in result.stderr
    assert "Traceback" not in result.stderr
