"""Checks for the aspect-ratio section of notes/positive_finite_chain.md (issue #3)."""
from math import isclose, sqrt

import numpy as np

from calculations.ssh_aspect_ratio import (
    S2_POLE,
    T_trunc,
    angle,
    boundary_measure,
    dtn_response,
    f_closed,
    f_mp_integral,
    finite_chain_poles,
    half_line_pole,
    response_from_measure,
)


def test_quadratic_and_tabulated_angles():
    for g in (0.5, 1.0, 2.0):
        for J in (0.75, 2.0, 7.0):
            f = f_closed(J, g)
            assert abs(g * f * f + (J + 1 - g) * f - J) < 1e-14
            assert isclose(f, f_mp_integral(J, g), abs_tol=1e-10)
    assert isclose(angle(0.5), 0.287305, abs_tol=5e-7)
    assert isclose(angle(1.0), 0.223101, abs_tol=5e-7)
    assert isclose(angle(2.0), 0.131565, abs_tol=5e-7)
    assert isclose(f_closed(0.75, 0.5), 0.5, abs_tol=1e-15)


def test_gamma_one_is_devries():
    for J in (0.75, 2.0):
        assert isclose(f_closed(J, 1.0), (sqrt(J * J + 4 * J) - J) / 2, rel_tol=1e-14)


def test_small_J_regimes():
    J = 1e-8
    assert isclose(f_closed(J, 0.5), J / 0.5, rel_tol=1e-6)
    assert isclose(f_closed(J, 1.0), sqrt(J), rel_tol=1e-3)
    assert isclose(f_closed(J, 2.0), 0.5, rel_tol=1e-6)


def test_measure_moments_and_edge_mode():
    for g in (0.5, 1.0, 2.0):
        w, wt = boundary_measure(T_trunc(g, 200))
        assert isclose(wt.sum(), 1.0, abs_tol=1e-12)
        assert isclose((wt * w).sum(), 1.0, abs_tol=1e-12)
        assert isclose((wt * w * w).sum(), 1.0 + g, abs_tol=1e-12)
    w, v = np.linalg.eigh(T_trunc(2.0, 200))
    assert w[0] < 1e-12 and isclose(v[0, 0] ** 2, 0.5, abs_tol=1e-12)


def test_dtn_equals_resolvent_and_finite_slope():
    for g in (0.5, 1.0, 2.0):
        N = 8
        w, wt = boundary_measure(T_trunc(g, N))
        assert isclose(dtn_response(0.75, g, N + 1), response_from_measure(0.75, w, wt), abs_tol=1e-13)
        assert isclose((wt / w).sum(), sum(g ** k for k in range(N + 1)), rel_tol=1e-10)


def test_kinetic_scan_and_residue_exponents():
    J = 0.75
    for g, eps in ((0.5, 0.7), (1.0, 0.7), (1.0, 3.0)):
        z = half_line_pole(J, g, eps)
        assert abs((g - eps) * z * z + (J + 1 - g + eps) * z - J) < 1e-13
        w, wt = finite_chain_poles(J, g, eps, 4000, lowest=1)
        assert isclose(w[0], z, abs_tol=1e-10)
    eps = 1000.0
    _, wt1 = finite_chain_poles(J, 1.0, eps, 40000, lowest=1)
    _, wth = finite_chain_poles(J, 0.5, eps, 4000, lowest=1)
    assert isclose(eps ** 2 * wt1[0] / (2 * J), 1.0, abs_tol=0.01)
    assert isclose(eps * wth[0] / 0.5, 1.0, abs_tol=0.01)


def test_fitted_aspect_ratio_is_one_within_error():
    from scipy.optimize import brentq

    g_fit = brentq(lambda g: angle(g) - S2_POLE, 0.5, 2.0)
    assert abs(g_fit - 1.0) < 0.0023
