from __future__ import annotations

import numpy as np
import pandas as pd


def generate_sleeve_returns(config: dict) -> pd.DataFrame:
    run = config["run"]
    rng = np.random.default_rng(int(run["seed"]))
    dates = pd.bdate_range(run["start_date"], run["end_date"])

    frames = []
    for sleeve, params in config["sleeves"].items():
        annual_return = float(params["annual_return"])
        annual_volatility = float(params["annual_volatility"])
        daily_mean = annual_return / 252.0
        daily_vol = annual_volatility / (252.0 ** 0.5)
        returns = rng.normal(daily_mean, daily_vol, len(dates))
        frames.append(pd.Series(returns, index=dates, name=sleeve))

    return pd.concat(frames, axis=1)
