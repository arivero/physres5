"""Checks for the scalar sector of the electroweak chain (issue #5)."""
from math import isclose, pi, sqrt

import numpy as np

from calculations.chain_higgs_coupling import (
    KAPPA_V,
    boundary_share,
    kappa2_chain,
    kappa2_for_content,
    largest_average,
    link_factor,
    weighted_mean,
    mw_with_boundary_doublet,
    scales,
    static_mass2,
)
from calculations.charge_three_scalar import (
    N_REAL,
    Q3,
    TAU,
    T,
    VH,
    VPHI,
    ceiling,
    charge_three_coefficients,
    invariants,
    mass_matrices,
    quartic_tensors,
    scattering_matrices,
    split,
    vacuum_values,
)
from calculations.ew_scale_tie import PDG2026, devries_mw, sm_reference
from calculations.positive_chain import J_W, J_Z, f

TENSORS = quartic_tensors()
V2, V4 = vacuum_values()


def test_invariants_are_gauge_invariant():
    from scipy.linalg import expm
    rng = np.random.default_rng(1)
    x, angle = rng.normal(size=N_REAL), rng.normal(size=4)
    h, phi = split(x)
    h = expm(1j * (sum(a * t for a, t in zip(angle, TAU)) + angle[3] * 0.5 * np.eye(2))) @ h
    phi = expm(1j * (sum(a * t for a, t in zip(angle, T)) + angle[3] * 1.5 * np.eye(4))) @ phi
    y = sqrt(2) * np.concatenate([h.real, h.imag, phi.real, phi.imag])
    assert np.allclose(invariants(x), invariants(y), atol=1e-11)


def test_tensors_reproduce_the_invariants_and_the_standard_model_normalisation():
    x = np.random.default_rng(2).normal(size=N_REAL)
    assert np.allclose(np.einsum("aijkl,i,j,k,l->a", TENSORS, x, x, x, x) / 24, invariants(x))
    # l1 |H|^4 alone: largest eigenvalue 6 l1 in the channel (hh + zz + 2 w+w-)
    assert isclose(np.linalg.eigvalsh(scattering_matrices(TENSORS)[0]).max(), 6.0, rel_tol=1e-12)


def test_charge_three_mass_formula_and_goldstones():
    mass = mass_matrices(TENSORS, V2, V4)
    c = charge_three_coefficients(V2, V4)
    for k in Q3:
        assert np.allclose(mass[:, k, k], c, rtol=1e-10, atol=1e-7)
        assert np.allclose(np.delete(mass[:, k], k, axis=1), 0, atol=1e-7)
    x = np.array([0.3, 0.2, -0.15, 0.1, -0.4, -0.25])
    assert np.sum(np.abs(np.linalg.eigvalsh(np.tensordot(x, mass, 1))) < 1e-6) == 3


def test_mass_ceilings():
    loose, _ = ceiling(V2, V4, TENSORS, stable=False, bounded=False)
    tight, x = ceiling(V2, V4, TENSORS)
    assert isclose(loose, 756.6, abs_tol=0.5) and isclose(tight, 574.3, abs_tol=0.5)
    couplings = np.array(list(x.values()))
    assert np.abs(np.linalg.eigvalsh(np.tensordot(couplings, scattering_matrices(TENSORS), 1))).max() < 8 * pi * 1.00001


def test_higgs_coupling_against_derivatives_of_the_static_mass():
    v, link, v2, v4 = scales()
    g2, n = 4 * sqrt(2) * PDG2026.GF * PDG2026.MW ** 2, 14
    base = [np.full(n, link), np.full(n, v2), np.full(n, v4)]
    m0 = static_mass2(*base, g2)
    assert isclose(sqrt(m0), devries_mw(PDG2026), rel_tol=1e-3)
    kappa, euler = [], 0.0
    for a in range(3):
        for i in range(n):
            up, down = [x.copy() for x in base], [x.copy() for x in base]
            h = 1e-4 * base[a][i]
            up[a][i] += h
            down[a][i] -= h
            slope = (static_mass2(*up, g2) - static_mass2(*down, g2)) / (2 * h)
            kappa.append(v / 2 * slope / m0)
            euler += slope * base[a][i] / m0
    assert isclose(euler, 2.0, rel_tol=1e-6)                        # homogeneous of degree two
    assert isclose(sum(k * k for k in kappa), kappa2_chain(), rel_tol=1e-3)
    assert kappa2_chain() < 0.29 < (KAPPA_V[0] - 5 * KAPPA_V[1]) ** 2


def test_coupling_sum_is_a_weighted_mean():
    """sum kappa_k^2 = sum s_k C_k A_k, against derivatives of the static mass on random chains."""
    rng = np.random.default_rng(7)
    for _ in range(20):
        n = rng.integers(1, 7)
        base = [10 ** rng.uniform(-0.5, 0.5, n) for _ in range(3)]
        m0, total = static_mass2(*base, 4.0), 0.0                  # g^2 = 4, so v^2 = m0
        for a in range(3):
            for i in range(n):
                up, down = [x.copy() for x in base], [x.copy() for x in base]
                h = 1e-5 * base[a][i]
                up[a][i] += h
                down[a][i] -= h
                total += (sqrt(m0) / 2 * (static_mass2(*up, 4.0) - static_mass2(*down, 4.0)) / (2 * h) / m0) ** 2
        assert isclose(total, weighted_mean(*base), rel_tol=1e-7)
        assert weighted_mean(base[0], base[1], 0 * base[2]) < 1     # doublets and bifundamental links only
    _, link, v2, v4 = scales()
    chain = [np.full(14, x) for x in (link, v2, v4)]
    assert isclose(weighted_mean(*chain), kappa2_chain(), rel_tol=1e-3)
    assert isclose(weighted_mean(*chain, link_factor(1.5)) ** 0.5, 1.025, abs_tol=2e-3)


def test_content_bound_contains_the_doublet_quartet_chain():
    from scipy.optimize import linprog
    rho = 3 * f(J_Z) / (8 * f(J_W))
    _, _, v2, v4 = scales()
    mean = (v2 ** 2 + 9 * v4 ** 2) / (v2 ** 2 + 3 * v4 ** 2)
    assert isclose(kappa2_for_content(mean), kappa2_chain(), rel_tol=1e-3)     # g from the measured W mass
    assert isclose(largest_average(1.5, rho), 4.30, abs_tol=0.01)
    for t_max in (2.0, 2.5, 3.0):                                  # the same maximum from a linear program
        reps = [(t / 2, y / 2) for t in range(1, int(2 * t_max) + 1) for y in range(t % 2, t + 1, 2)]
        c = np.array([2 * (t * (t + 1) - y * y) for t, y in reps])
        z = np.array([4 * y * y for _, y in reps]) / c
        lp = linprog(-c, A_eq=[np.ones(len(c)), z], b_eq=[1, 1 / rho], bounds=(0, 1))
        assert isclose(-lp.fun, largest_average(t_max, rho), rel_tol=1e-9)
    assert kappa2_for_content(largest_average(2.5, rho)) < (KAPPA_V[0] - 5 * KAPPA_V[1]) ** 2
    assert kappa2_for_content(largest_average(3.0, rho)) > 1


def _light_eigenvalue(J, K, L):
    from scipy.linalg import eigh
    a = np.diag(np.asarray(J, float))
    for i, link in enumerate(L):
        a[i:i + 2, i:i + 2] += link * np.array([[1, -1], [-1, 1]])
    return eigh(a, np.diag(K), eigvals_only=True)[0]


def test_doublets_break_the_custodial_relation():
    rng = np.random.default_rng(3)
    for _ in range(200):
        n = rng.integers(2, 10)
        K = np.r_[1, 10 ** rng.uniform(-3, 1, n - 1)]
        L = 10 ** rng.uniform(-1, 1, n - 1)
        J = np.r_[0, 10 ** rng.uniform(-1, 1.5, n - 1)]
        c2 = rng.uniform(0.1, 0.9)
        assert _light_eigenvalue(c2 * J, K, L) > c2 * _light_eigenvalue(J, K, L)
    assert isclose(_light_eigenvalue(0.6 * 1.7 * K, K, L), 0.6 * _light_eigenvalue(1.7 * K, K, L), rel_tol=1e-9)
    c2 = f(J_W) / f(J_Z)
    ratios = [f(c2 * J) / (c2 * f(J)) for J in np.logspace(-8, 6, 100)]
    assert all(np.diff(ratios) > 0) and isclose(ratios[0], c2 ** -0.5, rel_tol=1e-4) and ratios[-1] < 1 / c2


def test_decoupled_interior_factorises():
    """M_Z^2/(g^2 + g'^2) depends on the interior only, for independent link scales of the two factors."""
    rng = np.random.default_rng(2)
    n = 30
    for _ in range(6):
        links, m0 = 10 ** rng.uniform(-0.5, 0.5, 2), 10 ** rng.uniform(-0.3, 0.7)
        k, b = np.zeros((2 * n, 2 * n)), np.zeros((2 * n, 2))
        for a, v in enumerate(links ** 2):
            for i in range(n):
                k[2 * i + a, 2 * i + a] += v * (2 if i + 1 < n else 1)
                if i + 1 < n:
                    k[2 * i + a, 2 * i + 2 + a] -= v
                    k[2 * i + 2 + a, 2 * i + a] -= v
            b[a, a] = v
        for i in range(n):
            k[2 * i:2 * i + 2, 2 * i:2 * i + 2] += m0 ** 2 * np.array([[1, -1], [-1, 1]])
        s = np.diag(links ** 2) - b.T @ np.linalg.solve(k, b)
        vn2 = 1 / np.sum(links ** -2.0)
        for _ in range(2):
            g = np.diag(rng.uniform(0.2, 1.5, 2))
            photon, z = np.linalg.eigvalsh(g @ s @ g)
            assert abs(photon) < 1e-10 and isclose(z, np.trace(g @ g) * vn2 * f(m0 ** 2 / vn2), rel_tol=1e-9)


def test_compensating_vacuum_and_top_mass():
    from calculations.site_zero_angle import compensating_rho, top_mass_from_relation
    for c2, J in ((0.7, 0.1), (0.9, 3.0), (0.5, 40.0), (f(J_W) / f(J_Z), J_Z)):
        rho = compensating_rho(c2, J)
        assert isclose(f(rho * c2 * J), c2 * f(J), rel_tol=1e-12) and rho < c2
    assert isclose(rho, 3 * f(J_Z) / (8 * f(J_W)), rel_tol=1e-12)
    assert isclose(top_mass_from_relation(PDG2026), 175.40, abs_tol=0.02)


def test_boundary_doublet_interpolates_between_the_two_w_masses():
    assert isclose(mw_with_boundary_doublet(0.0), devries_mw(PDG2026), abs_tol=5e-4)
    assert isclose(mw_with_boundary_doublet(1.0), sm_reference(PDG2026)[0], abs_tol=1e-9)
    share = boundary_share(KAPPA_V[0] - 2 * KAPPA_V[1], kappa2_chain())
    assert 0.91 < share < 0.93
    assert mw_with_boundary_doublet(share) - sm_reference(PDG2026)[0] < 0.0021
