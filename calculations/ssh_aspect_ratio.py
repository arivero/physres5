#!/usr/bin/env python3
"""Checks for the Marchenko--Pastur aspect-ratio family of the positive chain.

Language: Python 3 (numpy, scipy).  Companion to the section
"Aspect-ratio family" of notes/positive_finite_chain.md (issue #3).

Conventions.  On the half-line, S e_n = e_{n+1}, D = I + sqrt(g) S and
T = D D^T.  The boundary vector is e_0.  The normalized response is
f_g(J) = int J/(J+t) dmu_g(t) = J <e_0,(T+J)^{-1} e_0>, which obeys
g f^2 + (J+1-g) f - J = 0 with the root that tends to one at large J.
"""
from __future__ import annotations

import numpy as np
from scipy import integrate, linalg, optimize

J_W, J_Z = 0.75, 2.0
# Descriptive PDG 2026 pole-ratio input, manuscript Eq. (spole-current-input).
S2_POLE, S2_POLE_ERR = 0.2233064, 0.0001550


def f_closed(J, g):
    """Physical root of g f^2 + (J+1-g) f - J = 0 (f -> 1 as J -> infinity)."""
    b = J + 1.0 - g
    return (-b + np.sqrt(b * b + 4.0 * g * J)) / (2.0 * g)


def f_mp_integral(J, g):
    """Integral of J/(J+t) against the Marchenko--Pastur law, atom included."""
    a, b = (1 - np.sqrt(g)) ** 2, (1 + np.sqrt(g)) ** 2

    def rho(t):
        return np.sqrt(max((b - t) * (t - a), 0.0)) / (2 * np.pi * g * t)

    val, _ = integrate.quad(lambda t: J / (J + t) * rho(t), a, b, limit=400)
    return val + max(0.0, 1.0 - 1.0 / g)


def angle(g, jw=J_W, jz=J_Z):
    return 1.0 - f_closed(jw, g) / f_closed(jz, g)


def T_trunc(g, N):
    """Square truncation D_N D_N^T on sites 0..N (an SSH chain of 2N+2 sites)."""
    D = np.eye(N + 1) + np.sqrt(g) * np.eye(N + 1, k=-1)
    return D @ D.T


def boundary_measure(M):
    w, v = linalg.eigh(M)
    return w, v[0] ** 2


def response_from_measure(J, w, wt):
    return float(np.sum(wt * J / (J + w)))


def dtn_response(J, g, n_int):
    """1 - <e_1,(B_g + J)^{-1} e_1> for the chain
    |u0-u1|^2 + sum_{n=1}^{n_int-1} |u_{n+1} - sqrt(g) u_n|^2 + J sum |u_n|^2
    with n_int interior sites and a free far end."""
    B = (1 + g) * np.eye(n_int) - np.sqrt(g) * (np.eye(n_int, k=1) + np.eye(n_int, k=-1))
    B[-1, -1] = 1.0
    rhs = np.zeros(n_int)
    rhs[0] = 1.0
    return 1.0 - linalg.solve(B + J * np.eye(n_int), rhs)[0]


def ssh_hamiltonian(bonds):
    n = len(bonds) + 1
    H = np.zeros((n, n))
    for k, b in enumerate(bonds):
        H[k, k + 1] = H[k + 1, k] = b
    return H


def reflection_symmetric(bonds):
    return bool(np.allclose(bonds, bonds[::-1]))


def half_line_pole(J, g, eps):
    """Root of (g-eps) z^2 + (J+1-g+eps) z - J = 0 on the physical branch."""
    t_b = -((1 - np.sqrt(g)) ** 2)  # bottom of the interior band of D^T D

    def h(z):
        return f_branch(J - eps * z, g) - z

    zmax = (J - t_b) / eps
    if h(zmax * (1 - 1e-12)) > 0:
        return None
    return optimize.brentq(h, 0.0, zmax * (1 - 1e-12), xtol=1e-15)


def f_branch(t, g):
    """1 - <e_0,(D^T D + t)^{-1} e_0> on the half-line, analytic for t > -lambda_min."""
    a = 1.0 + g + t
    disc = a * a - 4.0 * g
    gt = (a - np.sqrt(disc)) / (2.0 * g)  # decaying tail resolvent
    return 1.0 - gt


def f_branch_prime(t, g):
    a = 1.0 + g + t
    return (a / np.sqrt(a * a - 4.0 * g) - 1.0) / (2.0 * g)


def finite_chain_poles(J, g, eps, n_int, lowest=None):
    """Generalized eigenvalues of A v = z K v for the kinetic chain.

    K^{-1/2} A K^{-1/2} is tridiagonal; returns eigenvalues and boundary weights."""
    diag = np.empty(n_int + 1)
    diag[0] = 1.0
    diag[1:] = (1.0 + g + J) / eps
    diag[-1] = (1.0 + J) / eps  # free far end
    off = np.empty(n_int)
    off[0] = -1.0 / np.sqrt(eps)
    off[1:] = -np.sqrt(g) / eps
    if lowest is None:
        w, v = linalg.eigh_tridiagonal(diag, off)
    else:
        w, v = linalg.eigh_tridiagonal(diag, off, select="i", select_range=(0, lowest - 1))
    return w, v[0] ** 2


def main() -> None:
    print("1. Response values (closed form | MP integral):")
    for g in (0.5, 1.0, 2.0):
        print(
            f"  g={g}: f(3/4)={f_closed(J_W, g):.10f}|{f_mp_integral(J_W, g):.10f}  "
            f"f(2)={f_closed(J_Z, g):.10f}|{f_mp_integral(J_Z, g):.10f}  angle={angle(g):.6f}"
        )
    print("2. Small-J asymptotics f(J) at J=1e-6:")
    for g in (0.5, 1.0, 2.0):
        J = 1e-6
        print(f"  g={g}: f={f_closed(J, g):.6e}  J/(1-g)={J / (1 - g) if g < 1 else float('nan'):.6e}"
              f"  sqrt(J)={np.sqrt(J):.6e}  1-1/g={1 - 1 / g:.6e}")
    print("3. Truncated chain T_N (N=400): response error, smallest eigenvalue, slope sum g^k:")
    for g in (0.5, 1.0, 2.0):
        w, wt = boundary_measure(T_trunc(g, 400))
        errs = [response_from_measure(J, w, wt) - f_closed(J, g) for J in (J_W, J_Z)]
        print(f"  g={g}: err={errs[0]:.2e},{errs[1]:.2e} lam_min={w[0]:.3e} "
              f"first moment={np.sum(wt * w):.12f} second moment={np.sum(wt * w * w):.12f}")
    for g in (2.0, 4.0):
        w, v = linalg.eigh(T_trunc(g, 300))
        print(f"  edge mode g={g}: lam={w[0]:.1e} boundary weight={v[0, 0] ** 2:.12f} 1-1/g={1 - 1 / g:.12f}")
    for g, N in ((0.5, 10), (1.0, 10), (2.0, 10)):
        w, wt = boundary_measure(T_trunc(g, N))
        print(f"  slope <e0,T_N^-1 e0> g={g},N={N}: {np.sum(wt / w):.10f} vs {sum(g ** k for k in range(N + 1)):.10f}")
    print("4. DtN chain equals the resolvent response:")
    for g in (0.5, 1.0, 2.0):
        for N in (5, 30):
            a = dtn_response(J_W, g, N + 1)
            w, wt = boundary_measure(T_trunc(g, N))
            print(f"  g={g},N={N}: DtN={a:.14f} resolvent={response_from_measure(J_W, w, wt):.14f}")
    print("5. Bond exchange: normalized swapped termination gives f_{1/g}:")
    for g in (0.5, 2.0):
        N = 600
        D = np.sqrt(g) * np.eye(N + 1) + np.eye(N + 1, k=-1)
        w, wt = boundary_measure(D @ D.T / g)
        print(f"  g={g}: swapped f(3/4)={response_from_measure(J_W, w, wt):.10f} f_(1/g)(3/4)={f_closed(J_W, 1 / g):.10f}")
    print("6. Finite reflection symmetry: odd chains A..A, even chains A..B:")
    for g in (0.5, 1.0, 2.0):
        v, w_ = 1.0, np.sqrt(g)
        odd = [v, w_] * 4
        even = [v, w_] * 4 + [v]
        print(f"  g={g}: odd symmetric={reflection_symmetric(odd)} even symmetric={reflection_symmetric(even)}")
        H = ssh_hamiltonian(odd)
        ev, vec = linalg.eigh(H)
        k = np.argmin(abs(ev))
        print(f"    odd chain zero mode e_0 weight={vec[0, k] ** 2:.10f} "
              f"formula={(1 - 1 / g) / (1 - g ** -5) if g != 1 else 1 / 5:.10f}")
    print("7. Angle monotone in g and fitted aspect ratio:")
    gs = np.linspace(0.05, 5, 2000)
    print(f"  strictly decreasing on [0.05,5]: {bool(np.all(np.diff(angle(gs)) < 0))}")
    gfit = optimize.brentq(lambda g: angle(g) - S2_POLE, 0.5, 2.0)
    dg = 1e-6
    slope = (angle(1 + dg) - angle(1 - dg)) / (2 * dg)
    print(f"  d angle/d g at g=1 = {slope:.6f}")
    print(f"  g_fit = {gfit:.6f} +- {S2_POLE_ERR / abs(slope):.6f}")
    print("8. Kinetic scan: half-line pole, residue, large-eps exponents:")
    for g in (0.5, 1.0):
        for eps in (0.1, 1.0, 100.0, 1000.0):
            z = half_line_pole(J_W, g, eps)
            t = J_W - eps * z
            Z = 1 / (1 + eps * f_branch_prime(t, g))
            quad = (g - eps) * z * z + (J_W + 1 - g + eps) * z - J_W
            w, wt = finite_chain_poles(J_W, g, eps, 40000, lowest=1)
            print(f"  g={g},eps={eps}: z={z:.10f} chain={w[0]:.10f} Z={Z:.6e} chain Z={wt[0]:.6e} quad={quad:.1e}"
                  f"  eps^2 Z/(2J)={eps ** 2 * Z / (2 * J_W):.4f}  eps Z/(1-g)={eps * Z / (1 - g) if g < 1 else float('nan'):.4f}")
    g = 2.0
    eps_c = (J_W + (np.sqrt(g) - 1) ** 2) / (1 - 1 / np.sqrt(g))
    print(f"  g=2: eps_c={eps_c:.6f}")
    for eps in (0.5 * eps_c, 0.99 * eps_c, 1.01 * eps_c, 2 * eps_c):
        z = half_line_pole(J_W, g, eps)
        w, wt = finite_chain_poles(J_W, g, eps, 2000)
        k = int(np.argmax(wt))
        edge = (J_W + (np.sqrt(g) - 1) ** 2) / eps
        zs = "none" if z is None else f"{z:.8f}"
        print(f"    eps={eps:.4f}: half-line pole={zs} chain max-weight level={w[k]:.8f} weight={wt[k]:.3e} "
              f"continuum edge={edge:.8f} far-end mode={w[0]:.8f} (weight {wt[0]:.1e})")
    print("9. J=0 residue on the half line for g<1: (1-g)/(1-g+eps):")
    for g, eps in ((0.5, 0.3), (0.8, 0.1)):
        w, wt = finite_chain_poles(0.0, g, eps, 2000, lowest=1)
        print(f"  g={g},eps={eps}: z0={w[0]:.2e} Z0={wt[0]:.10f} formula={(1 - g) / (1 - g + eps):.10f}")


if __name__ == "__main__":
    main()
