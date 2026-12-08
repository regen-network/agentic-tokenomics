#!/usr/bin/env python3
"""
Check that Monte Carlo runs differ from each other and are reproducible.

Usage:
    python test_monte_carlo.py
"""

from run_monte_carlo import run_monte_carlo


def final_rows(df):
    return df[df['timestep'] == df['timestep'].max()].sort_values('run')


if __name__ == '__main__':
    first = final_rows(run_monte_carlo(N=5, T=52, seed=42))
    again = final_rows(run_monte_carlo(N=5, T=52, seed=42))
    assert len(first) == 5, len(first)
    assert first['regen_price_usd'].nunique() == 5, "runs are identical"
    assert first['S'].nunique() == 5, "runs are identical"
    assert list(first['S']) == list(again['S']), "same seed, different result"
    print("OK")
