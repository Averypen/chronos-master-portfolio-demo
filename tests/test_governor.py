from chronos_demo.governor import combined_risk_scale, drawdown_scale


def test_drawdown_scale_bounds():
    assert drawdown_scale(-0.01, -0.10, -0.18, 0.35) == 1.0
    assert drawdown_scale(-0.20, -0.10, -0.18, 0.35) == 0.35


def test_combined_risk_scale_bounds():
    scale = combined_risk_scale(0.5, 0.8, 0.35, 1.0)
    assert 0.35 <= scale <= 1.0
    assert scale == 0.5
