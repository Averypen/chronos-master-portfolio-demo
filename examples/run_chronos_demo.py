from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
import yaml

from chronos_demo.data import generate_sleeve_returns
from chronos_demo.governor import combined_risk_scale, drawdown, drawdown_scale, volatility_scale
from chronos_demo.portfolio import apply_risk_scale, apply_turnover_limit, base_weights, portfolio_return
from chronos_demo.reporting import summarize, write_json


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    args = parser.parse_args()

    config_path = Path(args.config)
    config = yaml.safe_load(config_path.read_text(encoding="utf-8"))

    run_id = f"{config['run']['run_id_prefix']}_{pd.Timestamp.now(tz='UTC').strftime('%Y%m%dT%H%M%SZ')}"
    run_dir = Path("runs") / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    sleeve_returns = generate_sleeve_returns(config)
    base = base_weights(config)
    current_weights = base.copy()

    rebalance_dates = set(pd.date_range(config["run"]["start_date"], config["run"]["end_date"], freq=config["portfolio"]["rebalance_frequency"]))
    equity = float(config["run"]["initial_capital"])
    peak = equity

    daily_rows = []
    weight_rows = []
    portfolio_returns = []

    gov = config["governor"]

    for date, row in sleeve_returns.iterrows():
        if date in rebalance_dates or not portfolio_returns:
            current_dd = drawdown(equity, peak)
            dd_scale = drawdown_scale(
                current_drawdown=current_dd,
                soft_limit=float(gov["drawdown_soft_limit"]),
                hard_limit=float(gov["drawdown_hard_limit"]),
                min_scale=float(gov["min_risk_scale"]),
            )
            recent = pd.Series(portfolio_returns[-63:])
            vol_scale = volatility_scale(
                recent_returns=recent,
                volatility_target=float(gov["volatility_target"]),
                min_scale=float(gov["min_risk_scale"]),
                max_scale=float(gov["max_risk_scale"]),
            )
            risk_scale = combined_risk_scale(
                drawdown_component=dd_scale,
                volatility_component=vol_scale,
                min_scale=float(gov["min_risk_scale"]),
                max_scale=float(gov["max_risk_scale"]),
            )
            target = apply_risk_scale(base, risk_scale)
            current_weights = apply_turnover_limit(
                current=current_weights,
                target=target,
                max_turnover=float(gov["max_turnover_per_rebalance"]),
            )

            for sleeve, weight in current_weights.items():
                weight_rows.append({"date": str(date.date()), "sleeve": sleeve, "weight": weight, "risk_scale": risk_scale})

        ret = portfolio_return(current_weights, row)
        equity *= 1.0 + ret
        peak = max(peak, equity)
        portfolio_returns.append(ret)

        daily_rows.append(
            {
                "date": str(date.date()),
                "equity": equity,
                "daily_return": ret,
                "drawdown": drawdown(equity, peak),
            }
        )

    daily = pd.DataFrame(daily_rows)
    weights = pd.DataFrame(weight_rows)
    summary = summarize(daily)

    daily.to_csv(run_dir / "daily_portfolio.csv", index=False)
    weights.to_csv(run_dir / "sleeve_weights.csv", index=False)
    write_json(run_dir / "performance_summary.json", summary)
    write_json(
        run_dir / "manifest.json",
        {
            "run_id": run_id,
            "config_path": str(config_path),
            "synthetic_data": True,
            "private_parameters_excluded": True,
            "summary": summary,
        },
    )

    print("RUN_OK")
    print(f"run_id={run_id}")
    print(f"run_dir={run_dir}")
    print(summary)


if __name__ == "__main__":
    main()
