# Architecture

Chronos is presented as a master portfolio governor. The public version is intentionally synthetic and focuses on system architecture:

1. Generate synthetic sleeve returns.
2. Estimate recent portfolio risk.
3. Apply drawdown-aware scaling.
4. Apply volatility-aware scaling.
5. Spill unused risk budget into cash.
6. Record portfolio equity, weights, risk state, and manifest.

The design emphasizes portfolio-level governance rather than isolated strategy results.
