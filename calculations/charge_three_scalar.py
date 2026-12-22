#!/usr/bin/env python3
"""Mass of the charge-three scalar in the doublet-quartet site sector (issue #5).

Language: Python 3 (numpy, scipy).  Companion to the section "Mass of the charge-three scalar"
of notes/electroweak_chain_sources.md.

One interior site carries H in (T,Y) = (1/2,1/2) and Phi in (3/2,3/2) with neutral lowest-weight
vacuum values v2/sqrt2 and v4/sqrt2.  The general renormalizable gauge-invariant potential is

  V = mH^2 |H|^2 + mPhi^2 |Phi|^2 + l1 |H|^4 + l2 |Phi|^4 + l2p (Phi^+ T Phi)^2
      + l3 |H|^2 |Phi|^2 + l4 (H^+ tau H).(Phi^+ T Phi) + l5 [(HHH) Phi^* + h.c.].

The two tadpole conditions fix mH^2 and mPhi^2, so every mass is a quartic coupling times
vacuum values.  The component with charge three is alone in its charge sector:

  m^2(+++) = -(9/2) l2p v4^2 - (3/4) l4 v2^2 - l5 v2^3/(2 v4).

The vacuum values follow from J_W = 3/4, J_Z = 2 and the measured g and mu.  Tree-level
unitarity of scalar-scalar scattering (eigenvalues of the quartic scattering matrix at most
8 pi in absolute value) then bounds the mass from above.  Local stability of the vacuum and a
quartic form bounded from below lower the bound.
"""
from __future__ import annotations

import itertools
from math import pi, sqrt

import numpy as np
from scipy.optimize import linprog

from calculations.ew_scale_tie import PDG2026, Inputs
from calculations.positive_chain import J_W, J_Z, f

NAMES = ("l1", "l2", "l2p", "l3", "l4", "l5")
N_REAL = 12                       # real fields: Re H, Im H, Re Phi, Im Phi, highest weight first
VH, VPHI = 1, 7                   # positions of the two neutral vacuum directions
Q3 = (4, 8)                       # real and imaginary part of the charge-three component


def generators(j):
    m = np.arange(j, -j - 1, -1)
    up = np.zeros((len(m), len(m)))
    for k in range(len(m) - 1):
        up[k, k + 1] = sqrt(j * (j + 1) - m[k + 1] * (m[k + 1] + 1))
    return (up + up.T) / 2, (up - up.T) / 2j, np.diag(m).astype(complex)


TAU, T = generators(0.5), generators(1.5)


def split(x):
    return (x[..., :2] + 1j * x[..., 2:4]) / sqrt(2), (x[..., 4:8] + 1j * x[..., 8:12]) / sqrt(2)


def invariants(x):
    """The six quartic invariants, in the order of NAMES."""
    h, p = split(x)
    h2, p2 = (abs(h) ** 2).sum(-1), (abs(p) ** 2).sum(-1)
    th = [np.einsum("...i,ij,...j", h.conj(), t, h).real for t in TAU]
    tp = [np.einsum("...i,ij,...j", p.conj(), t, p).real for t in T]
    a, b = h[..., 0], h[..., 1]
    cubic = (a ** 3 * p[..., 0].conj() + sqrt(3) * a * a * b * p[..., 1].conj()
             + sqrt(3) * a * b * b * p[..., 2].conj() + b ** 3 * p[..., 3].conj())
    return np.stack([h2 ** 2, p2 ** 2, sum(t * t for t in tp), h2 * p2,
                     sum(u * v for u, v in zip(th, tp)), 2 * cubic.real], -1)


def quartic_tensors():
    """Fourth derivatives of each invariant, by polarisation (exact for quartics)."""
    e = np.eye(N_REAL)
    out = np.zeros((6,) + (N_REAL,) * 4)
    for s in itertools.product((1, -1), repeat=4):
        x = (s[0] * e[:, None, None, None] + s[1] * e[None, :, None, None]
             + s[2] * e[None, None, :, None] + s[3] * e[None, None, None, :])
        out += np.prod(s) * np.moveaxis(invariants(x), -1, 0) / 16
    return out


def scattering_matrices(tensors):
    """2 -> 2 matrices between normalized two-particle states; unitarity: |eigenvalue| <= 8 pi."""
    i, j = np.triu_indices(N_REAL)
    norm = np.where(i == j, 1 / sqrt(2), 1.0)
    return tensors[:, i, j][:, :, i, j] * norm[:, None] * norm[None, :]


def mass_matrices(tensors, v2, v4):
    """Second derivative at the vacuum for each unit coupling, tadpoles removed."""
    v = np.zeros(N_REAL)
    v[VH], v[VPHI] = v2, v4
    hess = np.einsum("aijkl,k,l->aij", tensors, v, v) / 2
    grad = np.einsum("aijkl,j,k,l->ai", tensors, v, v, v) / 6
    fields = np.arange(N_REAL)
    for a in range(6):
        hess[a][fields, fields] -= np.where(fields < 4, grad[a, VH] / v2, grad[a, VPHI] / v4)
    return hess


def vacuum_values(p: Inputs = PDG2026):
    """v2, v4 in GeV from J_W, J_Z, mu^2 = MZ^2/x_+(2) and g^2 = 4 sqrt2 G_F MW^2."""
    mu2 = p.MZ ** 2 / f(J_Z)
    g2 = 4 * sqrt(2) * p.GF * p.MW ** 2
    c2 = f(J_W) / f(J_Z)
    quartet = 1.5 * (1 - J_W / (c2 * J_Z))            # share of J_Z carried by the quartet
    total = J_Z * mu2 * c2 / g2                       # sum of v_a^2 Y_a^2
    return sqrt((1 - quartet) * total / 0.25), sqrt(quartet * total / 2.25)


def charge_three_coefficients(v2, v4):
    return np.array([0.0, 0.0, -4.5 * v4 ** 2, 0.0, -0.75 * v2 ** 2, -v2 ** 3 / (2 * v4)])


def quartic_directions(count=40000, seed=5):
    """Invariants on unit field directions: random ones and the ones with <T> = 0 or maximal."""
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(count, N_REAL))
    x[: count // 4, :4] *= 0.1                        # mostly quartet
    special = np.zeros((4, N_REAL))
    special[0, VH] = special[1, VPHI] = 1.0
    special[2, [4, 7]] = 1.0                          # (|3/2> + |-3/2>)/sqrt2, <T> = 0
    special[3, [VH, VPHI]] = 1.0
    x = np.vstack([special, x])
    return invariants(x / np.linalg.norm(x, axis=1)[:, None])


def ceiling(v2, v4, tensors=None, stable=True, bounded=True, limit=8 * pi, tol=1e-6):
    """Largest m(+++) allowed by unitarity and, optionally, by nonnegative scalar masses squared
    and by a quartic form that is nonnegative on the sampled field directions.

    The objective is linear and every constraint is linear in the couplings for a fixed
    eigenvector or direction, so cutting planes apply.  Each step solves a relaxation: the
    returned value is an upper bound of the true maximum.
    """
    directions = quartic_directions() if bounded else None
    tensors = quartic_tensors() if tensors is None else tensors
    scat, mass = scattering_matrices(tensors), mass_matrices(tensors, v2, v4) / v2 ** 2
    c = charge_three_coefficients(v2, v4) / v2 ** 2
    rows, rhs = [], []
    for _ in range(400):
        sol = linprog(-c, A_ub=np.array(rows) if rows else None, b_ub=rhs or None,
                      bounds=[(-60, 60)] * 6, method="highs")
        x = sol.x
        w, u = np.linalg.eigh(np.tensordot(x, scat, 1))
        worst = 0.0
        for k, sign in [(k, -1) for k in range(3)] + [(-1 - k, 1) for k in range(3)]:
            if sign * w[k] > limit * (1 + tol):
                rows.append(sign * np.einsum("i,aij,j->a", u[:, k], scat, u[:, k]))
                rhs.append(limit)
                worst = max(worst, sign * w[k] / limit - 1)
        if stable:
            w, u = np.linalg.eigh(np.tensordot(x, mass, 1))
            for k in range(3):
                if w[k] < -tol:
                    rows.append(-np.einsum("i,aij,j->a", u[:, k], mass, u[:, k]))
                    rhs.append(0.0)
                    worst = max(worst, -w[k])
        if bounded:
            value = directions @ x
            for k in np.argsort(value)[:3]:
                if value[k] < -tol:
                    rows.append(-directions[k])
                    rhs.append(0.0)
                    worst = max(worst, -value[k])
        if worst == 0.0:
            break
    else:
        raise RuntimeError("cutting planes did not converge")
    return v2 * sqrt(c @ x), dict(zip(NAMES, x))


def main() -> None:
    v2, v4 = vacuum_values()
    g2 = 4 * sqrt(2) * PDG2026.GF * PDG2026.MW ** 2
    mu2 = PDG2026.MZ ** 2 / f(J_Z)
    print(f"v2 = {v2:.1f} GeV, v4 = {v4:.1f} GeV at every interior site; "
          f"J_W = {g2 / (2 * mu2) * (v2 ** 2 / 2 + 1.5 * v4 ** 2):.6f}")
    tensors = quartic_tensors()
    scat = scattering_matrices(tensors)
    c = charge_three_coefficients(v2, v4)
    print("m^2(+++)/GeV^2 = " + " ".join(f"{c[NAMES.index(n)]:+.0f} {n}" for n in ("l2p", "l4", "l5")))
    for n in ("l2p", "l4", "l5"):
        k = NAMES.index(n)
        top = np.abs(np.linalg.eigvalsh(scat[k])).max()
        print(f"  {n} alone at its unitarity limit {8 * pi / top:.2f}: m = {sqrt(abs(c[k]) * 8 * pi / top):.0f} GeV")
    for label, stable, bounded in (("unitarity", False, False),
                                   ("unitarity, local stability", True, False),
                                   ("unitarity, local stability, bounded quartic form", True, True)):
        m, x = ceiling(v2, v4, tensors, stable, bounded)
        print(f"  ceiling, {label}: {m:.1f} GeV at " + ", ".join(f"{n} {val:.2f}" for n, val in x.items()))
        if stable:
            masses = np.linalg.eigvalsh(np.tensordot(np.array(list(x.values())), mass_matrices(tensors, v2, v4), 1))
            print("    scalar masses there (GeV): " + ", ".join(f"{sqrt(max(e, 0)):.0f}" for e in masses))
    for cap in (1.0, sqrt(4 * pi), 4 * pi):
        print(f"  couplings l2p, l4, l5 all {cap:.2f} in size: m <= {sqrt(np.abs(c).sum() * cap):.0f} GeV")


if __name__ == "__main__":
    main()
