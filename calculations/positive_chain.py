#!/usr/bin/env python3
"""Checks for the positive finite-chain realization of x_+(J) (issue #2).

Language: Python 3 (numpy, scipy).  Companion to notes/positive_finite_chain.md.

Chain: boundary field u_0 = q with kinetic weight 1, interior u_1..u_N with
kinetic weight eps, potential sum_{n=1}^N |u_n-u_{n-1}|^2 + J sum_{n=1}^N |u_n|^2,
free far end.  Dimensionless mass matrix H = K^{-1/2} A K^{-1/2}.
"""
from __future__ import annotations

import numpy as np
from scipy import linalg, optimize

J_W, J_Z = 0.75, 2.0


def f(J):
    return (np.sqrt(J * J + 4.0 * J) - J) / 2.0


def fprime(J):
    return (1.0 - f(J)) / (J + 2.0 * f(J))


def r(t):
    return 1.0 - f(t)


def F_closed(t, N):
    t = np.maximum(t, 0.0)  # guards rounding at the endpoint t = 0
    rr = r(t)
    return f(t) * (1 - rr ** (2 * N)) / (1 + rr ** (2 * N + 1))


def interior_B(N):
    B = 2.0 * np.eye(N) - np.eye(N, k=1) - np.eye(N, k=-1)
    B[-1, -1] = 1.0
    return B


def F_schur(t, N):
    e1 = np.zeros(N)
    e1[0] = 1.0
    return 1.0 - linalg.solve(interior_B(N) + t * np.eye(N), e1)[0]


def static_profile(t, N):
    rr = r(t)
    n = np.arange(N + 1)
    return (rr ** n + rr ** (2 * N + 1 - n)) / (1 + rr ** (2 * N + 1))


def H_matrix(J, N, eps):
    A = np.zeros((N + 1, N + 1))
    A[0, 0] = 1.0
    A[0, 1] = A[1, 0] = -1.0
    A[1:, 1:] = interior_B(N) + J * np.eye(N)
    k = np.array([1.0] + [eps ** -0.5] * N)
    return A * np.outer(k, k)


def spectrum(J, N, eps):
    w, v = linalg.eigh(H_matrix(J, N, eps))
    return w, v[0] ** 2


def light_pole(J, N, eps):
    return optimize.brentq(lambda z: F_closed(J - eps * z, N) - z, 0.0, J / eps, xtol=1e-15)


def half_line_pole(J, eps):
    return 2 * J / (J + eps + np.sqrt((J - eps) ** 2 + 4 * J))


def angle(zw, zz):
    return 1.0 - zw / zz


def main() -> None:
    np.set_printoptions(precision=10)
    print("1. Static response: closed form vs Schur complement, error bound, envelope derivative")
    for N in (1, 3, 10):
        for t in (0.0, 0.3, 0.75, 2.0):
            Fc = F_closed(t, N) if t > 0 else 0.0
            Fs = F_schur(t, N)
            err = f(t) - Fc
            u = static_profile(t, N) if t > 0 else np.ones(N + 1)
            h = 1e-6
            dF = (F_schur(t + h, N) - F_schur(max(t - h, 0), N)) / (h + min(h, t)) if t > 0 else (F_schur(h, N)) / h
            print(f"  N={N:2d} t={t}: F={Fc:.12f} schur={Fs:.12f} f-F={err:.3e} <= 1/(N+1)={1 / (N + 1):.3f}"
                  f"  F'={dF:.6f} sum u^2={np.sum(u[1:] ** 2):.6f}")
    print(f"  N=1 identity: F_1(0.75)={F_closed(0.75, 1):.12f}, t/(1+t)={0.75 / 1.75:.12f}")

    print("2. Pole equation, residue and uniform bound")
    for N, eps in ((4, 0.05), (16, 16.0 ** -3), (64, 64.0 ** -3)):
        worst = 0.0
        for J in np.concatenate([[0.0], np.geomspace(1e-8, 1e3, 200)]):
            w, wt = spectrum(J, N, eps)
            z = w[0]
            worst = max(worst, f(J) - z)
            assert f(J) - z >= -1e-12
            if J > 0:
                zp = light_pole(J, N, eps)
                assert abs(zp - z) < 1e-9
                t = J - eps * zp
                Zf = 1.0 / (1.0 + eps * (F_closed(t + 1e-7, N) - F_closed(t - 1e-7, N)) / 2e-7) if t > 1e-6 else None
                if Zf is not None:
                    assert abs(Zf - wt[0]) < 1e-5
            assert 1 / (1 + N * eps) - 1e-12 <= wt[0] <= 1 + 1e-12
        heavy = min(spectrum(J, N, eps)[0][1] for J in (0.0, 0.75, 2.0))
        print(f"  N={N} eps={eps:.3e}: max_J (f-z0)={worst:.3e} <= 1/(N+1)+N eps={1 / (N + 1) + N * eps:.3e};"
              f" min heavy level={heavy:.4e} >= 4 sin^2(pi/(4N+2))/eps={4 * np.sin(np.pi / (4 * N + 2)) ** 2 / eps:.4e}")
    for N in (4, 7):
        lam = np.sort(linalg.eigvalsh(interior_B(N)))[0]
        print(f"  lambda_min(B_{N}(0))={lam:.12f}  4 sin^2(pi/(4N+2))={4 * np.sin(np.pi / (4 * N + 2)) ** 2:.12f}")

    print("3. Zero mode at J=0: residue 1/(1+N eps); joint limit eps=N^-3 versus fixed eps=0.01")
    for N in (10, 100, 1000):
        for eps, label in ((N ** -3.0, "N^-3"), (0.01, "0.01")):
            w, wt = spectrum(0.0, N, eps)
            print(f"  N={N:4d} eps={label:5s}: z0={w[0]:.1e} Z0={wt[0]:.8f} 1/(1+N eps)={1 / (1 + N * eps):.8f}"
                  f" heavy={w[1]:.4e}")

    print("4. Half-line pole: closed form, eps=0 and eps=1 checks, linear kinetic correction")
    for J in (J_W, J_Z):
        print(f"  J={J}: z_0={half_line_pole(J, 0.0):.12f} f={f(J):.12f}; z_1={half_line_pole(J, 1.0):.12f}"
              f" J/(J+1)={J / (J + 1):.12f}; f'={fprime(J):.9f}")
        for eps in (0.1, 0.5):
            zN = light_pole(J, 400, eps)
            print(f"    eps={eps}: half-line {half_line_pole(J, eps):.12f}  N=400 chain {zN:.12f}")
    coef = f(J_W) / f(J_Z) * (fprime(J_W) - fprime(J_Z))
    print(f"  Delta_chain = {coef:.6f} eps + O(eps^2)")
    for eps in (1e-2, 1e-3):
        d = angle(half_line_pole(J_W, eps), half_line_pole(J_Z, eps)) - angle(f(J_W), f(J_Z))
        print(f"    eps={eps}: exact Delta_chain={d:.8e}  linear={coef * eps:.8e}")
    print("  Identity: half-line kinetic pole equals the gamma=1-eps aspect-ratio response")
    for eps in (0.1, 0.4):
        g = 1 - eps
        b = J_W + 1 - g
        fg = (-b + np.sqrt(b * b + 4 * g * J_W)) / (2 * g)
        print(f"    eps={eps}: z_eps={half_line_pole(J_W, eps):.14f} f_(1-eps)={fg:.14f}")

    print("5. Finite static and joint-limit pole angles (assigned Casimirs 3/4, 2)")
    print(f"  de Vries angle {angle(f(J_W), f(J_Z)):.9f}")
    for N in (2, 3, 4, 6, 8):
        print(f"  N={N}: static angle {angle(F_closed(J_W, N), F_closed(J_Z, N)):.9f}")
    for N in (4, 8, 16, 32, 64):
        eps = N ** -3.0
        zw, zz = light_pole(J_W, N, eps), light_pole(J_Z, N, eps)
        print(f"  N={N}, eps=N^-3: angle {angle(zw, zz):.9f}")

    print("6. Transfer roots and the integral representation")
    for J in (J_W, J_Z):
        rp = 1 - f(J)
        rm = 1 / rp
        xm = -(np.sqrt(J * J + 4 * J) + J) / 2
        th = np.linspace(0, np.pi, 200001)
        integrand = J * (1 + np.cos(th)) / (J + 2 - 2 * np.cos(th)) / np.pi
        val = np.trapezoid(integrand, th)
        print(f"  J={J}: r+={rp:.10f} r-={rm:.10f} r+ r-={rp * rm:.3f} 1-r-={1 - rm:.10f} x-={xm:.10f}"
              f" integral={val:.10f} f={f(J):.10f}")

    print("7. Boundary spectral measure (eps=N^-3)")
    for N in (8, 16, 32, 64):
        eps = N ** -3.0
        for J in (0.0, 0.01, J_W, J_Z):
            w, wt = spectrum(J, N, eps)
            m0, m1, m2 = wt.sum(), (wt * w).sum(), (wt * w * w).sum()
            c = f(J)
            W2sq = (wt * (w - c) ** 2).sum()
            W1 = (wt * np.abs(w - c)).sum()
            pred_W1 = 1 - c + 2 * wt[0] * (c - w[0])
            if N == 64 or J == J_W:
                print(f"  N={N} J={J}: sum w={m0:.12f} m1={m1:.12f} m2/(1+N^3)={m2 / (1 + N ** 3):.12f} "
                      f"W2^2-(1/eps+(1-f)^2)={W2sq - (1 / eps + (1 - c) ** 2):.2e} W1={W1:.8f} formula={pred_W1:.8f}"
                      f" z0={w[0]:.8f} f={c:.8f}")
    print("  Fixed spacelike resolvent bound:")
    for N, eps, sig in ((8, 8.0 ** -3, 0.5), (32, 32.0 ** -3, 0.2), (32, 1e-3, 1.0)):
        worst, bound = 0.0, (1 / (N + 1) + N * eps * sig) / sig ** 2
        for J in np.concatenate([[0.0], np.geomspace(1e-6, 1e2, 100)]):
            Hm = H_matrix(J, N, eps)
            e0 = np.zeros(N + 1)
            e0[0] = 1
            G = linalg.solve(Hm + sig * np.eye(N + 1), e0)[0]
            Fv = F_closed(J + eps * sig, N)
            assert abs(G - 1 / (sig + Fv)) < 1e-10
            worst = max(worst, abs(G - 1 / (sig + f(J))))
        print(f"    N={N} eps={eps:.2e} sigma={sig}: max_J |G - 1/(sigma+f)| = {worst:.3e} <= {bound:.3e}")
    print("  Infrared layer J = alpha^2/N^2:")
    for alpha in (0.2, 1.0, 2.0, 4.0):
        vals = []
        for N in (100, 1000, 10000):
            J = alpha ** 2 / N ** 2
            vals.append(N * light_pole(J, N, N ** -3.0))
        print(f"    alpha={alpha}: N z0 = {vals[0]:.6f}, {vals[1]:.6f}, {vals[2]:.6f};  alpha tanh(alpha)={alpha * np.tanh(alpha):.6f}")


if __name__ == "__main__":
    main()
