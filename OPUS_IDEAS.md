# Innovations for Opus

Proposed by a Fable subagent review of this repo on 2026-07-01.

## 1. Scheme-safe electroweak comparison pipeline with uncertainty propagation and coincidence statistics

The [pole comparison](manuscript/sections/03_pole_observable.tex) now converts the running-width inputs, propagates the quoted errors and separates pole, running and effective angles. A future combination can supply correlated mass and width errors. The next statistical task is to price the choice of spin assignments, anchor and mass scheme over the historical search.

**Size:** medium

## 2. Promote the pseudo-Lean research memory to a compiling Lean 4 / mathlib project

The 19 files in `notes/lean/` are stated to "sit outside any Lean project and stay outside compilation": they use Lean 3 syntax (`constant`) and every proposition is a `True` placeholder, so the dependency ledger they encode is unchecked prose in disguise. The exact algebraic layer of the paper is fully formalizable: the secular equation x² + Jx − J = 0, root sum/product identities, the branch-scaling involution x ↦ −J/x (Loop 22's Target IX guardrail), the rank-and-ray admissibility theorem (Loop 13), and the equivalence between the kernel entry conditions Σ_hh=0, Σ_aa=J, Σ_ha·Σ_ah=J and the two-channel operator Q(J) from `D_theorem_targets.tex`. Opus would scaffold a real Lake/mathlib project, prove the exact statements, and encode each open physics obligation as a named hypothesis structure — making the theorem-target ledger in Appendix D machine-checked for logical dependencies and giving the "trigger expert review" purpose of these notes actual teeth.

**Size:** medium-large

## 3. Mechanize the CHM interval-route kernel derivation and test the entry condition Σ_aa,J = J

The Loop 27 plan in [the review archive](reviews/README.md) names the CHM current-entry extraction as "the immediate source-theory problem": derive K_J^cur = ⟨a_J, (K^DtN + K^brane − K^ref) a_J⟩ from interval gauge-Higgs boundary data and check whether it reproduces the required kernel entry Σ_aa,J = J, with the pipeline (v₀, v_L, R₀, θ_H) → boundary kernels → K_J^eaten(λ) → Π_T(s;J) spelled out in the Loop 21 target. This is the single derivation step the whole 56-loop referee cycle keeps circling, and it is mechanizable: Opus would implement the 5D interval mode decomposition, Dirichlet-to-Neumann operator, photon zero-mode projection, and ordered W/Z boundary map in SymPy, then symbolically/numerically test the three entry conditions and extract the derived pole remainder Δ_match^(interval). Either outcome is publishable progress by the project's own standard ("each substantial pass should end with one physics result"): a derived entry condition partially closes the pole-placement theorem target, and a clean failure gets recorded as a route falsification in the Sec. 6g comparison ledger.

**Size:** large
