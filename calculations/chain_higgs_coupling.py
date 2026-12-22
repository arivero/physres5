#!/usr/bin/env python3
"""Coupling of a chain scalar to W+W-, and the share of M_W^2 a boundary doublet must carry (issue #5).

Language: Python 3 (numpy).  Companion to the section "Higgs coupling to the W pair" of
notes/electroweak_chain_sources.md.

For eps -> 0 the light W mass squared is the static stiffness of a chain of springs, each
proportional to the square of one canonical scalar field: the links, and the doublet and the
quartet of every interior site.  Let s_k be the share of M_W^2 carried by field k (sum s_k = 1),
phi_k its vacuum value and v = (sqrt2 G_F)^(-1/2).  The radial mode k couples to W+W- with

  kappa_k = (v/2) d ln M_W^2 / d phi_k = (v/phi_k) s_k

in units of the Standard Model Higgs coupling, and a normalized combination of radial modes
couples with at most sqrt(sum kappa_k^2).  With M_W^2 = g^2/4 sum C_k phi_k^2 A_k this is

  sum kappa_k^2 = sum_k s_k C_k A_k,

where C_k is a group factor (1 for a doublet or a bifundamental link, 3 for the quartet,
2 [T (T + 1) - Y^2] for a site field, 4 T_L (T_L + 1)/3 for a link in (T_L, T_L)) and A_k <= 1 is the
squared W amplitude at the field: a_i^2 at site i, (a_{i-1} - a_i)^2 at link i, one at site zero only.  For the infinite chain, with r = 1 - x_+(3/4),

  sum kappa_k^2 = [(1 - r)^3 + r^4 (v2^2 + 9 v4^2)/v^2] / (1 - r^4).

With a doublet at site zero that carries the share s0 the bound is kappa_W^2 <= s0 + (1 - s0) times
this sum.  Its own ratio M_W^2/M_Z^2 is the c^2 of the lepton current, so with J_W = 3/4 and J_Z = 2
held fixed it pulls the W mass from the de Vries value towards the Standard Model value.
"""
from __future__ import annotations

from math import log, pi, sqrt

import numpy as np

from calculations.charge_three_scalar import vacuum_values
from calculations.ew_scale_tie import A, B, PDG2026, Inputs, devries_mw, pole_from_running, sm_reference
from calculations.positive_chain import J_W, J_Z, f

KAPPA_V = (1.023, 0.026)                         # PDG 2026 average, gauge-boson coupling


def scales(p: Inputs = PDG2026):
    """v, link vacuum value and the two site vacuum values, in GeV."""
    v = 1 / sqrt(sqrt(2) * p.GF)
    g2 = 4 * sqrt(2) * p.GF * p.MW ** 2
    mu2 = p.MZ ** 2 / f(J_Z)
    return v, 2 * sqrt(mu2 / g2), *vacuum_values(p)


def static_mass2(link, doublet, quartet, g2):
    """Static stiffness g^2/4 * (chain of springs) seen by the boundary W, for any vacuum values.

    Springs in units of g^2/4: link f_i^2, doublet v2_i^2, quartet 3 v4_i^2.
    """
    link, doublet, quartet = (np.asarray(x, float) for x in (link, doublet, quartet))
    stiffness = 0.0
    for f_i, a, b in zip(link[::-1], doublet[::-1], quartet[::-1]):
        inner = stiffness + a * a + 3 * b * b
        stiffness = f_i * f_i * inner / (f_i * f_i + inner)
    return g2 / 4 * stiffness


def kappa2_chain(p: Inputs = PDG2026) -> float:
    """Sum of kappa_k^2 over all radial modes of the infinite chain."""
    v, _, v2, v4 = scales(p)
    r = 1 - f(J_W)
    return ((1 - r) ** 3 + r ** 4 * (v2 ** 2 + 9 * v4 ** 2) / v ** 2) / (1 - r ** 4)


def link_factor(t_link: float) -> float:
    """C of a weak link in (T_L, T_L) with vacuum value proportional to the identity."""
    return 4 * t_link * (t_link + 1) / 3


def weighted_mean(link, doublet, quartet, link_c=1.0) -> float:
    """sum_k s_k C_k A_k from the static profile of a finite chain (vacuum values as in static_mass2)."""
    springs = np.array(link, float) ** 2
    sites = np.array(doublet, float) ** 2 + 3 * np.array(quartet, float) ** 2
    n = len(springs)
    m = np.diag(springs + sites) + np.diag(np.r_[springs[1:], 0.0])
    m -= np.diag(springs[1:], 1) + np.diag(springs[1:], -1)
    a = np.r_[1.0, np.linalg.solve(m, np.r_[springs[0], np.zeros(n - 1)])]
    a_link, a_site = (a[:-1] - a[1:]) ** 2, a[1:] ** 2
    parts = [(springs * a_link, link_c, a_link), (np.array(doublet, float) ** 2 * a_site, 1.0, a_site),
             (3 * np.array(quartet, float) ** 2 * a_site, 3.0, a_site)]
    total = sum(p.sum() for p, _, _ in parts)
    return float(sum((p * c * amp).sum() for p, c, amp in parts) / total)


def kappa2_for_content(average: float, link_c: float = 1.0) -> float:
    """Sum of kappa_k^2 for any interior scalar content with the same J_W.

    A field (T, Y) has M_W^2 = g^2 C phi^2 / 4 with C = 2 [T (T + 1) - Y^2]; `average` is the mean of C
    weighted by the contributions to J_W.  Doublet: C = 1, quartet with Y = 3/2: C = 3.
    """
    r = 1 - f(J_W)
    return (link_c * (1 - r) ** 3 + r ** 4 * average * J_W / (1 - r)) / (1 - r ** 4)


def largest_average(t_max: float, rho: float) -> float:
    """Largest mean C for neutral vacuum values with isospin at most t_max and rho_H = rho.

    With weights p_a (shares of J_W) the constraint is sum p_a 4 Y_a^2 / C_a = 1 / rho; the maximum of
    a linear function with two linear constraints is attained on one or two multiplets.
    """
    irreps = []
    for two_t in range(1, int(round(2 * t_max)) + 1):
        for two_y in range(two_t % 2, two_t + 1, 2):
            t, y = two_t / 2, two_y / 2
            c = 2 * (t * (t + 1) - y * y)
            irreps.append((c, 4 * y * y / c))
    best = 0.0
    for c1, z1 in irreps:
        for c2, z2 in irreps:
            if z1 < 1 / rho <= z2:
                p = (z2 - 1 / rho) / (z2 - z1)
                best = max(best, p * c1 + (1 - p) * c2)
    return best


def boundary_share(kappa: float, kappa2: float, c0: float = 1.0) -> float:
    """Smallest share of M_W^2 at site zero that allows a scalar with coupling kappa.

    c0 is the group factor of the site-zero field: 1 for a doublet, 16 for the septet (3, 2).
    """
    return max(0.0, (kappa ** 2 - kappa2) / (c0 - kappa2))


def mw_with_boundary_doublet(share: float, p: Inputs = PDG2026) -> float:
    """Listed W mass when a site-zero doublet carries `share` of M_Z^2 and the chain keeps J_W, J_Z.

    y = M_W^2/M_Z^2 solves y = share (1 - P/y) + (1 - share) x_+(3/4)/x_+(2), where P = y (1 - y)
    at the Standard Model point: share = 1 returns the Standard Model, share = 0 the de Vries ratio.
    """
    mw_sm, mwbar_sm = sm_reference(p)[:2]
    mzbar = pole_from_running(p.MZ, p.GZ)
    y_sm = (mwbar_sm / mzbar) ** 2
    b = share + (1 - share) * A / B
    y = (b + sqrt(b * b - 4 * share * y_sm * (1 - y_sm))) / 2
    return mw_sm + mzbar * (sqrt(y) - sqrt(y_sm))


def leading_log(kappa2: float, cutoff: float, p: Inputs = PDG2026):
    """Leading logarithms of S and T when the Higgs coupling squared is kappa2 (cutoff in GeV)."""
    c2 = A / B
    big = (1 - kappa2) * log(cutoff ** 2 / p.mH ** 2)
    return big / (12 * pi), -3 * big / (16 * pi * c2)


def main() -> None:
    p = PDG2026
    v, link, v2, v4 = scales(p)
    print(f"v = {v:.2f}, link {link:.1f}, doublet {v2:.1f}, quartet {v4:.1f} GeV")
    r = 1 - f(J_W)
    k2 = kappa2_chain(p)
    print(f"first link kappa = {(1 - r) ** 1.5:.4f}, first doublet {v2 / v * r ** 2:.4f}, "
          f"first quartet {3 * v4 / v * r ** 2:.4f}")
    print(f"largest coupling of one scalar to W+W-: kappa_W <= {sqrt(k2):.4f}; PDG 2026 kappa_V = "
          f"{KAPPA_V[0]} +- {KAPPA_V[1]} ({(KAPPA_V[0] - sqrt(k2)) / KAPPA_V[1]:.0f} standard deviations above)")
    rho = 3 * B / (8 * A)
    for t_max in (1.5, 2.0, 2.5, 3.0, 3.5):
        c = largest_average(t_max, rho)
        k = sqrt(kappa2_for_content(c))
        print(f"   any interior content with T <= {t_max}: mean C <= {c:.2f}, kappa_W <= {k:.3f} "
              f"({(KAPPA_V[0] - k) / KAPPA_V[1]:+.1f} standard deviations)")
    base = 1e3 * (devries_mw(p) - sm_reference(p)[0])
    print(f"W mass above the Standard Model with J_W = 3/4, J_Z = 2: {base:.1f} MeV without a boundary doublet")
    for kappa in (0.8, 0.9, KAPPA_V[0] - 2 * KAPPA_V[1], KAPPA_V[0] - KAPPA_V[1]):
        s0 = boundary_share(kappa, k2)
        print(f"   kappa_W = {kappa:.3f}: boundary share >= {s0:.3f}, "
              f"W mass at most {1e3 * (mw_with_boundary_doublet(s0, p) - sm_reference(p)[0]):.1f} MeV above")
    k2_large = kappa2_for_content(largest_average(2.5, rho))
    s0 = boundary_share(KAPPA_V[0] - 2 * KAPPA_V[1], k2_large)
    print(f"   any interior content with T <= 2.5, kappa_W >= {KAPPA_V[0] - 2 * KAPPA_V[1]:.3f}: boundary share >= {s0:.3f}, "
          f"W mass at most {1e3 * (mw_with_boundary_doublet(s0, p) - sm_reference(p)[0]):.1f} MeV above")
    for t_link in (1.0, 1.5):
        k = sqrt(kappa2_for_content((v2 ** 2 + 9 * v4 ** 2) / (v2 ** 2 + 3 * v4 ** 2), link_factor(t_link)))
        print(f"   weak links in ({t_link}, {t_link}), doublet and quartet: kappa_W <= {k:.3f}")
    s0 = boundary_share(KAPPA_V[0] - 2 * KAPPA_V[1], k2, 16.0)
    print(f"   septet (3, 2) at site zero, kappa_W >= {KAPPA_V[0] - 2 * KAPPA_V[1]:.3f}: share >= {s0:.4f}, "
          f"W mass at most {1e3 * (mw_with_boundary_doublet(s0, p) - sm_reference(p)[0]):.1f} MeV above")
    for cutoff in (600.0, 1000.0, 1600.0):
        s, t = leading_log(k2, cutoff, p)
        print(f"   without boundary doublet, logarithms up to {cutoff:.0f} GeV: Delta S = {s:+.3f}, Delta T = {t:+.3f}")


if __name__ == "__main__":
    main()
