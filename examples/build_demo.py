"""Build a static comparison of two strategies on fictional data."""

from pathlib import Path
from shutil import copyfile

from demo_config import SHOW_CREDIT

from quant_starter.backtest import backtest, moving_average_signal
from quant_starter.data import load_csv
from quant_starter.risk import historical_var, max_drawdown, sharpe

ROOT = Path(__file__).resolve().parents[1]
prices = load_csv(ROOT / "examples/synthetic.csv")
signals = [("10-day moving average", moving_average_signal(prices, 10)),
           ("Buy and hold", [1] * len(prices))]
rows = []
for label, targets in signals:
    result = backtest(prices, targets, cost_bps=10)
    ratio = sharpe(result.returns)
    sharpe_text = f"{ratio:.2f}" if ratio is not None else "Unavailable"
    rows.append(f"""<tr><th scope="row">{label}</th>
      <td>{result.equity[-1] - 1:.2%}</td><td>{sharpe_text}</td>
      <td>{max_drawdown(result.equity):.2%}</td><td>{historical_var(result.returns):.2%}</td></tr>""")

credit = ""
if SHOW_CREDIT:
    credit = ('<p><a href="https://github.com/skdas20/quant-research-starter">'
              'Built with quant-research-starter by skdas20</a></p>')
output = ROOT / "out"
output.mkdir(exist_ok=True)
copyfile(ROOT / "llms.txt", output / "llms.txt")
(output / "index.html").write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Compare daily-close strategies on synthetic data.">
<title>Quant Research Starter | Demo</title>
<style>
* {{ box-sizing:border-box }}
body {{ margin:0; background:#102629; color:#eef8f3; font:1rem/1.6 system-ui,sans-serif }}
main {{ max-width:61rem; margin:auto; padding:clamp(2rem,8vw,6rem) 1.25rem }}
h1 {{ font:normal clamp(2.7rem,7vw,5.5rem)/1 Georgia,serif; margin:.5rem 0 1.2rem }}
h2 {{ font-size:1.5rem }} p {{ max-width:42rem }} a {{ color:#c2f7c8 }}
small {{ color:#c2f7c8; letter-spacing:.15em; font-size:.8rem; text-transform:uppercase }}
section {{ margin-top:2rem; border-top:1px solid #52706c }}
.table-wrap {{ overflow:auto; background:#1a3739; border-radius:.5rem }}
table {{ border-collapse:collapse; width:100%; text-align:left }}
th,td {{ padding:.75rem 1rem; border-bottom:1px solid #52706c }}
td {{ font-variant-numeric:tabular-nums; white-space:nowrap }}
footer {{ margin-top:2rem }}
</style></head><body><main>
<small>Quant Research Starter</small>
<h1>A daily-close backtest</h1>
<p>Compare a moving-average rule with buy and hold. Both strategies use the same fictional price
series and the same 10 basis point one-way cost.</p>
<p><a href="https://github.com/skdas20/quant-research-starter">Get the source and notebooks</a></p>
<section><h2>Results on {len(prices)} synthetic observations</h2>
<div class="table-wrap"><table aria-label="Comparison of backtest results">
<thead><tr><th scope="col">Strategy</th><th scope="col">Return</th>
<th scope="col">Sharpe</th><th scope="col">Max drawdown</th><th scope="col">Daily 95% VaR</th>
</tr></thead><tbody>{''.join(rows)}</tbody></table></div>
<p>Signals use the close available that day and affect the next close-to-close return. This
simplified model assumes execution at the signal close. Results use fictional data and do not
represent expected performance.</p>
</section><footer><p>For education and research. Not financial advice.</p>{credit}
</footer></main></body></html>""", encoding="utf-8")
