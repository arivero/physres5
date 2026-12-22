"""Checks for the electroweak scale-tie input map (issue #4)."""
from math import isclose

from calculations.ew_scale_tie import (
    FROZEN,
    HEPFIT2021,
    HEPFIT2022,
    PDG2025,
    PDG2026,
    Inputs,
    delta_rbar,
    devries_mwbar,
    pole_from_running,
    sm_reference,
    tree_predictions,
    zetas,
)


def test_frozen_convention_values():
    mzbar, ze, zm, dr = zetas(FROZEN)
    assert isclose(mzbar, 91.15348, abs_tol=5e-6)
    assert isclose(ze, 0.987248, abs_tol=5e-7)
    assert isclose(zm, 1.023007, abs_tol=5e-7)
    assert isclose(dr, 0.036221, abs_tol=5e-7)


def test_required_correction_is_hepfit_drbar_at_devries_ratio():
    p = Inputs()
    mzbar = pole_from_running(p.MZ, p.GZ)
    assert isclose(zetas(p)[3], delta_rbar(devries_mwbar(p), mzbar, p), rel_tol=1e-12)


def test_zeta_cancels_from_ratio():
    p = Inputs()
    ratios = []
    for zeta in (0.5, 1.0, 2.0):
        al, gf = tree_predictions(zeta, p)
        ratios.append((gf / p.GF) / (al * p.alpha_inv))
    assert max(ratios) - min(ratios) < 1e-14
    assert isclose(ratios[0], 1 / (1 + zetas(p)[3]), rel_tol=1e-12)


def test_amw_port_matches_published_hepfit_prediction():
    mw = sm_reference(HEPFIT2022)[0]
    assert abs(mw - 80.3496) < 0.0010  # arXiv:2204.04204, full prediction 80.3496 +- 0.0057
    assert abs(sm_reference(HEPFIT2021)[0] - 80.3545) < 0.0010  # arXiv:2112.07274, Table I


def test_devries_versus_sm_sign():
    for p in (PDG2025, PDG2026):
        mw, mwbar, _, _ = sm_reference(p)
        assert devries_mwbar(p) - mwbar > 0.015
