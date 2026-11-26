"""Checks for sections 1-7 of notes/positive_finite_chain.md (issue #2)."""
from math import isclose, sin, pi, tanh

import numpy as np

from calculations.positive_chain import (
    F_closed,
    F_schur,
    J_W,
    J_Z,
    angle,
    f,
    fprime,
    half_line_pole,
    interior_B,
    light_pole,
    spectrum,
)


def test_static_response_and_bounds():
    for N in (1, 2, 5, 12):
        for t in (0.1, 0.75, 2.0, 9.0):
            assert isclose(F_closed(t, N), F_schur(t, N), abs_tol=1e-12)
            assert 0 <= f(t) - F_closed(t, N) <= 1 / (N + 1)
    assert isclose(F_closed(0.75, 1), 0.75 / 1.75, rel_tol=1e-14)


def test_pole_residue_heavy_bound():
    N, eps = 16, 16.0 ** -3
    for J in (1e-6, 0.01, J_W, J_Z, 50.0):
        w, wt = spectrum(J, N, eps)
        assert isclose(w[0], light_pole(J, N, eps), abs_tol=1e-10)
        assert 0 <= f(J) - w[0] <= 1 / (N + 1) + N * eps
        assert 1 / (1 + N * eps) - 1e-12 <= wt[0] <= 1
        assert w[1] >= 4 * sin(pi / (4 * N + 2)) ** 2 / eps - 1e-9
    lam = np.linalg.eigvalsh(interior_B(N))[0]
    assert isclose(lam, 4 * sin(pi / (4 * N + 2)) ** 2, rel_tol=1e-10)


def test_zero_mode_residue_and_limit_orders():
    for N in (10, 100):
        for eps in (N ** -3.0, 0.01):
            w, wt = spectrum(0.0, N, eps)
            assert abs(w[0]) < 1e-12
            assert isclose(wt[0], 1 / (1 + N * eps), rel_tol=1e-10)


def test_half_line_formula_and_kinetic_correction():
    for J in (J_W, J_Z):
        assert isclose(half_line_pole(J, 0.0), f(J), rel_tol=1e-14)
        assert isclose(half_line_pole(J, 1.0), J / (J + 1), rel_tol=1e-14)
        assert isclose(light_pole(J, 400, 0.3), half_line_pole(J, 0.3), abs_tol=1e-12)
    coef = f(J_W) / f(J_Z) * (fprime(J_W) - fprime(J_Z))
    assert isclose(coef, 0.117422, abs_tol=5e-7)
    eps = 1e-4
    d = angle(half_line_pole(J_W, eps), half_line_pole(J_Z, eps)) - angle(f(J_W), f(J_Z))
    assert isclose(d / eps, coef, rel_tol=1e-3)


def test_boundary_moments_and_transport():
    N = 32
    eps = N ** -3.0
    for J in (0.0, J_W, J_Z):
        w, wt = spectrum(J, N, eps)
        assert isclose(wt.sum(), 1.0, abs_tol=1e-12)
        assert isclose((wt * w).sum(), 1.0, abs_tol=1e-10)
        assert isclose((wt * w * w).sum(), 1 + 1 / eps, rel_tol=1e-10)
        c = f(J)
        assert isclose((wt * (w - c) ** 2).sum(), 1 / eps + (1 - c) ** 2, rel_tol=1e-10)
        W1 = (wt * np.abs(w - c)).sum()
        assert isclose(W1, 1 - c + 2 * wt[0] * (c - w[0]), abs_tol=1e-10)


def test_infrared_layer():
    N = 4000
    for alpha in (0.5, 2.0):
        J = alpha ** 2 / N ** 2
        assert isclose(N * light_pole(J, N, N ** -3.0), alpha * tanh(alpha), rel_tol=2e-3)
