from __future__ import annotations

import pandas as pd


def base_weights(config: dict) -> dict[str, float]:
    weights = {name: float(params["base_weight"]) for name, params in config["sleeves"].items()}
    total = sum(weights.values())
    if total <= 0:
        raise ValueError("Base weights must sum to a positive value.")
    return {name: weight / total for name, weight in weights.items()}


def apply_risk_scale(weights: dict[str, float], risk_scale: float, cash_name: str = "cash") -> dict[str, float]:
    output = {}
    cash_weight = weights.get(cash_name, 0.0)

    for name, weight in weights.items():
        if name == cash_name:
            continue
        output[name] = weight * risk_scale
        cash_weight += weight * (1.0 - risk_scale)

    output[cash_name] = cash_weight
    total = sum(output.values())
    return {name: weight / total for name, weight in output.items()}


def apply_turnover_limit(current: dict[str, float], target: dict[str, float], max_turnover: float) -> dict[str, float]:
    names = sorted(set(current) | set(target))
    turnover = sum(abs(target.get(name, 0.0) - current.get(name, 0.0)) for name in names)

    if turnover <= max_turnover or turnover == 0:
        return target

    scale = max_turnover / turnover
    adjusted = {
        name: current.get(name, 0.0) + scale * (target.get(name, 0.0) - current.get(name, 0.0))
        for name in names
    }
    total = sum(adjusted.values())
    return {name: weight / total for name, weight in adjusted.items() if weight > 1e-12}


def portfolio_return(weights: dict[str, float], sleeve_returns: pd.Series) -> float:
    return float(sum(weights.get(name, 0.0) * float(sleeve_returns.get(name, 0.0)) for name in weights))
