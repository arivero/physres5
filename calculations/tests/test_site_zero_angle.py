"""Checks for the leptonic angle of the chain with leptons at site zero (issue #5)."""
from math import isclose, pi, sqrt

import numpy as np
from scipy import linalg

from calculations.ew_scale_tie import PDG2026, propagate
from calculations.positive_chain import F_closed, light_pole
from calculations.site_zero_angle import (
    S2EFF_LISTING,
    SM_NAMES,
    s2eff_devries,
    s2eff_sm,
    s2eff_sm_2006,
    tower_term,
    tower_term_for_pole_angle,
    upper_limit,
)


def full_chain_product(K, links, JW, JZ, g, gp):
    """s^2 M_W^2 sqrt2 G_F/(pi alpha) from the complete charged and (W3, B) mass matrices, mu = 1."""
    n = len(K)
    s, c = gp / sqrt(g * g + gp * gp), g / sqrt(g * g + gp * gp)
    hop = np.zeros((n, n))
    for i, w in enumerate(links):
        hop[i, i] += w
        hop[i + 1, i + 1] += w
        hop[i, i + 1] -= w
        hop[i + 1, i] -= w
    charged = hop + np.diag(JW)
    direction = np.array([[c * c, -s * c], [-s * c, s * s]])
    neutral = np.kron(np.eye(2), hop) + np.kron(direction, np.diag(JZ))
    mw2 = linalg.eigh(charged, np.diag(K), eigvals_only=True)[0]
    fermi = g * g / 8 * np.linalg.inv(charged)[0, 0]                   # G_F/sqrt2
    masses, modes = linalg.eigh(neutral, np.diag(np.tile(K, 2)))
    left = -0.5 * (g * modes[0] + gp * modes[n])                       # charged lepton, T3 = -1/2
    right = -gp * modes[n]
    assert abs(masses[0]) < 1e-10
    assert isclose(left[0], right[0], rel_tol=1e-8)                    # the photon couples to charge
    alpha = right[0] ** 2 / (4 * pi)
    # the light Z is the lowest mode with an axial coupling; heavy photons are vectorlike
    z = next(k for k in range(1, 2 * n) if abs(left[k] - right[k]) > 1e-3 * abs(right[0]))
    s2 = right[z] / (2 * (right[z] - left[z]))                         # from its g_V/g_A
    return s2, s2 * mw2 * 2 * fermi / (pi * alpha), mw2


def test_uniform_chain_formula_against_full_matrices():
    for n_int, eps in ((1, 0.3), (4, 0.01), (9, 0.002)):
        K = np.array([1.0] + [eps] * n_int)
        s2, product, mw2 = full_chain_product(
            K, np.ones(n_int), np.array([0.0] + [0.75] * n_int), np.array([0.0] + [2.0] * n_int), 0.65, 0.35)
        assert isclose(s2, 0.35 ** 2 / (0.65 ** 2 + 0.35 ** 2), rel_tol=1e-9)
        assert isclose(product, 1 + tower_term(0.75, n_int, eps), rel_tol=1e-9)
        assert isclose(mw2, light_pole(0.75, n_int, eps), rel_tol=1e-9)


def test_bound_for_site_dependent_chains():
    rng = np.random.default_rng(5)
    for _ in range(300):
        n_int = int(rng.integers(1, 9))
        K = np.concatenate([[1.0], 10 ** rng.uniform(-4, -1, n_int)])
        links = rng.uniform(0.2, 5.0, n_int)
        JW = np.concatenate([[0.0], rng.uniform(0.3, 4.0, n_int)])
        JZ = np.concatenate([[0.0], rng.uniform(0.3, 4.0, n_int)])
        _, product, mw2 = full_chain_product(K, links, JW, JZ, 0.65, 0.35)
        assert np.all(JW[1:] >= K[1:] * mw2)                           # hypothesis of the bound
        assert -1e-9 <= product - 1 <= K[1:].sum() + 1e-9


def test_decoupling_limit():
    assert tower_term(0.75, 20, 1e-9) < 2.1e-8
    assert isclose(F_closed(0.75, 60), (sqrt(0.75 ** 2 + 3) - 0.75) / 2, rel_tol=1e-14)


def test_standard_model_formulae_agree_and_registered_value():
    assert abs(s2eff_sm(PDG2026) - s2eff_sm_2006(PDG2026)) < 4e-5
    value, parametric = propagate(s2eff_devries, PDG2026, SM_NAMES + ["GZ"])
    assert isclose(value, 0.231433, abs_tol=2e-6)
    assert parametric < 2.8e-5
    assert propagate(s2eff_devries, PDG2026, ["mt"])[1] < 2e-6         # custodial cancellation
    assert abs(value - S2EFF_LISTING[0]) < S2EFF_LISTING[1]


def test_pole_angle_in_the_current_needs_a_negative_term():
    assert -0.0012 < tower_term_for_pole_angle(PDG2026) < -0.0009


def test_upper_limit_reduces_to_gaussian_far_from_zero():
    assert isclose(upper_limit(10.0, 1.0), 11.6449, abs_tol=1e-3)


def test_lower_bound_needs_its_hypothesis():
    """d >= 0 under J_i >= K_i z_W; one small shift on the first of twelve heavy sites violates both."""
    from scipy.linalg import eigh

    def tower(shifts, weights):
        n = len(weights)
        a = np.diag(np.asarray(shifts, float))
        for i in range(n - 1):
            a[i:i + 2, i:i + 2] += np.array([[1, -1], [-1, 1]])
        z = eigh(a, np.diag(weights), eigvals_only=True)[0]
        stiffness = a[0, 0] - a[0, 1:] @ np.linalg.solve(a[1:, 1:], a[1:, 0])
        return sum(weights) * z / stiffness - 1, z

    d, z = tower([0, 0.01] + [0] * 11, [1] + [0.3] * 12)
    assert abs(d + 0.0120) < 1e-4 and 0 < 0.3 * z
    rng = np.random.default_rng(5)
    checked = 0
    for _ in range(2000):
        n = rng.integers(1, 12)
        weights = np.r_[1, 10 ** rng.uniform(-3, 0.5, n)]
        shifts = np.r_[0, 10 ** rng.uniform(-2, 1.5, n)]
        d, z = tower(shifts, weights)
        assert d <= sum(weights[1:]) * (1 + 1e-12)
        if np.all(shifts[1:] >= weights[1:] * z):
            checked += 1
            assert d >= -1e-12
    assert checked > 200


def test_quartet_unitarity_and_mixed_term():
    from calculations.site_zero_angle import MW_MIXED, quartet_unitarity_coupling, top_mass_from_relation
    from calculations.ew_scale_tie import PDG2026, devries_mw, sm_reference
    cap = quartet_unitarity_coupling()
    assert abs(cap - 2.902) < 1e-3
    g2 = 4 * 2 ** 0.5 * PDG2026.GF * PDG2026.MW ** 2
    assert g2 * (8 ** 2 - 1) * 8 ** 0.5 < cap * 30 < g2 * (9 ** 2 - 1) * 3      # the published limit T <= 7/2
    shifts = [tower_term(0.75, n, g2 / cap) for n in (1, 2, 4, 8)]
    assert shifts[0] > 0.08 and all(b > a for a, b in zip(shifts, shifts[1:]))
    assert abs(1e3 * (devries_mw(PDG2026) - sm_reference(PDG2026)[0] - MW_MIXED) - 13.7) < 0.1
    assert abs(top_mass_from_relation(PDG2026, MW_MIXED) - 174.9) < 0.1
