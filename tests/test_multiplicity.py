"""Holm correction: hand-checked example and the real Round 2 experiment p-values."""

import pathlib

import numpy as np
import pandas as pd
import pytest

from analysis.multiplicity import holm_adjust, add_holm_column

OUTPUTS = pathlib.Path(__file__).resolve().parent.parent / "outputs" / "experiment_summary.csv"


def test_holm_hand_example():
    # sorted: 0.005*4=0.02, 0.01*3=0.03, 0.03*2=0.06, 0.04*1=0.04 -> monotone 0.02,0.03,0.06,0.06
    adj = holm_adjust([0.01, 0.04, 0.03, 0.005])
    assert np.allclose(adj, [0.03, 0.06, 0.06, 0.02])


def test_holm_is_monotone_and_capped():
    adj = holm_adjust([0.9, 0.8, 0.7])
    assert np.all(adj <= 1.0)
    assert np.all(adj >= np.array([0.9, 0.8, 0.7]))


@pytest.mark.skipif(not OUTPUTS.exists(), reason="outputs/experiment_summary.csv missing")
def test_round2_primary_metrics_holm():
    summary = pd.read_csv(OUTPUTS)
    out = add_holm_column(summary).set_index("metric")
    # raw p-values are kept unchanged
    assert out.loc["all_cm0", "p_value"] == pytest.approx(0.020352544308028533)
    # Holm-adjusted: all_cm0 is NOT significant at 5% after correction (~0.10)
    assert out.loc["all_cm0", "p_holm"] == pytest.approx(0.1018, abs=1e-3)
    assert out.loc["all_cm0", "p_holm"] > 0.05
    # night margin and night orders stay significant after correction
    assert out.loc["night_cm0", "p_holm"] < 1e-40
    assert out.loc["night_orders", "p_holm"] < 1e-8
    assert out.loc["all_orders", "p_holm"] < 0.01
    # non-primary rows (srm, pre_*, cuped) get NaN
    assert pd.isna(out.loc["srm", "p_holm"])
