# Runbook

## Install

```bash
python -m pip install -e ".[dev]"
```

## Test

```bash
python -m pytest -q
```

## Run Demo

```bash
python examples/run_chronos_demo.py --config configs/sample_config.yaml
```

## Expected Outputs

```text
runs/<run_id>/
  manifest.json
  daily_portfolio.csv
  sleeve_weights.csv
  performance_summary.json
```

## Public Boundary

Do not add real trading logs, real private parameters, paid market data, or live platform configuration to this repository.
