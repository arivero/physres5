# Merged ideas from the de Vries–Rivero family

This file collects, once each, the results that the ten sibling folders in
`family/` contribute to physres5. Several of them were found independently by
two to six projects; each entry lists every source, so a repeated discovery
shows up as one idea with several witnesses. The per-project detail, the
numbers and the file paths are in the [family index](README.md).

Tags: **A1** the Casimir matrix Q(J) = μ²[[0,√J],[√J,−J]]; **A2** pole
placement; **A3** the ordered assignment (J_W, J_Z) = (3/4, 2); **D-pole**,
**D-assign**, **D-kernel**, **D-partner**, **D-filters** for the five
subsections of `manuscript/sections/D_theorem_targets.tex`; **App-E**
dimensional interpolation in the [historical layout](../manuscript/mainlargo.pdf); **§7** flavour boundary; **§8** global form.
Source names are the folder names under `family/`.

## 0. Actions for the manuscript

1. **W input (Sec. III, eq. `spole-current-input`).** pdgLive 2026
   lists M_W = 80.3625 ± 0.0077 GeV (the average excludes CDF 2022) and
   Γ_W = 2.14 ± 0.05 GeV; both lines were read from pdglive.lbl.gov on
   2026-09-23. With physres5's own Breit–Wigner-to-pole conversion and
   M_Z = 91.1879 ± 0.0020 GeV this gives s²_pole = 0.2233064 ± 0.0001550,
   and the de Vries value 0.2231013 sits at **+1.32σ**. The earlier comparison used
   PDG 2025 (80.3692 ± 0.0133) and gave 0.2231768 ± 0.0002608, +0.29σ; the
   same script reproduces that number exactly. dv2, dvFable, signed-dv
   (hans) and marathon recorded the 2026 value independently; CMS 2026 alone
   (80.3602 ± 0.0099) gives +1.27σ. PDG-Live 2026 also lists
   m_H = 125.13 ± 0.11 GeV (recorded by hans; not re-read here).
2. **Complete the attribution.** The bibliography cites Rivero,
   hep-ph/0606171, only. Add H. de Vries, Physics Forums post #44, November
   2004 (thread "All the lepton masses from G, π, e"), and de Vries–Rivero,
   hep-ph/0503104. A verified record is in [the marathon bibliography](marathon/refs.bib). For the Regge framing of Sec. 6, Veneziano
   (1968) and Chew–Frautschi are the primary sources (physres6 reference
   audit); Sec. 6 now cites them through Tong's notes.
3. **Price the coincidence.** A trials-corrected look-elsewhere statement is
   the open item named by the most projects: physres5 `OPUS_IDEAS.md` #1,
   dvFable (terminal state T3), marathon (trials list), signed-dv (recount
   C9), weak (representation scan) and both golden referees. Parts on hand:
   - `signed-dv/algebra/look_elsewhere.py` as a scan engine, with two lessons
     from the recount: set the window from the experimental σ, and count
     trials over the modelling choices (a 1σ window moves p from 1.6×10⁻⁶
     to about 5×10⁻⁴).
   - marathon's Theorem 2 family over κ = J_W/J_Z as a hypothesis class that
     can be registered in advance.
   - dvFable's quadratic-shape inventory: the de Vries content is the single
     condition c₁ = c₂ in x² + c₁x − c₂ = 0.
   - marathon's list of choices to price: the texture among 2×2 forms,
     J = j(j+1), the positive branch, the channel map, the M_Z anchor, the
     scheme, the tower extension, the negative-branch matches.
   Count the kernel, the quartic and κ = 3/8 as **one** coincidence
   (marathon Theorems 1–2; signed-dv Vieta identity).
4. **Derive the signed form.** The [spin and current calculation](../manuscript/sections/E_signed_currents.tex)
   uses the kkorchestra difference of energies with P†P = J. Both
   amplitudes remain in the variation. The single-portal calculation
   in chats-regge-kk requires an additional diagonal term (§2).
5. **Write the obstructions into the route sections (6c–6g) and App. D.**
   The determinant obstruction, the single-trace Gram theorem, the resolvent
   requirement and the Hodge positivity bound (Sec. 3 below) each remove a
   whole class of routes and name the indefinite ingredient a surviving
   route must contain.

## 1. Exact algebra (one object, several notations)

- **Root identities.** x₊ + x₋ = −J, x₊x₋ = −J, 1/x₊ + 1/x₋ = 1, hence
  tr Q(J)⁻¹ = 1/μ² at every level and x₋ = −J/x₊ = −x₊/(1 − x₊).
  Rapidity form: x₊ = tanh²η, |x₋| = sinh²η, sinh η tanh η = √J. The
  golden2 "winding" map ũ = u/(1 − u) and physres6's branch inversion
  x → −J/x are this same Vieta involution. Sources: chats-regge-kk (G20,
  G22), physres6 (reciprocal invariant, branch duality), signed-dv
  (rapidity), golden (duality map). [A1, D-partner, D-filters]
- **Entry conditions reduce to one datum.** With Σ_hh = 0, tr = det forces
  (off-diagonal)² = −(lower diagonal) (physres6). Equivalently, Q(J) is
  congruent to μ²[[0,1],[1,−1]] with channel metric diag(1, 1/J), so
  Σ_aa = J and Σ_haΣ_ah = J become the single statement ⟨a_J, a_J⟩ = 1/J
  (weak). [A1, D-kernel]
- **Resolvent forms.** The gap equation X = J/(X + J) has three positive
  realizations: an NJL bubble, a rank-one Feshbach Hamiltonian and a large-N
  saddle (dv2). λ₊ is the unique attractor of f(X) = J/(J + X), the
  zero-frequency Schur reduction of [[0,√J],[√J,−(J+X)]], so nested
  decimation with uniform rungs (√J, J) ends at λ₊ (marathon). The Schur
  complement reads J/(λ + cJ) = λ (kkorchestra). [A1, D-kernel]
- **Stationarity.** Set u = x². Test whether the zeros of dV/du on
  0 < u < 1 consist of x₊(J) and whether the derivative changes from
  negative to positive there. For V = Au³ + BJu² − CJu with A > 0,
  equality for all J gives 2B = 3A and C = 3A ([golden §68](https://github.com/arivero/physres5/blob/743c8caa9434f3014fc7f58d06d09e92a652eaa9/family/golden/golden/quantized_quartic_superstrings_kaluza_klein.tex#L1666-L1670)). A positive
  factor in dV/du preserves the test. For instance V = u + J/u + J ln u
  gives dV/du = (u² + Ju − J)/u². [A1, D-kernel]
- **Number field.** sin²θ = (19 − 3√19 + 3√3 − √57)/16 lies in ℚ(√3, √19)
  and has minimal polynomial 64x⁴ − 304x³ + 414x² − 190x + 25 (the golden
  quartic). Its four roots are the branch combinations
  1 − λ_a(J_W)/λ_b(J_Z), with the Galois group acting as branch swaps.
  ρ = M_W²/M_Z² has minimal polynomial 64y⁴ + 48y³ − 114y² + 18y + 9.
  Sources: marathon (Theorems 1–2, degree-8 corollary), golden (field of
  definition). [A1, A3]
- **Vieta and κ.** The signed trace ratio, the determinant ratio and
  C_F/C_A all equal J_W/J_Z = 3/8; cos²θ = (3/8)·F_dyn with
  F_dyn = [√(1+4/J_W) − 1]/[√(1+4/J_Z) − 1]. One identity, counted once.
  Sources: signed-dv, marathon. [A3]
- **Branch sum rules.** m₋² − m₊² = Jμ² and m₊m₋ = √J μ² at every j
  (marathon; golden). [D-partner]

## 2. The coefficient lock: constructions of A1 and the one free number

Assume the zero entry, a common canonical metric and P†P = x₀J with
no shift. For mixing αP and diagonal −βPP†, dividing the eigenvalue by
βx₀ gives x² + Jx − rJ = 0, with r = α²/(β²x₀). Only r enters the pole
ratio. At r = 1 the derivative of sin²θ with respect to ln r is about
0.070. Varying x₀ or β at fixed α probes the same parameter. The two
conditions β = α² and α²x₀ = 1 also specify a mass unit. A separate
constraint on the unit requires an independent scale measurement.

**Quadratic forms.**

1. The single-portal block H_j = [[0, A†],[A, −AA†]] on
   V_j ⊕ Im A_j with A†A = J is an algebraic construction
   ([boundary manuscript](chats-regge-kk/devries-regge-kk-research-project/codexVersion.tex)). A mixing αA and diagonal −g²
   give x² + g²x − α²J = 0. Eliminating the second field leaves one
   field, so the claimed retained block needs another interaction.
2. Relative-gain Hessian: the gain E(q,0) − E(q,p) with
   E = ½‖q − P†p‖² has Hessian [[0,P†],[P,−PP†]]; the baseline
   subtraction gives Σ_hh = 0 and one norm gives c = 1 (kkorchestra).
3. Single displacement square αμ²‖A†Q − p‖² − αμ²‖p‖², which forces γ = α
   (dv2, milestone 1).

The last two forms impose the normalization through a functional. On the round S³ of radius
R the second form holds exactly at every level with P† = δ and scalar
harmonics as the h channel, whose Laplacian is the Casimir j(j+1) with no
shift when c = R/2 (`calculations/squashed_s3_verdict.md`). Supporting pieces:

- **Operator-norm origin of √J.** Σ_p |⟨p|J⃗|v⟩|² = J for every state of
  every representation, so the reduction onto (|v⟩, J⃗|v⟩/√J) has
  off-diagonal exactly √J at half-integer j too; a single ladder matrix
  element gives 1 at j = ½ (marathon). [A1, A3]
- **Current zero modes.** SU(2)_k zero modes satisfy Σ_a J₀^aJ₀^a = j(j+1)
  with unit coefficient, while L₀ gives j(j+1)/(k+2); level 2 truncates to
  {0, ½, 1}. This is the only mechanism in the family that both truncates
  the channel set and supplies the unit Casimir (chats-regge-kk, dv2).
  [A1, A3, D-filters]
- **Shift-free Casimir operator.** The vertical Casimir gradient
  P = √x₀ Σ_i J_i ⊗ e_i gives P†P = x₀C₂ exactly; smooth and Kostant Dirac
  squares add curvature shifts (C_G − C_H + ‖ρ_G‖² − ‖ρ_H‖²), so
  D†D = j(j+1) is a second postulate of the same rank as c = 1
  (kkorchestra, kkFable). [A1]

## 3. Closed routes

Each result applies under the assumptions in its row. Proof links cite the [pre-triage baseline](https://github.com/arivero/physres5/tree/f1d01bcd78cd8940423328b3ba73e29a1851de4e) and the [January calculations](https://github.com/arivero/physres5/tree/54e780d628b16cdd3ee7899fd6b4987da422a6d0). Open issues mark limits on the scope of a calculation. The results in #12, #18 and #19 are updated in [Appendix D](../manuscript/sections/E_signed_currents.tex).

| ID | Route | Calculation and scope | Evidence at the cited revision |
|---|---|---|---|
| | **Kernel** | | |
| N1 | The block as the full Hessian of a positive system: elementary mass matrix, boundary or defect energy, static Schur complement, Hodge Laplacian | det = −J < 0, and those have det ≥ 0. One indefinite ingredient is required | [kkorchestra Positive_Local_Source_Relative_Gain_Audit L22-49](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkorchestra/notes/Positive_Local_Source_Relative_Gain_Audit.md#L22-L49); [dvFable SUMMARY L70-194](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/dvFable/SUMMARY.md#L70-L194); [physres6 SUMMARY L200-202](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/physres6/SUMMARY.md#L200-L202) |
| N2 | Signed static matrix from a single Yang–Mills trace | For the finite static block B + D†D, a positive heavy block gives a nonnegative Schur complement. The examples give 3/4 (SU(3)), 1/2 (O(5)), 1/4 (G₂). The smooth lens model gives the ordered poles in a limit. Its canonical tree vertices obey g₄ ≥ 4g²_WWZ at any radius. | [dvFable 2026-06-12-iter3-ghu-verdict L14-70](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/dvFable/notes/2026-06-12-iter3-ghu-verdict.md#L14-L70) · [Lens vertices L201–317](https://github.com/arivero/physres5/blob/54e780d628b16cdd3ee7899fd6b4987da422a6d0/manuscript/sections/F_lens_poles.tex#L201-L317) |
| N3 | Gauge invariance, no-CDD, bootstrap closure and KSRF as selectors of γ/α = 1 | With the Goldstone included, X² + CX − r²C is invariant for a continuous r. KSRF II adds vector dominance. | [dvFable 2026-06-11-iter1-gauge-lock-verdict L15-41](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/dvFable/notes/2026-06-11-iter1-gauge-lock-verdict.md#L15-L41); [dvFable 2026-06-11-iter2-boundary-verdict L31-57](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/dvFable/notes/2026-06-11-iter2-boundary-verdict.md#L31-L57) |
| N4 | Symmetry of the mismatch variables alone | an image stiffness τ_h is allowed, so c = (τ_m + τ_h)/τ_m² stays free | [kkorchestra Symmetry_Only_Coefficient_NoGo L33-85](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkorchestra/notes/Symmetry_Only_Coefficient_NoGo.md#L33-L85) |
| N5 | Order-one condition, inner fluctuations and KO signs of a spectral triple | none contains c, although the off-diagonal block is natural there; D†D = j(j+1) without shift is a second assumption | [kkorchestra T5 L145-166](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkorchestra/archive/verification_20260531/T5.md#L145-L166); [kkorchestra T5 L346-356](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkorchestra/archive/verification_20260531/T5.md#L346-L356) |
| N6 | Rational scalar response in C | The discriminant C(C+4) has two simple zeros. A rational function cannot equal x₊ on the tower. Interpolation at C = 3/4 and 2 remains possible. | [dvFable 2026-06-11-iter1-gauge-lock-verdict L52-57](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/dvFable/notes/2026-06-11-iter1-gauge-lock-verdict.md#L52-L57); [positive_finite_chain L98-148](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/notes/positive_finite_chain.md#L98-L148) |
| N7 | Ordinary Kaluza–Klein vacuum Hessian, a single field on S², gauge–Higgs on S² | the vector matrix is positive with no second channel; one field with linear back-reaction gives x = J/(1+J) and sin²θ = 5/14; gauge–Higgs gives the √J mixing and a scalar at +J in place of −J | [kkorchestra Physics_First_KK_Lagrangian_Hessian_Audit L37-94](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkorchestra/notes/Physics_First_KK_Lagrangian_Hessian_Audit.md#L37-L94); [golden SUMMARY L131-132](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/golden/SUMMARY.md#L131-L132); [chats-regge-kk claudeFinal L1848-1864](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/chats-regge-kk/devries-regge-kk-research-project/claudeFinal.tex#L1848-L1864) |
| N8 | Flat semi-infinite chain with the indicated boundary | The only bound state has λ = 1 for J > 1. This restriction leaves the shifted positive chain of the main text open. | [marathon SUMMARY L208-221](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/marathon/SUMMARY.md#L208-L221) |
| N9 | Dirichlet-to-Neumann boundary energy | √(x₀J) on a half-cylinder, times coth or tanh of T√(x₀J) on a finite collar; positive, and c stays free | [kkorchestra Product_Collar_DtN_Normalization_Test L18-146](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkorchestra/notes/Product_Collar_DtN_Normalization_Test.md#L18-L146) |
| N10 | Eliminating the second channel by projection | a closed-range projection has spectrum {0, 1}; with a unit diagonal the block gives λ² + λ − J = 0 | [kkorchestra Projection_Gain_Spectral_Obstruction L78-151](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkorchestra/notes/Projection_Gain_Spectral_Obstruction.md#L78-L151) |
| N11 | Mixing by a single adjoint spurion with a singlet S | The squared norm is at most j², a Wilson line gives a weight squared, and the axial SO(4) example gives 3 in place of 2. A tensor of generator images lies outside these tests ([#19](https://github.com/arivero/physres5/issues/19)). | [weak LAGRANGIAN L51-260](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/weak/LAGRANGIAN.md#L51-L260); [weak LAGRANGIAN_PC L54-164](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/weak/LAGRANGIAN_PC.md#L54-L164) |
| N12 | The 2005 orbit, β²γ = √C, as a derivation | weight 1 in the period condition is the lock itself; a covariant clock gives 0.2077 and Zitterbewegung 0.1198. One reviewer only | [dvFable LOG L234-253](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/dvFable/notes/LOG.md#L234-L253) |
| N13 | Englert torsion or the round S⁷ spectrum to fix c | the three-form of an isolated S³ is closed; on S⁷ the mixing is 6 for transverse vectors and 12 for the scalar block | [chats-regge-kk claudeFinal L1538-1593](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/chats-regge-kk/devries-regge-kk-research-project/claudeFinal.tex#L1538-L1593) |
| N14 | Compositeness Z = 0, and a Hubbard–Stratonovich origin of the saddle | Z⁻¹ = 1 + C/(x₊ + C)² > 1 for the single-pole resolvent; a Hubbard–Stratonovich field carries its own coupling, r² = G | [dvFable 2026-06-11-forcing-candidates-ledger L84-101](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/dvFable/notes/2026-06-11-forcing-candidates-ledger.md#L84-L101) |
| | **Normalizations and fits** | | |
| N15 | Other Casimir maps | sin²θ = 0.3014 (Sugawara L₀), 0.2670 (diagonal J + 1/4 with mixing √J, as for spinors on S²), 0.2423 (horizontal current), 0.088 (both entries 4J + 1). On the M¹¹¹ cone, integral 3λ excludes the necessary scalar value λ = 9/2 | [chats-regge-kk d10-current-action-normalization-gate L284-427](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/chats-regge-kk/devries-regge-kk-research-project/d10-current-action-normalization-gate.md#L284-L427); [chats-regge-kk claudeFinal L1736-1748](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/chats-regge-kk/devries-regge-kk-research-project/claudeFinal.tex#L1736-L1748); [golden SUMMARY L134-136](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/golden/SUMMARY.md#L134-L136) · [Cone L825–841](https://github.com/arivero/physres5/blob/54e780d628b16cdd3ee7899fd6b4987da422a6d0/notes/weak-divisor.md#L825-L841) |
| N16 | Choosing M^{pqr} labels by proximity | The small scan (p,q ≤ 30, r ≤ 300, n ≤ 3) counts 138 distinct q/p shapes within 10⁻³. The 31 December triage reports 8114, 765 and 81 coprime label sets with relative errors in g_Y²/g₂² within 10⁻³, 10⁻⁴ and 10⁻⁵ (p,q ≤ 80, r ≤ 1000, n ≤ 6). The [primitive period](chats-regge-kk/devries-regge-kk-research-project/kk-evidence-memo.md#primitive-periods-and-the-charge-test) forces g₁²/g₂² > 9/4 in the classical pure spin lift. | [chats-regge-kk mpqr-weak-angle-scan L98-128](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/chats-regge-kk/devries-regge-kk-research-project/mpqr-weak-angle-scan.md#L98-L128) · [Periods L258–305](https://github.com/arivero/physres5/blob/54e780d628b16cdd3ee7899fd6b4987da422a6d0/family/chats-regge-kk/devries-regge-kk-research-project/kk-evidence-memo.md#L258-L305) |
| N17 | Point-evaluation row for the hypercharge length | 1/α = 1886.7, a factor 13.77 off | [chats-regge-kk codexVersion L3677-3790](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/chats-regge-kk/devries-regge-kk-research-project/codexVersion.tex#L3677-L3790) |
| N18 | Hodge step equation with the KLT volume metric | needs a metric ratio 6.19; the metric supplies 0.296 to 2.667 | [chats-regge-kk codexVersion L2308-2446](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/chats-regge-kk/devries-regge-kk-research-project/codexVersion.tex#L2308-L2446) |
| | **Strings and branes** | | |
| N19 | D8/O8 endpoints on CP² × CP¹ and the flag manifold | The tested endpoints leave at least one unit of h². The 20:12 split requires net Q₆ = 4, while ordinary O8 image pairs give zero. The mixed quotient is open in [#14](https://github.com/arivero/physres5/issues/14). | [dv2 d10-new-advances-2026-05-25 L753-929](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/dv2/paper/d10-new-advances-2026-05-25.tex#L753-L929) · [Images L242–254](https://github.com/arivero/physres5/blob/54e780d628b16cdd3ee7899fd6b4987da422a6d0/family/dv2/SUMMARY.md#L242-L254) |
| N20 | D10 boundary-current route | ρ, τ and m_H stay free. Equal periodic bosons of charges one and two on the flat circle minimize the determinant at zero. The actual field content remains open in [#13](https://github.com/arivero/physres5/issues/13). | [dv2 d10-new-advances-2026-05-25 L649-751](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/dv2/paper/d10-new-advances-2026-05-25.tex#L649-L751); [dv2 d10-new-advances-2026-05-25 L931-952](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/dv2/paper/d10-new-advances-2026-05-25.tex#L931-L952) · [Statistics L121–151](https://github.com/arivero/physres5/blob/54e780d628b16cdd3ee7899fd6b4987da422a6d0/family/chats-regge-kk/devries-regge-kk-research-project/claim-ledger.md#L121-L151) |
| N21 | A Regge trajectory in either branch | M₊ saturates and M₋ grows like the spin; neither has M² linear in spin | [physres6 SUMMARY L211-213](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/physres6/SUMMARY.md#L211-L213); [golden SUMMARY L76-80](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/golden/SUMMARY.md#L76-L80) |
| N22 | Myers polarization and fuzzy spheres | at fixed flux the radius grows as √(N²−1) without saturation | [golden quartic_strings_kk L1350-1360](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/golden/golden2/quartic_strings_kk.md#L1350-L1360); [golden SUMMARY L146](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/golden/SUMMARY.md#L146) |
| N23 | Spectral-triple estimate of μ/v | a schematic saddle condition gives 0.3315 against √3/4 = 0.4330 | [golden quartic_strings_kk L1227-1256](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/golden/golden2/quartic_strings_kk.md#L1227-L1256); [golden SUMMARY L141](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/golden/SUMMARY.md#L141) |
| | **Carriers** | | |
| N24 | Colour on the base of X₁,₁, ordinary isometries and scalar functions | The isotropy circle has zero Killing field. Colour-singlet functions have weak spin zero. A [twisted tensor doublet](kkFable/notes/2026-06-11-option-b-hypercharge-locus-and-matter.md#which-current-acts) admits the algebraic block. A Betti charge requires an additional source. | [kkFable OPTION-B-VERDICTS L36-77](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkFable/notes/OPTION-B-VERDICTS.md#L36-L77); [kkFable 2026-06-11-option-b-u1y-origin L33-158](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkFable/notes/2026-06-11-option-b-u1y-origin.md#L33-L158); [kkFable 2026-06-11-option-b-devries-assignment L44-66](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkFable/notes/2026-06-11-option-b-devries-assignment.md#L44-L66) · [Joint rule L214–243](https://github.com/arivero/physres5/blob/54e780d628b16cdd3ee7899fd6b4987da422a6d0/family/kkFable/notes/2026-06-11-option-b-hypercharge-locus-and-matter.md#L214-L243) |
| N25 | Untwisted functions on M¹¹¹ and the stated Hopf spinors on S⁵ × S² | The first sector has integral weak spin. The second gives the two fermion doublets. [Primitive line twists](kkFable/notes/2026-06-11-option-b-hypercharge-locus-and-matter.md#a-common-representation-test-on-two-links) allow all seven representations on M¹¹¹. | [kkFable 2026-06-11-option-b-m111-carrier-test L34-152](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkFable/notes/2026-06-11-option-b-m111-carrier-test.md#L34-L152) · [Twists L214–237](https://github.com/arivero/physres5/blob/54e780d628b16cdd3ee7899fd6b4987da422a6d0/family/kkFable/notes/2026-06-11-option-b-hypercharge-locus-and-matter.md#L214-L237) |
| N26 | SU(3)/T² with a geometric weak group or a single line twist | The torus centralizer gives no continuous right group. With gauged colour and a single fibre-degree-one line, the flag index (a+1)²−1 cannot have magnitude six. | [kkorchestra ELECTROWEAK_REDUCTION_STATUS_REPORT L42-61](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkorchestra/out/ELECTROWEAK_REDUCTION_STATUS_REPORT.md#L42-L61) · [Flag L147–160](https://github.com/arivero/physres5/blob/54e780d628b16cdd3ee7899fd6b4987da422a6d0/family/kkorchestra/out/D6_FERMION_BRIDGE.md#L147-L160) |
| N27 | Chirality from the smooth untwisted odd-dimensional reduction | The ordinary internal Dirac index vanishes. The stated spinᶜ lift preserves the obstruction. Singular G₂ loci remain open. | [kkFable OPTION-B-VERDICTS L34](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkFable/notes/OPTION-B-VERDICTS.md#L34); [kkFable SUMMARY L209-210](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkFable/SUMMARY.md#L209-L210); [kkFable OPTIONB_X11_DIDACTIC L213-221](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkFable/out/OPTIONB_X11_DIDACTIC.tex#L213-L221) |
| N28 | A rigid weak angle across two simple factors | granting a hypercharge boson, sin²θ = x₁/(x₁ + k_Y x₂) is a free modulus; on X₁,₁ it is undefined | [kkFable 2026-06-11-option-b-weinberg-angle L16-78](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkFable/notes/2026-06-11-option-b-weinberg-angle.md#L16-L78) |
| N29 | The right Wilking action as a complex-linear custodial symmetry | The operation interchanging H and its conjugate doublet is antilinear. Complex-linear transformations on the single Higgs block cannot implement it. | [kkorchestra T4 L112-123](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkorchestra/archive/verification_20260531/T4.md#L112-L123) |
| N39 | Another Aloff–Wallach space as the carrier | For the specified left and right actions, equal weights up to permutation give SU(3) × SO(3), distinct weights give SU(3) × U(1). The rank is at most 3. | [kkFable 2026-06-11-option-b-u1y-origin L160-184](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkFable/notes/2026-06-11-option-b-u1y-origin.md#L160-L184) |
| N40 | Squashing X₁,₁ to break the electroweak group, or a custodial SU(2) with colour on the base | The invariant g_t family keeps SU(3) × SO(3), and no spectator SU(2) commutes with both factors | [kkFable 2026-06-11-option-b-dictionary-and-rank-budget L96-104](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkFable/notes/2026-06-11-option-b-dictionary-and-rank-budget.md#L96-L104); [kkFable 2026-06-11-option-b-custodial L29-84](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkFable/notes/2026-06-11-option-b-custodial.md#L29-L84) |
| N30 | 3/8 or 0.2231 from the inertia of CP² | The raw inertia gives 1/4. Reaching 3/8 by rational charge rescaling requires 5n² = 36m², with no nonzero integer solution. | [kkorchestra wastebook L197-206](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkorchestra/wastebook.md#L197-L206) |
| N31 | Dimension counting as a unique D = 11 → 10 → 9 selection | At a nonzero central Killing field the isotropy fixes one vector, so an effective isometric SU(3) × U(1) action requires 9 ≤ d + (d−1)(d−2)/2. This gives d ≥ 5, with no unique intermediate dimension. | [physres6 SUMMARY L190-199](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/physres6/SUMMARY.md#L190-L199) |
| | **Scalar sector, α and statistics** | | |
| N32 | Fixing κ = 3/8 by a single custodial spurion | The tested T_R³ normalizations give 1/4 or 1/8. The paired D-term needs Y = 3/8 off the 1/6 lattice. Other tested EFTs leave a coefficient. The unit exchange assumption in Appendix D is separate. | [signed-dv referee_report L14-262](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/signed-dv/hans-extras/referee_report.md#L14-L262); [signed-dv conditional_no_go L7-61](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/signed-dv/hans-extras/mechanisms/conditional_no_go.md#L7-L61); [signed-dv fused_manuscript L413-464](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/signed-dv/draft/fused_manuscript.tex#L413-L464) |
| N33 | v/2 and v/√2 as two exact slots | The required squared ratio is 2. The two magnitudes give 2.0717. With the pole anchor the shifted Fermi scale alone is 7 MeV high ([#18](https://github.com/arivero/physres5/issues/18)). | [marathon main L778-796](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/marathon/main.tex#L778-L796); [signed-dv running_mass_results L20-37](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/signed-dv/algebra/running_mass_results.md#L20-L37); [signed-dv SUMMARY L239-243](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/signed-dv/SUMMARY.md#L239-L243) |
| N34 | 1/α = 135.29 as an independent prediction | it is the offset v = (1+√3) M_Z, 1.18%, seen twice | [physres6 SUMMARY L171-187](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/physres6/SUMMARY.md#L171-L187) |
| N35 | Loop origin of the scalar shifts | a hypercharge self-energy needs a coefficient 2π² or 6π²; the triplet gauge loop is 15.6 times too small; the top loop at Λ = m_t gives −1100 GeV² against +696. A threshold at 1.1 to 1.9 TeV can reach the size, with a free sign | [weak SUMMARY L110-112](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/weak/SUMMARY.md#L110-L112); [signed-dv SUMMARY L283-297](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/signed-dv/SUMMARY.md#L283-L297); [signed-dv loop_thresholds L21-90](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/signed-dv/hans-extras/mechanisms/loop_thresholds.md#L21-L90) |
| N36 | Lepton masses from one Casimir scale | x₊ spans 1.76 in m² against 1.2 × 10⁷; the negative branch fits only with SU(2) multiplets of dimension 4, 884 and 14867 | [weak PHASE_4 L59-186](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/weak/PHASE_4.md#L59-L186) |
| N37 | Identifying the j = 3/2 slot by its mass alone | The quoted 96.54 GeV lies 1.14 GeV above the 95.4 GeV feature (1.3σ global). The proposed diphoton interpretations need a neutral state of spin 0 or 2. | [physres6 SUMMARY L207-210](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/physres6/SUMMARY.md#L207-L210); [golden SUMMARY L158](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/golden/SUMMARY.md#L158) |
| N41 | Unshifted negative roots as Higgs and top masses | The quoted magnitudes are 122.3 and 176.1 GeV. The predicted squared ratio (3+√57)/(√57−3) ≃ 2.3187 differs from 2.4245 using the 2026 running-width W mass. See N35 and [#19](https://github.com/arivero/physres5/issues/19). | [chats-regge-kk supplemental L225-238](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/chats-regge-kk/prl-devries-electroweak/supplemental.tex#L225-L238); [chats-regge-kk SUMMARY L246-248](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/chats-regge-kk/SUMMARY.md#L246-L248) |
| N42 | Identifying known particles by extending the spin sequence | In the archived sample, no root magnitude for s = 3/2 through 3 lies within 5 GeV of a known mass. The comparison supplies no pole residues. | [signed-dv referee_report L89-96](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/signed-dv/referee_report.md#L89-L96) |
| N38 | Kernel, quartic and κ = 3/8 as three confirmations | one Vieta identity on the pair (3/4, 2); the SU(5) value 3/8 is another quotient | [marathon SUMMARY L228-230](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/marathon/SUMMARY.md#L228-L230); [signed-dv SUMMARY L303-305](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/signed-dv/SUMMARY.md#L303-L305) |

## 4. Assignment and the electroweak ray (A3, D-assign)

- **A geometric ordering.** [Appendix E](../manuscript/sections/F_lens_poles.tex) selects the first charged and first massive neutral vector harmonics by holonomy. A common trace supplies the limiting mass ratio. Requiring the one-doublet cubic at the same ratio forces a nearby neutral vector coupled to WW for any smooth radial weights with Z lightest in the massive neutral sector.
- **Order.** x₊(J) increases with J and M_W < M_Z, so the pair {3/4, 2}
  fixes the order; the swap gives cos²θ = 1.287 (kkFable).
- **Geometric home.** The two isotropy blocks of X_{1,1} carry SU(2)_L
  Casimirs 2 (adjoint, m₀) and 3/4 (Higgs doublet, m₃); the assignment
  needs a colourless electroweak carrier (kkorchestra T4, kkFable N5).
  Borel–Weil V_j = H⁰(CP¹, O(2j)) supplies the labels 0, 3/4, 2 and keeps
  the photon massless through Qη₀ = 0 (chats-regge-kk).
- **Doublet label versus orbit norm.** J_W = 3/4 is the doublet Casimir;
  the broken-vacuum charged-orbit norm equals 1, so a map from x₊(3/4) to
  the W pole needs an explicit branch-quotient conversion (chats-regge-kk,
  G29).
- **Mass ratio versus coupling ratio.** The relation contains no g or g′;
  on physres5's ray it fixes g′/g, so a derivation must output a coupling or
  Weinberg-length ratio (dv2). α needs absolute lengths:
  α_EM = 16π²G/(L₂² + L_Y²) (chats-regge-kk).
- **ρ = 1 and c = 1 are independent.** kkorchestra derives ρ = 1 on the m₃
  block for every Wilking modulus; an action giving both would make de Vries
  a special custodial situation.
- **Scans.** {2, 3} beats the other nine SU(2) pairs with C₂ < 12 by a
  factor of about 300 (weak); (½, 1) is the only half-integer pair within
  3σ for j ≤ 4 (dvFable). SO(32) accommodates {2, 3} and selects neither
  the pair nor the removal of singlets (weak, meeting physres5 §7).

## 5. Pole placement and data (A2, D-pole)

- 2026 inputs: action 1 above. CDF II (80.4335) excludes the relation at
  about 6σ (marathon, signed-dv).
- Breit–Wigner and complex-pole masses differ by Γ²/2m ≈ 34 MeV (Z) and
  27 MeV (W), which exceeds the experimental errors (marathon). The
  relation must never be compared with sin²θ_eff (dv2); MS-bar sits 4%
  away, and one-loop running never returns M_W/M_Z = 0.881419 above M_Z
  (signed-dv §8). Both support A2.
- A geometric coupling ratio is a boundary condition for running (the
  Killing-inertia 1/4 is reached near 3.6–3.9 TeV); a KK derivation of 0.2231
  as a pole ratio must supply Δ_match (kkorchestra).
- The residues in the gap realization are Z_W = 0.699 and Z_Z = 0.789, so a
  pole map there carries residues below one (dvFable).
- Radial normalization μ = v√3/4 reproduces M_Z to +3.6×10⁻⁴ in the G_F
  scheme, with g² = J_W·x₊(J_W) (golden2).
- Re-anchoring on physres5's complex-pole M_Z sharpens the partner-slot
  coincidences (signed-dv C7).

## 6. Partner branch, scalar functional and α (D-partner)

With the historical $(v,M_Z)=(246.21965,91.1876)$ GeV, the separate
radion estimate $\sqrt{v M_Z/2}$ is 105.95 GeV. The archived 107 GeV
rounding obscures its difference from the 106.58 GeV neutral anchor.

- **Candidate F_sc.** |x₋(3/4)| ↔ m_H² and |x₋(2)| ↔ v²/2 (signed-dv;
  golden2 reads them as v/2 and v/√2; weak reads the first as the bare
  Higgs mass). The two vacuum readings v/2 and v/√2 cannot both hold
  exactly: the needed ratio is 2 and the actual one 2.07173 (marathon,
  Lemma 1).
- **κ-free sum rule, found twice.** m_H² + v²/2 = μ²[11/4 + x₊(3/4) +
  x₊(2)], a trace identity over both blocks. It holds at −0.9σ on the
  Breit–Wigner anchor and about ±0.3σ on physres5's complex-pole anchor
  (signed-dv); weak found the same identity to 4–5×10⁻⁴.
- **Rank-one scalar shift.** A Hermitian rank-one change at fixed positive
  eigenvalue must be proportional to P₋. The determinant at that eigenvalue
  is the original level spacing times the perturbation's positive diagonal
  entry, up to sign. Its vanishing forces a rank-one change to kill the
  positive state. Higher rank allows rotations. Eigenvalues p, −n admit
  the block [[0, √(pn)], [√(pn), p−n]] for any p,n > 0.
- **Observable test, 31 December 2026.** The [spin calculation](../manuscript/sections/E_signed_currents.tex)
  obtains κ ≤ 3/8 for normalized exchange between two singlets. The
  pole-based sum residual is −8.07 ± 27.60 GeV². A canonical potential
  with quadratic coefficient −n gives a radial mass squared of 2n.
- **Auxiliary status made explicit.** P_J(x) + λ(x − x₊) moves x₋ and holds
  sin²θ exactly (signed-dv, hans).
- **α.** The scale tie v = √2·M₋(2) is v = (1+√3)M_Z, 1.18% high, and gives
  1/α = 135.29; the "infrared α" agreement is that offset squared, so α and v
  count as one test (physres6 with curator check; signed-dv C8). The v/2
  reading gives 130.60. Rivero hep-ph/0606171 already has 135.28.
- **What F_sc must output.** λ_H = (3 + √57)/(32(1 + √3)) = 0.12067 on the
  selector slice (dv2); on homogeneous carriers the Higgs slot sits in
  tensor or connection modes, which favours gauge-Higgs, Hosotani and CSDR
  readings of h_J (kkFable). physres6 proposes the order parameter as the
  radius stabilizer (Higgs = radion).
- **Flavour stays separate.** A common-scale seed spans at most 1.76 in
  mass squared, so it cannot host the lepton hierarchy (weak), supporting
  §7.

## 7. Towers, Regge behaviour and branch scaling (D-filters)

- **The tower.** With μ fixed by M_Z, a j-labelled tower gives 96.54, 99.58,
  101.45, 102.68 GeV, … accumulating at μ = 106.58 GeV (chats-regge-kk, dv2,
  physres6, marathon, signed-dv, golden, weak). A route must predict these
  states or project them out. The SU(2)₂ finite branch removes j = 3/2; a
  Peter–Weyl rotor keeps it (dv2).
- **Tests.** In the label pattern (γ, W, Z) = (0, ½, 1), j = 3/2 appears
  only in the W±Z channel; neutral pair production opens at 193 GeV, inside
  LEP 2 reach (marathon). The CMS 95.4 GeV feature (2.9σ local, 1.3σ global)
  sits 1.14 GeV from the j = 3/2 slot; dv2, golden and weak all demoted the
  match.
- **Scaling against spin.** M₊ stays bounded (D0-like) and M₋ grows like s
  (space-filling); the inversion pairs Dirichlet with Neumann (physres6).
  Neither branch follows a Regge law (golden). The Regge completion keeps
  labels apart: M² = μ²x±(j(j+1)) + N_osc/α′ (physres6).
- **Emergent-dimension test.** A finite restored multiplet gives symmetry
  restoration only; an extra dimension needs an infinite family with gap
  M_n ∼ n/R computed from the source (kkorchestra). For the [squashed fibre](kkFable/notes/2026-06-11-option-b-d5d6d7-ladder.md#fibre-spectrum-and-collapse),
  $M_r^2\propto |r|/(2x_\perp)+r^2/(4x_\parallel)$. At the D6 collapse
  the charged tower grows linearly in $|r|$ and decouples. A large
  circle leaves a horizontal gap at fixed $x_\perp$.

## 8. Dimensional interpolation and global form (App-E, §8)

- **The D5–D6–D7 ladder** (total dimension 9/10/11): hypercharge is gauged
  only at D5 and weak SU(2) only at D7; the D = 10 rung carries no
  electroweak gauge bosons. The D7 → D6 collapse is a weak-quintet (I = 2)
  Higgsing along which the neutral boson stays massless, so this geometric
  parameter runs off the electroweak ray (kkorchestra, kkFable). This is a
  concrete constraint on the App-E map χ: t_dim → t_EW.
- **Global form.** Z₆ → Z₃ descent to (SU(3)_c × U(1)_Q)/Z₃
  (chats-regge-kk); the geometry of X_{1,1} enforces
  6Y ≡ 2t + 3·(2I_w) (mod 6) (kkFable); the D5 lens deck group supplies
  charge periods, and Z₅ fails as the Standard Model quotient (kkorchestra).
- **G₂.** The flag SU(3)/T² with its nearly-Kähler metric is the link of a
  G₂-holonomy cone (Bryant–Salamon on Λ²₋(CP²); Atiyah–Witten,
  hep-th/0107177), and the squashed Einstein metric on X_{1,1} carries a
  nearly parallel G₂ structure (curator notes in kkorchestra). Chiral matter
  needs singular G₂ loci (Acharya–Witten, hep-th/0109152), so the
  chats-regge-kk exclusion of D = 11, based on smooth reductions, leaves
  physres5's localized G₂ route open.

## 9. Method worth reusing

- A status-labelled claim ledger (about 340 rows, chats-regge-kk) and a
  derived-versus-assigned table (physres6, Table I).
- Pre-registered terminal states T1–T3 (dvFable). T1 condition 4 is a sharp
  acceptance test: a valid principle must explain why Sugawara fails.
- Five decision gates for a model (Fermi scale, alignment, precision, dark
  sector, implementation) in weak's `codexModel.tex` (summarized in
  `weak/SUMMARY.md`).
- physres6's process lessons: state a derived result as a result, cap
  referee passes at two, measure progress by a derived result, an accurate
  ledger and a compiling paper.
- Known errors in sibling drafts are tabled in [the quartic comparison](golden/golden.md#7-corrections-to-the-original-drafts),
  `weak/SUMMARY.md` §6.1, `signed-dv/SUMMARY.md` §5 items 6–14,
  `physres6/SUMMARY.md` (open referee items) and `marathon/SUMMARY.md`
  (open threads). Reuse their numbers only with those corrections.

## 10. Earlier research priorities

The following order belongs to the family survey. See the [current ranked questions](../OPEN_ISSUES.md) for the next calculations.

1. The trials-corrected look-elsewhere engine (action 3).
2. A physical gain functional that fixes c: an interface effective-action
   difference, a finite trace, a constraint or saddle action, a
   determinant/gluing source, or the disk-level Hom one-square term from the
   Payen endpoint action with D8 DBI/WZ (kkorchestra thread 1; dvFable
   candidate (i); dv2; weak §6.2; the boundary quadratic action).
3. The squashed-S³ computation (physres6 `OPUS_IDEAS` #1): **done
   2026-09-23**, verdict in `calculations/squashed_s3_verdict.md`. Curvature
   and Wilson lines cannot give −J, and squashing only moves the labels. The
   round S³ realizes the block exactly at every level through the relative
   gain with P† = δ and length c = R/2, which turns the free number into
   2c/R = 1. `calculations/s3_uniqueness.md` proves that realization unique
   among SO(4)-invariant local functionals on Ω⁰ ⊕ Ω¹, up to one coupling g
   of the order parameter to the isometry current; de Vries is g = 1.
4. The CHM interval kernel (physres5 `OPUS_IDEAS.md` #3), built with the
   indefinite ingredient that Sec. 3 requires.
5. Test the stationary point on 0 < u < 1 (§1) in a concrete reduction, e.g. 6D
   Einstein–Maxwell on M₄ × S², or a fixed-J Legendre transform of a DBI +
   Wess–Zumino brane ([golden §68](https://github.com/arivero/physres5/blob/743c8caa9434f3014fc7f58d06d09e92a652eaa9/family/golden/golden/quantized_quartic_superstrings_kaluza_klein.tex#L1666-L1670)).
6. The running-α inversion Q* with Jegerlehner's Δα_had (arXiv:0807.4206);
   it measures the scale tie's offset in v (physres6 `OPUS_IDEAS` #2).
7. A LEP 2 recast for pair-produced narrow neutral states at 96–104 GeV and
   an FCC-ee scan up to 106.58 GeV (marathon).
8. Partner-branch dynamics: a bound-state or anti-bound-state origin of the
   negative root (signed-dv referee), a mechanism for the rank-1 scalar
   shift (weak, [golden matching](golden/golden.md#5-open-calculations)), and tree-level matching onto O_H and O_HD to
   test κ = C_F/C_A (signed-dv `OPUS_IDEAS` #1).
9. Lean formalization of Sec. 1 (physres5 `OPUS_IDEAS.md` #2).
10. Global form and line operators: whether any global form admits j = 3/2
    while keeping the assignment (dvFable candidate (g)).

## 11. Questions from the original conversations

The identifiers refer to the [conversation index and extracts](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/chats-regge-kk/devries-regge-kk-research-project/conversation-harvest-gaps.md). Each entry is a proposal. Numbers after the conversation ID are line ranges in the original transcript.

| ID | Conversation | Question to retain |
|---|---|---|
| G4 | 09:408–493 | Can Freund–Rubin flux mixing of form degrees give √J while curvature fixes the diagonal −J? Compare $M^2=\Delta_L-4m^2$ with the required dimensionless trace and determinant. |
| G8 | 01:9889–9909, 10221–10292 | Test the EPJC footnote charge lift $Q=(2Y_1/3-Y_2)/5$. Which kinetic metric glues this line to $T_3+Y$? |
| G9 | 01:3177, 3316–3403 | In the lens space $L(6,q)$, can a Heegaard gluing fix rational mixing of $T_3$ and $Y$? Only $q=1$ was used. |
| G10 | 15:347–628 | Sample the two spins at $(q/2,p)$ and form $s^2_{q,p}=1-x_+(J(q/2))/x_+(J(p))$. The point $(1,1)$ is the proposed pair. Test the $p^{-3}$ spacing for neighbouring high spins. |
| G11 | 06:2348, 2655–2663, 3765 | Compare the Koide and Sumino square-root mass weights with the matrix element √J. Which operator would relate them? |
| G12 | 06:2341–2351 | Compare generation proposals using division algebras, $J_3(\mathbb O)$ and triality, the $\mathbb Z_{16}$ anomaly and symmetric mass generation, or p-adic and adelic structures. |
| G13 | 10:9–11, 325–327 | What charge would an emergent electromagnetic current see for a proposed −4/3 chiral state? Test the dark matter interpretation against that coupling. |
| G14 | 07:11, 314–471, 538–621 and 15:11, 169–345 | Equal massive poles lie outside the fixed de Vries ray. Distinguish M-circle reduction from the weak-circle duality or open projection by the D0 tower and Neumann zero mode. |
| G18 | 09:569–678, 1413–1478 | Can a Sen-type tachyon condensate connect an intercept scale near 100 GeV to a hadronic slope near $(1\,\mathrm{GeV})^{-2}$? The assignment of $1/\alpha=135.3$ to the lower scale needs matching. |
| G19 | 04:800–973 | The quoted Torrente–Luján NNLO boundary gives 123.19 and 177.81 GeV. Compare with branch magnitudes 122.39 and 176.16 and with the 2026 inputs 125.13(11) and 172.60 GeV. |
| G24 | 01:5337–5343, 7091–7111, 7235–7239 | Check scalar $y+r=0$ and vector $y+\eta+r=0$ modulo six. Exact matching requires cancellation of a Berger term $d y^2$. |
| G28 | 01:6113–6181, 7788–7884 | Separate the historical ratio residual of order $10^{-4}$ from a common scale threshold of order 2.4%. Test the latter with independent charge and muon matching. |
| G31 | 06:875–881 | Test Zimmermann reduction in a finite unified theory via RG-invariant functions $g_i(g), y(g), \lambda(g)$. |
| G33 | 01:9992–10058, 10373–10391 | Ask whether protections $P_D$ for the top and $P_M$ for neutrinos meet at $K_6$ with M2 and M5 charges in $\Lambda^3\mathbf9$ of dimension 84. |
| G34 | 16:968–998, 1099–1135, 1209–1221 | Test the positive-flavour solution of $r=2p-1$, $(p-r)^2=1$ with $p=2,r=3$, a spectator top, an $SO(32)\to SU(5)$ interpretation, a +4/3 diagnostic and ordered $(Y,T_3)$ pairs. |
