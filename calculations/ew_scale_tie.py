#!/usr/bin/env python3
"""Electroweak input map for the archived physres6 scale tie (issue #4).

Language: Python 3 (standard library only).

Tree-level matching with M_W^2/M_Z^2 = a/b and g^2 = zeta*a*b gives
    alpha_tree = zeta a (b-a) / (4 pi),   G_F,tree = zeta b^2 / (4 sqrt2 Mzbar^2),
so the electromagnetic and muon-decay inputs give
    zeta_e  = 4 pi alpha(0) / (a (b-a)),   zeta_mu = 4 sqrt2 G_F Mzbar^2 / b^2,
and 1 + Delta rbar_req = zeta_mu / zeta_e  (HEPfit complex-pole convention).

HEPfit is not installed here.  The SM reference follows HEPfit's
APPROXIMATEFORMULA chain (StandardModel.cpp: Mw, MwbarFromMw, Mzbar, DeltaRbar;
EWSMApproximateFormulae.cpp: Mw), ported from HEPfit master 3136a21 and the
Awramik--Czakon--Freitas--Weiglein parametrization, hep-ph/0311148v2.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from math import log, pi, sqrt

A = (sqrt(0.75 ** 2 + 3.0) - 0.75) / 2.0  # x_+(3/4)
B = (sqrt(4.0 + 8.0) - 2.0) / 2.0          # x_+(2)
DALPHA_LEPT = 0.031497687                   # Delta alpha_lept(M_Z^2), three loops (Steinhauser 1998)


@dataclass(frozen=True)
class Inputs:
    GF: float = 1.1663787e-5        # GeV^-2
    GF_err: float = 0.0000006e-5
    alpha_inv: float = 137.035999177
    alpha_inv_err: float = 0.000000021
    MZ: float = 91.1879             # running-width (BW) Z mass, PDG 2025 and 2026 listings
    MZ_err: float = 0.0020
    GZ: float = 2.4955
    GZ_err: float = 0.0023
    MW: float = 80.3625             # running-width W mass, PDG 2026 evaluation (held out of the SM prediction)
    MW_err: float = 0.0077
    GW: float = 2.14
    GW_err: float = 0.05
    # SM-prediction inputs (HEPfit 2022 table of arXiv:2204.04204, except where reset).
    mt: float = 171.79
    mt_err: float = 0.38
    mH: float = 125.21
    mH_err: float = 0.12
    alphas: float = 0.1177
    alphas_err: float = 0.0010
    dalpha_had: float = 0.02766
    dalpha_had_err: float = 0.00010


FROZEN = Inputs(GF=1.1663787e-5, alpha_inv=137.035999, MZ=91.1876, GZ=2.4952)
HEPFIT2022 = Inputs(MZ=91.1875, MZ_err=0.0021)
PDG2025 = Inputs(mt=172.57, mt_err=0.29, mH=125.20, mH_err=0.11, MW=80.3692, MW_err=0.0133)
PDG2026 = Inputs(mt=172.60, mt_err=0.27, mH=125.13, mH_err=0.11)
HEPFIT2021 = Inputs(mt=172.58, mt_err=0.45, mH=125.21, mH_err=0.12, MZ=91.1875, MZ_err=0.0021)


def pole_from_running(M: float, G: float) -> float:
    """Exact running-width -> complex-pole mass map, manuscript Eq. (bw-pole-mass-width)."""
    return M / sqrt(1.0 + (G / M) ** 2)


def zetas(p: Inputs):
    alpha = 1.0 / p.alpha_inv
    mzbar = pole_from_running(p.MZ, p.GZ)
    zeta_e = 4.0 * pi * alpha / (A * (B - A))
    zeta_mu = 4.0 * sqrt(2.0) * p.GF * mzbar ** 2 / B ** 2
    return mzbar, zeta_e, zeta_mu, zeta_mu / zeta_e - 1.0


def tree_predictions(zeta: float, p: Inputs):
    mzbar = pole_from_running(p.MZ, p.GZ)
    return zeta * A * (B - A) / (4 * pi), zeta * B ** 2 / (4 * sqrt(2.0) * mzbar ** 2)


# --- HEPfit APPROXIMATEFORMULA chain -------------------------------------------------

def alphas_run(mu: float, p: Inputs) -> float:
    """Two-loop five-flavour running from M_Z (adequate for the W-width factor)."""
    nf = 5
    b0 = (33 - 2 * nf) / (12 * pi)
    b1 = (153 - 19 * nf) / (24 * pi ** 2)
    L = log(mu ** 2 / p.MZ ** 2)
    a0 = p.alphas
    a1 = a0 / (1 + b0 * a0 * L)
    return a1 * (1 - b1 / b0 * a1 * log(1 + b0 * a0 * L))


def mw_amw(p: Inputs) -> float:
    """EWSMApproximateFormulae::Mw(), 100 GeV <= mH <= 1 TeV branch."""
    Mw0, c1, c2, c3, c4, c5 = 80.3779, 0.05263, 0.010239, 0.000954, -0.000054, 1.077
    c6, c7, c8, c9, c10, c11 = 0.5252, 0.0700, 0.004102, 0.000111, 0.0774, 115.0
    dH = log(p.mH / 100.0)
    dh = (p.mH / 100.0) ** 2
    dt = (p.mt / 174.3) ** 2 - 1.0
    dZ = p.MZ / 91.1875 - 1.0
    dalphae = (DALPHA_LEPT + p.dalpha_had) / 0.05907 - 1.0
    dalphas = p.alphas / 0.119 - 1.0
    return (Mw0 - c1 * dH - c2 * dH * dH + c3 * dH ** 4 + c4 * (dh - 1.0) - c5 * dalphae
            + c6 * dt - c7 * dt * dt - c8 * dH * dt + c9 * dh * dt - c10 * dalphas + c11 * dZ)


def mw_tree(p: Inputs) -> float:
    ale = 1.0 / p.alpha_inv
    return p.MZ / sqrt(2.0) * sqrt(1.0 + sqrt(1.0 - 4.0 * pi * ale / sqrt(2.0) / p.GF / p.MZ ** 2))


def mzbar_hepfit(p: Inputs) -> float:
    """StandardModel::Mzbar(): tree-level Z width, first-order mass shift."""
    G0 = p.GF * p.MZ ** 3 / 24.0 / sqrt(2.0) / pi
    s2 = 1.0 - mw_tree(p) ** 2 / p.MZ ** 2
    Gz = 6.0 * G0
    Gz += 3.0 * G0 * ((1.0 - 4.0 * s2) ** 2 + 1.0)
    Gz += 6.0 * G0 * ((1.0 - 8.0 / 3.0 * s2) ** 2 + 1.0) * (1.0 + p.alphas / pi)
    Gz += 9.0 * G0 * ((1.0 - 4.0 / 3.0 * s2) ** 2 + 1.0) * (1.0 + p.alphas / pi)
    return p.MZ - Gz * Gz / 2.0 / p.MZ


def mwbar_from_mw(mw: float, p: Inputs) -> float:
    """StandardModel::MwbarFromMw(): SM W width with alpha_s(M_W)."""
    Gw = 3.0 * p.GF * mw ** 3 / 2.0 / sqrt(2.0) / pi * (1.0 + 2.0 * alphas_run(mw, p) / 3.0 / pi)
    return mw - Gw * Gw / 2.0 / mw


def delta_rbar(mwbar: float, mzbar: float, p: Inputs) -> float:
    s2 = 1.0 - mwbar ** 2 / mzbar ** 2
    return sqrt(2.0) * p.GF * s2 * mwbar ** 2 / pi * p.alpha_inv - 1.0


def sm_reference(p: Inputs):
    mw = mw_amw(p)
    mwbar = mwbar_from_mw(mw, p)
    mzbar = mzbar_hepfit(p)
    return mw, mwbar, mzbar, delta_rbar(mwbar, mzbar, p)


def devries_mwbar(p: Inputs) -> float:
    return pole_from_running(p.MZ, p.GZ) * sqrt(A / B)


def devries_mw(p: Inputs) -> float:
    """Running-width W mass of the de Vries ratio, converted with the SM W width."""
    mb = devries_mwbar(p)
    gw = 3.0 * p.GF * mb ** 3 / 2.0 / sqrt(2.0) / pi * (1.0 + 2.0 * alphas_run(mb, p) / 3.0 / pi)
    return mb + gw ** 2 / 2.0 / mb


def propagate(fn, p: Inputs, names):
    """Linear uncorrelated error propagation by central differences."""
    base = fn(p)
    var = 0.0
    for n in names:
        err = getattr(p, n + "_err")
        h = err * 1e-3
        up = fn(replace(p, **{n: getattr(p, n) + h}))
        dn = fn(replace(p, **{n: getattr(p, n) - h}))
        var += ((up - dn) / (2 * h) * err) ** 2
    return base, sqrt(var)


def main() -> None:
    print(f"a = x+(3/4) = {A:.10f}, b = x+(2) = {B:.10f}, a/b = {A / B:.10f}")
    mzbar, ze, zm, dr = zetas(FROZEN)
    print("1. Frozen convention check (issue #4 inputs):")
    print(f"   Mzbar = {mzbar:.5f} GeV, zeta_e = {ze:.6f}, zeta_mu = {zm:.6f}, Drbar_req = {dr:.6f}")
    p = Inputs()
    print("   PDG 2026 W/Z inputs with error propagation (uncorrelated):")
    for label, fn, names in (
        ("Mzbar", lambda q: zetas(q)[0], ["MZ", "GZ"]),
        ("zeta_e", lambda q: zetas(q)[1], ["alpha_inv"]),
        ("zeta_mu", lambda q: zetas(q)[2], ["GF", "MZ", "GZ"]),
        ("Drbar_req", lambda q: zetas(q)[3], ["GF", "alpha_inv", "MZ", "GZ"]),
    ):
        v, e = propagate(fn, p, names)
        print(f"   {label} = {v:.7f} +- {e:.7f}")
    print("   HEPfit first-order Mzbar with measured width:",
          f"{p.MZ - p.GZ ** 2 / 2 / p.MZ:.6f} vs exact {pole_from_running(p.MZ, p.GZ):.6f}")

    print("2. SM reference, HEPfit APPROXIMATEFORMULA chain:")
    mw, mwbar, mzb, drs = sm_reference(HEPFIT2022)
    print(f"   HEPfit-2022 inputs: M_W(SM) = {mw:.4f} GeV; published HEPfit full prediction 80.3496 +- 0.0057,"
          f" indirect 80.3499 +- 0.0056 (arXiv:2204.04204 Table II)")
    print(f"   HEPfit-2021 inputs: M_W(SM) = {sm_reference(HEPFIT2021)[0]:.4f} GeV; published prediction"
          f" 80.3545 +- 0.0057 (arXiv:2112.07274 Table I)")
    names = ["mt", "mH", "alphas", "dalpha_had", "MZ"]
    for label, q in (("HEPfit-2022 inputs, M_Z=91.1875", HEPFIT2022),
                     ("same, M_Z=91.1879 (PDG 2026)", Inputs()),
                     ("PDG 2025 m_t, m_H, M_Z", PDG2025),
                     ("PDG 2026 m_t, m_H, M_Z", PDG2026)):
        v, e = propagate(lambda r: sm_reference(r)[0], q, names)
        mw, mwbar, mzb, drs = sm_reference(q)
        dv, de = propagate(lambda r: sm_reference(r)[3], q, names)
        print(f"   [{label}] M_W = {v:.4f} +- {e:.4f} (param.) +- 0.0005 (formula) GeV; "
              f"Mwbar = {mwbar:.4f}; Mzbar(HEPfit) = {mzb:.4f}; Drbar_SM = {dv:.6f} +- {de:.6f}")

    print("3. Comparison (held-out M_W; common measured-width Mzbar):")
    q = PDG2026
    sm_names = ["mt", "mH", "alphas", "dalpha_had", "MZ"]
    req, req_err = propagate(lambda r: zetas(r)[3], q, ["GF", "alpha_inv", "MZ", "GZ"])

    def drs_common(r):
        return delta_rbar(sm_reference(r)[1], pole_from_running(r.MZ, r.GZ), r)

    drs, drs_par = propagate(drs_common, q, sm_names + ["GZ"])
    mw, mwbar, mzb, drs_hepfit = sm_reference(q)
    h = 1e-4
    slope = (delta_rbar(mwbar + h, pole_from_running(q.MZ, q.GZ), q)
             - delta_rbar(mwbar - h, pole_from_running(q.MZ, q.GZ), q)) / (2 * h)
    th = abs(slope) * sqrt(0.004 ** 2 + 0.0005 ** 2)   # HEPfit delta_th M_W = 4 MeV, formula 0.5 MeV
    _, diff_par = propagate(lambda r: zetas(r)[3] - drs_common(r), q,
                            sm_names + ["GZ", "GF", "alpha_inv"])  # shared M_Z, G_Z, G_F, alpha correlated
    tot = sqrt(diff_par ** 2 + th ** 2)
    print(f"   dDrbar/dMwbar = {slope:.5f} per GeV")
    print(f"   Drbar_req = {req:.6f} +- {req_err:.6f}")
    print(f"   Drbar_SM  = {drs:.6f} +- {drs_par:.6f} (param.) +- {th:.6f} (theory)"
          f"   [HEPfit internal tree-width Mzbar: {drs_hepfit:.6f}]")
    print(f"   Drbar_req - Drbar_SM = {req - drs:.6f} +- {tot:.6f}  ({(req - drs) / tot:.2f} sigma)")
    mwbar_dv = devries_mwbar(q)
    mw_dv_running = devries_mw(q)
    mwbar_exp = pole_from_running(q.MW, q.GW)
    dr_exp = delta_rbar(mwbar_exp, pole_from_running(q.MZ, q.GZ), q)
    _, mw_par = propagate(lambda r: sm_reference(r)[0], q, sm_names)
    sm_tot = sqrt(mw_par ** 2 + 0.004 ** 2 + 0.0005 ** 2)
    print(f"   Mwbar: de Vries {mwbar_dv:.4f} +- {sqrt(A / B) * 0.0020:.4f}; SM {mwbar:.4f}; "
          f"measured {mwbar_exp:.4f} +- {q.MW_err:.4f}")
    print(f"   M_W running width: de Vries {mw_dv_running:.4f}; SM {mw:.4f} +- {sm_tot:.4f}; "
          f"measured {q.MW:.4f} +- {q.MW_err:.4f}")

    def separation(r):
        return devries_mw(r) - sm_reference(r)[0]

    _, dv_err = propagate(devries_mw, q, ["MZ", "GZ", "alphas"])
    _, dvsm_par = propagate(separation, q, sm_names + ["GZ"])
    dvsm_tot = sqrt(dvsm_par ** 2 + 0.004 ** 2 + 0.0005 ** 2)
    print(f"   pulls: measured - SM = {(q.MW - mw) / sqrt(sm_tot ** 2 + q.MW_err ** 2):.2f} sigma; "
          f"measured - de Vries = {(q.MW - mw_dv_running) / sqrt(q.MW_err ** 2 + dv_err ** 2):.2f} sigma; "
          f"de Vries - SM = {mw_dv_running - mw:.4f} +- {dvsm_tot:.4f} GeV "
          f"({(mw_dv_running - mw) / dvsm_tot:.2f} sigma, shared M_Z correlated)")
    print(f"   Drbar from measured M_W = {dr_exp:.6f}")
    print("   error of (de Vries - SM) by source, MeV: "
          + ", ".join(f"{n} {1e3 * propagate(separation, q, [n])[1]:.2f}" for n in sm_names + ["GZ"])
          + f"; parametric {1e3 * dvsm_par:.2f}; missing orders 4.00, formula 0.50; total {1e3 * dvsm_tot:.2f}")
    for label, orders, scale in (("now", 4.0, 1.0), ("missing orders 1 MeV", 1.0, 1.0),
                                 ("missing orders 1 MeV, dalpha_had error halved", 1.0, 0.5)):
        had = propagate(separation, q, ["dalpha_had"])[1]
        th_mev = 1e3 * sqrt(dvsm_par ** 2 - had ** 2 * (1 - scale ** 2) + (orders / 1e3) ** 2 + 0.0005 ** 2)
        sep = 1e3 * (mw_dv_running - mw)
        room = (sep / 3) ** 2 - th_mev ** 2
        print(f"   {label}: theory error {th_mev:.2f} MeV; separation at the present experimental error "
              f"{sep / sqrt(th_mev ** 2 + (1e3 * q.MW_err) ** 2):.2f} sigma; "
              f"3 sigma needs an experimental error of {sqrt(room):.1f} MeV" if room > 0 else
              f"   {label}: theory error {th_mev:.2f} MeV; 3 sigma out of reach")

    print("4. Scale-tie control: tree predictions over measured inputs")
    for zeta in (0.9, 1.0, 1.1):
        al, gf = tree_predictions(zeta, q)
        r_e = al * q.alpha_inv
        r_mu = gf / q.GF
        print(f"   zeta={zeta}: alpha_tree/alpha(0) = {r_e:.6f}, GF_tree/GF = {r_mu:.6f}, "
              f"(GF_tree/GF)/(alpha_tree/alpha) = {r_mu / r_e:.9f}, 1/(1+Drbar_req) = {1 / (1 + req):.9f}")
    print(f"   alpha_tree(zeta=1)^-1 = {4 * pi / (A * (B - A)):.4f}")


if __name__ == "__main__":
    main()
