#!/usr/bin/env python3
"""
Check that initial_weekly_volume_usd sets the simulated volume.

Usage:
    python test_volume.py
"""

import numpy as np

from model.params import baseline_params
from model.policies import p_credit_market
from model.state_variables import initial_state


def mean_volume(weekly_usd, samples=400):
    np.random.seed(1)
    params = dict(baseline_params, initial_weekly_volume_usd=weekly_usd)
    state = dict(initial_state, timestep=0)
    return np.mean([
        p_credit_market(params, 0, [], state)['total_volume_usd']
        for _ in range(samples)
    ])


if __name__ == '__main__':
    for target in (200, 50_000, 500_000, 10_000_000):
        got = mean_volume(target)
        print(f"target ${target:>12,}  simulated ${got:>14,.0f}")
        assert abs(got / target - 1) < 0.02, (target, got)
    print("OK")
