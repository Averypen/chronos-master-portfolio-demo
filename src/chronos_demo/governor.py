from __future__ import annotations

import pandas as pd


def drawdown(current_equity: float, peak_equity: float) -> float:
    if peak_equity <= 0:
        return 0.0
    return current_equity / peak_equity - 1.0


def drawdown_scale(current_drawdown: float, soft_limit: float, hard_limit: float, min_scale: float) -> float:
    if current_drawdown > soft_limit:
        return 1.0
    if current_drawdown <= hard_limit:
        return min_scale

    span = soft_limit - hard_limit
    if span <= 0:
        return min_scale

    progress = (soft_limit - current_drawdown) / span
    return 1.0 - progress * (1.0 - min_scale)


def volatility_scale(recent_returns: pd.Series, volatility_target: float, min_scale: float, max_scale: float) -> float:
    if recent_returns.empty:
        return max_scale

    realized_vol = float(recent_returns.std() * (252.0 ** 0.5))
    if realized_vol <= 0:
        return max_scale

    scale = volatility_target / realized_vol
    return max(min_scale, min(max_scale, scale))


def combined_risk_scale(drawdown_component: float, volatility_component: float, min_scale: float, max_scale: float) -> float:
    scale = min(drawdown_component, volatility_component)
    return max(min_scale, min(max_scale, scale))
