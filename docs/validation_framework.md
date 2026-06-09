# Validation Framework

The public demo validates:

- Weights sum to one.
- Cash weight remains non-negative.
- Risk scale stays within configured bounds.
- Output manifest exists.
- Daily equity curve is finite.
- Synthetic demo is reproducible for a fixed seed.

Future expansion can add OOS slices, regime stress tests, and cost-aware rebalancing reports.
