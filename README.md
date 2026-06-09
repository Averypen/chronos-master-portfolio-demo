# Chronos Master Portfolio Demo

Chronos Master Portfolio Demo is a synthetic-data public demonstration of a master portfolio governor.

The project shows how multiple sleeves can be combined under a single portfolio-level risk controller. It is designed to demonstrate architecture, risk governance, reproducibility, and auditability rather than proprietary alpha.

## What This Repository Demonstrates

- Synthetic sleeve return generation
- Multi-sleeve target allocation
- Portfolio-level drawdown governor
- Volatility-aware risk scaling
- Cash spillover logic
- Turnover-aware sleeve rebalancing
- Reproducible run manifest
- Portfolio equity and risk report

## What Is Intentionally Excluded

- Proprietary production signals
- Private sleeve parameters
- Live platform configuration
- Real trading logs
- Paid vendor data
- Broker identifier information
- Private strategy performance records

## Architecture

```text
synthetic sleeves
      |
      v
sleeve signal state
      |
      v
target allocation
      |
      v
risk governor
      |
      v
turnover-aware portfolio transition
      |
      v
equity, risk report, manifest
```

## Quick Start

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
python examples/run_chronos_demo.py --config configs/sample_config.yaml
```

The example writes synthetic run output under `runs/`.
