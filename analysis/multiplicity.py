"""Holm-Bonferroni step-down correction for the primary experiment metrics."""

import numpy as np
import pandas as pd

PRIMARY_METRICS = [
    "night_orders",
    "day_orders",
    "all_orders",
    "night_conv",
    "night_aov",
    "all_aov",
    "night_cm0",
    "all_cm0",
]


def holm_adjust(pvals):
    """Return Holm-adjusted p-values in the original order (monotone, capped at 1)."""
    p = np.asarray(pvals, dtype=float)
    m = len(p)
    order = np.argsort(p)
    adjusted_sorted = np.empty(m)
    running_max = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, (m - rank) * p[idx])
        running_max = max(running_max, val)
        adjusted_sorted[rank] = running_max
    out = np.empty(m)
    out[order] = adjusted_sorted
    return out


def add_holm_column(summary_df, metrics=PRIMARY_METRICS):
    """Add p_holm for the primary metrics; other rows get NaN. Raw p_value is kept."""
    df = summary_df.copy()
    df["p_holm"] = np.nan
    mask = df["metric"].isin(metrics)
    df.loc[mask, "p_holm"] = holm_adjust(df.loc[mask, "p_value"].values)
    return df
