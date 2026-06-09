from chronos_demo.portfolio import apply_risk_scale, apply_turnover_limit, base_weights


def test_base_weights_sum_to_one():
    config = {"sleeves": {"a": {"base_weight": 2}, "cash": {"base_weight": 1}}}
    weights = base_weights(config)
    assert abs(sum(weights.values()) - 1.0) < 1e-12


def test_risk_scale_spills_to_cash():
    weights = {"risk": 0.8, "cash": 0.2}
    scaled = apply_risk_scale(weights, 0.5)
    assert abs(sum(scaled.values()) - 1.0) < 1e-12
    assert scaled["cash"] > weights["cash"]


def test_turnover_limit():
    current = {"a": 1.0}
    target = {"b": 1.0}
    adjusted = apply_turnover_limit(current, target, 0.2)
    turnover = sum(abs(adjusted.get(k, 0) - current.get(k, 0)) for k in set(current) | set(adjusted))
    assert turnover <= 0.2000001
