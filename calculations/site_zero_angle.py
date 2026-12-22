#!/usr/bin/env python3
"""Leptonic neutral-current angle of the positive chain with leptons at site zero (issue #5).

Language: Python 3 (numpy, scipy).  Companion to the section "Leptonic angle at site zero"
of notes/electroweak_chain_sources.md.

Chain of calculations/positive_chain.py: boundary kinetic weight 1, N interior sites of
weight eps, unit links, shifts J_W, J_Z and J_A = 0.  At tree level, in units of mu^2,

  alpha from the photon residue     e^2 = g^2 s^2 / (1 + N eps)
  G_F from W exchange at p^2 = 0    G_F/sqrt2 = g^2 / (8 mu^2 F_N(J_W))
  M_W from the light pole           M_W^2 = mu^2 z_W,   z_W = F_N(J_W - eps z_W)

so that  s^2 M_W^2 = (pi alpha / sqrt2 G_F) (1 + d),   1 + d = (1 + N eps) z_W / F_N(J_W),
with 0 <= d <= N eps because F_N is concave with slope at most N.

With Standard Model loops the product sin^2(theta_eff) M_W^2 is its Standard Model value
times 1 + d.  The W mass of the de Vries ratio then fixes the leptonic effective angle.
"""
from __future__ import annotations

from dataclasses import replace
from math import log, pi, sin, sqrt

from scipy.optimize import brentq
from scipy.stats import norm

from calculations.ew_scale_tie import (
    DALPHA_LEPT,
    PDG2026,
    Inputs,
    delta_rbar,
    devries_mw,
    pole_from_running,
    propagate,
    sm_reference,
    zetas,
)
from calculations.positive_chain import J_W, J_Z, F_closed, f, light_pole, spectrum

SM_NAMES = ["mt", "mH", "alphas", "dalpha_had", "MZ"]
S2EFF_TH = 4.3e-5                                # missing orders, arXiv:1906.08815, Table 8
MW_TH = 0.004                                    # GeV, missing orders, hep-ph/0311148
MW_MIXED = 0.00314                               # GeV, O(alpha^2 alpha_s) term, arXiv:2603.06571, Eq. (20)
S2EFF_LISTING = (0.23148, 0.00012)               # PDG 2026 listing
S2EFF_LEP_SLD = (0.23153, 0.00016)               # Z-pole combination of LEP and SLD


def tower_term(J, N, eps):
    """d in s^2 M_W^2 = (pi alpha/sqrt2 G_F)(1 + d)."""
    return float((1 + N * eps) * light_pole(J, N, eps) / F_closed(J, N) - 1)


def s2eff_sm(p: Inputs) -> float:
    """Leptonic effective angle, complete two-loop fit formula, arXiv:1906.08815, Eq. (3.6), Table 3."""
    lh = log(p.mH / 125.7)
    dt = (p.mt / 173.2) ** 2 - 1
    das = p.alphas / 0.1184 - 1
    da = (DALPHA_LEPT + p.dalpha_had) / 0.059 - 1
    dz = p.MZ / 91.1876 - 1
    return 1e-4 * (2314.64 + 4.616 * lh + 0.539 * lh ** 2 - 0.0737 * lh ** 4 + 206.0 * da - 25.71 * dt
                   + 4.00 * dt ** 2 + 0.288 * dt * lh + 3.88 * das - 6.49 * das * dt - 6560.0 * dz)


def s2eff_sm_2006(p: Inputs) -> float:
    """Earlier fit formula, hep-ph/0608099, Eq. (48), Table 5, leptonic column."""
    lh = log(p.mH / 100.0)
    dh = p.mH / 100.0
    da = (DALPHA_LEPT + p.dalpha_had) / 0.05907 - 1
    dt = (p.mt / 178.0) ** 2 - 1
    das = p.alphas / 0.117 - 1
    dz = p.MZ / 91.1876 - 1
    return (0.2312527 + 4.729e-4 * lh + 2.07e-5 * lh ** 2 + 3.85e-6 * lh ** 4 - 1.85e-6 * (dh ** 2 - 1)
            + 2.07e-2 * da - 2.851e-3 * dt + 1.82e-4 * dt ** 2 - 9.74e-6 * dt * (dh - 1)
            + 3.98e-4 * das - 0.655 * dz)


def s2eff_from_mw(mw: float, p: Inputs, d: float = 0.0) -> float:
    """Leptonic angle for a given W mass at fixed alpha, G_F and Standard Model loops."""
    return s2eff_sm(p) * (sm_reference(p)[0] / mw) ** 2 * (1 + d)


def s2eff_devries(p: Inputs, d: float = 0.0) -> float:
    return s2eff_from_mw(devries_mw(p), p, d)


def theory_error(p: Inputs) -> float:
    return sqrt(S2EFF_TH ** 2 + (2 * s2eff_sm(p) * MW_TH / sm_reference(p)[0]) ** 2)


def drbar_sm(p: Inputs) -> float:
    """Standard Model Delta rbar with the measured-width pole mass of the Z."""
    return delta_rbar(sm_reference(p)[1], pole_from_running(p.MZ, p.GZ), p)


def tower_term_for_pole_angle(p: Inputs) -> float:
    """d needed if the lepton current has s^2 = 1 - x_+(3/4)/x_+(2) and only Standard Model loops act."""
    return (1 + zetas(p)[3]) / (1 + drbar_sm(p)) - 1


def upper_limit(d, err, cl=0.95):
    """One-sided limit for a Gaussian measurement of d with the prior d >= 0."""
    return d + err * norm.ppf(1 - (1 - cl) * norm.cdf(d / err))


def compensating_rho(c2: float, J: float) -> float:
    """rho_H for which the infinite chain has M_W^2 = c^2 M_Z^2 (section "What the relation saves")."""
    x = f(J)
    return c2 * (1 - x) / (1 - c2 * x)


def top_mass_from_relation(p: Inputs, extra: float = 0.0) -> float:
    """Top mass for which the Standard Model W mass (plus `extra`, GeV) equals that of the de Vries ratio."""
    return brentq(lambda m: sm_reference(replace(p, mt=m))[0] + extra - devries_mw(p), 150.0, 200.0)


def quartet_unitarity_coupling() -> float:
    """Largest g^2 for a complex weak quartet, g^2 (n^2 - 1) sqrt(n) <= 16 pi sqrt(3) (arXiv:1202.5073)."""
    return 16 * pi * sqrt(3) / ((4 ** 2 - 1) * sqrt(4))


def lightest_tower_mass(N, eps, mu):
    """First heavy photon-direction vector, in the unit of mu."""
    return mu * sqrt(spectrum(0.0, N, eps)[0][1])


def main() -> None:
    p = PDG2026
    print("1. Tree-level bound 0 <= d <= N eps")
    worst = [1.0, 0.0]
    for N in (1, 2, 5, 8, 20, 60):
        for total in (1e-4, 1e-3, 1e-2, 0.3):
            for J in (0.05, J_W, J_Z, 5.0):
                q = tower_term(J, N, total / N) / total
                worst = [min(worst[0], q), max(worst[1], q)]
    print(f"   d/(N eps) lies between {worst[0]:.4f} and {worst[1]:.4f} on 96 chains")
    for N in (5, 6, 7, 8, 12):
        ratio = F_closed(J_W, N) / F_closed(J_Z, N)
        shift = 0.5 * (ratio / (f(J_W) / f(J_Z)) - 1) * 1e3 * devries_mw(p)
        print(f"   N = {N:2d}: chain-length shift of the W mass {shift:8.3f} MeV; "
              f"d/(N eps) at N eps = 1e-3: {tower_term(J_W, N, 1e-3 / N) / 1e-3:.4f}")

    print("2. Leptonic effective angle")
    sm, sm_par = propagate(s2eff_sm, p, SM_NAMES)
    dv, dv_par = propagate(s2eff_devries, p, SM_NAMES + ["GZ"])
    th = theory_error(p)
    dv_tot = sqrt(dv_par ** 2 + th ** 2)
    sm_tot = sqrt(sm_par ** 2 + S2EFF_TH ** 2)
    print(f"   Standard Model: {sm:.6f} +- {sm_par:.6f} (param.) +- {S2EFF_TH:.6f} (theory)"
          f"   [2006 formula: {s2eff_sm_2006(p):.6f}]")
    print(f"   de Vries ratio, decoupled tower: {dv:.6f} +- {dv_par:.6f} (param.) +- {th:.6f} (theory)"
          f" = {dv:.5f} +- {dv_tot:.5f}")
    print("   parametric errors, de Vries (Standard Model): "
          + ", ".join(f"{n} {propagate(s2eff_devries, p, [n])[1]:.1e} ({propagate(s2eff_sm, p, [n])[1]:.1e})"
                      for n in SM_NAMES))
    alpha_z = 1 / 127.95
    s2 = 0.2312
    c2 = 1 - s2
    d_mw = devries_mw(p) - sm_reference(p)[0]
    t_par = 2 * d_mw / devries_mw(p) * (c2 - s2) / (alpha_z * c2)
    print(f"   shift from the Standard Model {dv - sm:.3e}; W-mass shift {1e3 * d_mw:.1f} MeV, "
          f"T = {t_par:.4f}, oblique formula {-alpha_z * s2 * c2 * t_par / (c2 - s2):.3e}")
    for label, (x, sx) in (("PDG 2026 listing", S2EFF_LISTING), ("LEP and SLD", S2EFF_LEP_SLD)):
        err = sqrt(sx ** 2 + dv_tot ** 2)
        print(f"   {label} {x:.5f} +- {sx:.5f}: measured - de Vries = {(x - dv) / err:+.2f} sigma, "
              f"measured - Standard Model = {(x - sm) / sqrt(sx ** 2 + sm_tot ** 2):+.2f} sigma")

    print("3. Tower term from data")
    x, sx = S2EFF_LISTING
    bounds = {}
    for label, fn, names in (("de Vries W mass", s2eff_devries, SM_NAMES + ["GZ"]),
                             ("measured W mass", lambda r: s2eff_from_mw(r.MW, r), SM_NAMES + ["MW"])):
        v, e = propagate(fn, p, names)
        err = sqrt(e ** 2 + th ** 2 + sx ** 2) / v
        d = x / v - 1
        limit = bounds[label] = upper_limit(d, err)
        print(f"   {label}: predicted angle {v:.6f}, d = ({1e4 * d:+.1f} +- {1e4 * err:.1f})e-4, "
              f"d < {1e4 * limit:.1f}e-4 (95%, d >= 0)")
    limit = max(bounds.values())                     # on d; N eps follows from d(N eps)
    mu = sqrt(p.MZ ** 2 / f(J_Z))
    g2 = 4 * sqrt(2) * p.GF * p.MW ** 2
    print(f"   mu = {mu:.1f} GeV, g^2 = 4 sqrt2 G_F M_W^2 = {g2:.4f}")
    for N in (6, 8, 20, 60):
        total = brentq(lambda t: tower_term(J_W, N, t / N) - limit, limit, 2 * limit)
        eps = total / N
        loose = N * g2 / (16 * pi ** 2)
        print(f"   N = {N:2d}, d = {limit:.2e}, N eps = {total:.2e}: first heavy photon {lightest_tower_mass(N, eps, mu):6.0f} GeV"
              f" (bound {2 * mu / (sqrt(eps) * (2 * N + 1)):5.0f}, estimate {2 * mu / sqrt(eps) * sin(pi / (4 * N + 2)):5.0f});"
              f" site coupling^2 = {g2 / eps:.0f}; with coupling^2 <= 16 pi^2: N eps >= {loose:.4f},"
              f" angle shift >= {dv * tower_term(J_W, N, loose / N):.4f}")

    print("4. Current angle equal to the pole angle")
    required, req_err = propagate(tower_term_for_pole_angle, p, SM_NAMES + ["GZ", "GF", "alpha_inv"])
    mwbar, mzbar = sm_reference(p)[1], pole_from_running(p.MZ, p.GZ)
    dmw = sqrt(MW_TH ** 2 + 0.0005 ** 2)
    slope = (delta_rbar(mwbar + dmw, mzbar, p) - delta_rbar(mwbar - dmw, mzbar, p)) / 2
    err = sqrt(req_err ** 2 + (slope / (1 + drbar_sm(p))) ** 2)
    print(f"   s_theta^2 = 1 - x_+(3/4)/x_+(2) needs d = ({1e3 * required:.2f} +- {1e3 * err:.2f})e-3; "
          f"the chain gives d >= 0 ({required / err:.1f} sigma)")
    s2 = (1 - f(J_W) / f(J_Z)) / (1 + required)
    rho = J_W / ((1 - s2) * J_Z)
    w = 1.5 * (1 - rho)
    print(f"   at d = 0 and the de Vries W mass: s_theta^2 = {s2:.5f} (1 - C* = {1 - f(J_W) / f(J_Z):.5f}), "
          f"rho_H = {rho:.5f}, v4^2/v2^2 = {w / 9 / (1 - w):.5f}")

    print("5. Parameter count")
    c_star = f(J_W) / f(J_Z)
    print(f"   custodial and de Vries relations together: g'^2/g^2 = {1 / c_star - 1:.5f}; "
          f"rho_H for the custodial relation = {compensating_rho(c_star, J_Z):.5f}, below c^2 = {c_star:.5f}")
    top, par = propagate(top_mass_from_relation, p, ["mH", "alphas", "dalpha_had", "MZ", "GZ"])
    slope = sm_reference(replace(p, mt=p.mt + 0.5))[0] - sm_reference(replace(p, mt=p.mt - 0.5))[0]
    err = sqrt(par ** 2 + (dmw / slope) ** 2)
    print(f"   top mass fixed by the relation in the Standard Model: {top:.2f} +- {err:.2f} GeV, "
          f"measured {p.mt} +- {p.mt_err} ({(top - p.mt) / sqrt(err ** 2 + p.mt_err ** 2):.1f} sigma)")

    print("6. Mixed electroweak-QCD term O(alpha^2 alpha_s), absent from the fit formula")
    sep = devries_mw(p) - sm_reference(p)[0] - MW_MIXED
    par_mw = propagate(lambda q: devries_mw(q) - sm_reference(q)[0], p, SM_NAMES + ["GZ"])[1]
    left = sqrt(MW_TH ** 2 - 0.003 ** 2)
    print(f"   Standard Model W mass {sm_reference(p)[0] + MW_MIXED:.4f} GeV; separation {1e3 * sep:.1f} MeV, error "
          f"{1e3 * sqrt(par_mw ** 2 + MW_TH ** 2 + 0.0005 ** 2):.1f} MeV, or {1e3 * sqrt(par_mw ** 2 + left ** 2 + 0.0005 ** 2):.1f} MeV "
          f"if its 3 MeV estimate is removed; top mass {top_mass_from_relation(p, MW_MIXED):.1f} GeV; "
          f"T = {2 * sep / devries_mw(p) * (c2 - s2) / (alpha_z * c2):.3f}")
    print("7. Interior quartet and tree unitarity")
    cap = quartet_unitarity_coupling()
    for N in (1, 2, 6):
        total = N * g2 / cap
        d = tower_term(J_W, N, total / N)
        print(f"   N = {N}: site coupling^2 <= {cap:.2f} needs N eps >= {total:.2f}, d = {d:.2f}, angle {dv * (1 + d):.3f}")


if __name__ == "__main__":
    main()
