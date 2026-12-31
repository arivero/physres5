# kkorchestra: the CP²/Aloff–Wallach Kaluza–Klein programme

Curated for physres5 on 2026-09-23.

**Tags used below for physres5 targets.** A1 = the 2×2 Casimir matrix
[[0,√J],[√J,−J]]; A2 = pole placement; A3 = the ordered assignment
J_W = 3/4 (Higgs doublet), J_Z = 2 (adjoint). From Appendix D
(`manuscript/sections/D_theorem_targets.tex`): D-pole = pole placement;
D-EW = electroweak assignment and ray admissibility; D-kernel = local route
kernel (boundary determinant, G2/ADE pairing); D-branch = partner/negative
branch and α endpoint; D-filter = branch scaling, Regge intercept survival,
SUSY-QM origin. App-E = Appendix E dimensional interpolation; §08 = global
form.

## Provenance

- **Source:** `/home/codexssh/kkorchestra`, a local workspace without git
  (42 MB; 17 MB of that is `docs/`, 18 MB is a third-party clone in
  `sources/stringbook`).
- **Dates:** the proposal arrived as a user-uploaded chat review
  ("Higgsing Kaluza–Klein Review", transcript dated 2026-05-30). A
  verification campaign (tasks T1–T6 and R1–R5, each with an independent
  verifier pass) ran on 2026-05-31 and is archived in
  `archive/verification_20260531/`. The 225 research notes and the 35 files in
  `out/` date from 2026-06-01.
- **Working rules** (its `AGENTS.md`): no Python for new work; every
  load-bearing equation carries a status (derived, cited, conditional,
  rejected, target). From 2026-06-01 the bare identification D†D = j(j+1) is
  banned as a premise of produced documents. A named operator with
  P†P|_r = x0·μ_r + σ_r (multiplier μ_r, common scale x0, residual σ_r)
  replaces it. Older reports that still use the bare form were moved to
  `archive/`.
- **Siblings:** `kkFable` (git, 2026-06-11/12) is the successor workspace. It
  symlinks all of kkorchestra read-only and settles the open fork recorded at
  the end of `wastebook.md` ("Which SU(3)?"). See `../kkFable/SUMMARY.md`.
- **De Vries provenance:** the signed-Hessian definitions were transcribed
  from the user's own files (`kk_devries_signed_hessian`, the Dolan–Nash/WZ
  addenda) as quoted inside a chat-review transcript in `docs/`. On a
  J-eigenmode the kkorchestra block A(D) = [[0,D†],[D,−D†D]] with D†D = J is
  the physres5 matrix.
- **Not copied:** `docs/` (87 files: transcriptions and PDFs of third-party
  papers, two chat transcripts, agent digests of arXiv papers); `sources/`;
  `calc/` (historical sympy/numpy scripts and arrays); `tasks/` (agent
  prompts); `.claude/`; LaTeX build files; and about 200 further notes, mostly
  D6 wall-source audits and Connes-translation coverage ledgers. Their
  conclusions are condensed in [the D6 source data](notes/Relative_Gain_Source_Action_Admission_Test.md#d6-source-data).

## Goal and final conclusion

**Goal.** Replace the quaternionic Hopf carrier S³ → S⁷ → S⁴ (base symmetry
SO(5)) by the Aloff–Wallach bundle SO(3) → X_{1,1} = SU(3)/U(1)_{1,1} → CP²,
whose base stabilizer U(2) has electroweak shape. Verify the claims C1–C7 of
the proposal. Then find a source action that produces the De Vries signed
Hessian, whose electroweak reading gives sin²θ = 0.2231013223.

**Conclusion.**

1. The geometry holds (C1–C4). CP²/conj ≅ S⁴ with branch locus RP²; X_{1,1}
   has fibre SO(3) ≅ RP³ and the Wilking form (SU(3)×SO(3))/U(2); X_{1,1} is
   spin and 3-Sasakian, while CP² needs a spin^c line O(odd). The literature
   anchors (C6) hold after two corrections: the Castellani–D'Auria–Fré paper
   uses the M^{pqr} spaces, and Wilking is Proc. AMS 127 (1999) 1191–1194.
2. The Weinberg-inertia claim (C5) holds inside the simple SU(3). The ratio
   is metric-independent by Schur's lemma and gives tree sin²θ_W = 1/4 with
   k_Y = 3. Standard Model running reaches that value only near 3.6–3.9 TeV.
   Across the two simple factors of SU(3)×SO(3) every coupling ratio is a
   free modulus.
3. The De Vries layer (C7) is correct algebra resting on three postulates:
   c = 1, D†D = j(j+1) with no shift, and the W/Z sector assignment. The
   source search that followed examined about thirty candidate actions and
   closes with the verdict "No current branch derives the unscaled De Vries
   coefficient."
4. Witten's odd-dimension chirality no-go holds on X_{1,1}; the spin^c twist
   leaves it intact.
5. Tree-level ρ = 1 follows from Schur's lemma on the single real U(2)-block
   m_3 ≅ R⁴. This holds for every Wilking modulus and independently of
   De Vries.

Net result: X_{1,1} gives the De Vries labels a geometric home and gives
ρ = 1, and the project produced a precise list of what a source action must
supply. The energy difference below gives the matrix algebraically. Its physical source remains open.

## Valuable ideas and results

1. **The physres5 matrix is the Hessian of a relative gain.** Take
   E(q,p) = ½‖q − P†p‖². The gain G = E(q,0) − E(q,p) = Re⟨q,P†p⟩ − ½⟨p,PP†p⟩
   has Hessian [[0,P†],[P,−PP†]]. On a singular pair with P†P = J this is
   [[0,√J],[√J,−J]].
   *Why:* the baseline subtraction removes the q–q entry (Σ_hh = 0), and one
   norm makes the diagonal the square of the off-diagonal (c = 1). The source must select both the observable and the relation P†P = J. A weighted norm keeps c = 1
   when the same weight enters the baseline. At the algebraic level this
   answers the Hessian-formulation candidate (i) queued in
   [dvFable](../dvFable/SUMMARY.md#open-threads).
   *Bears on:* A1, D-kernel, D-filter (SUSY-QM origin: one first-order
   operator supplies both entries).
   `notes/Relative_Gain_Source_Action_Admission_Test.md`

2. **Shape and scale.** With $P^\dagger P=x_0 C$ and positive $\beta$,
   the common eigenvalue unit $\beta x_0$ leaves one shape
   $r=\alpha^2/(\beta^2x_0)$. At fixed $\alpha$ the sensitivities to
   $\ln x_0$ and $\ln c$ are −0.070 and −0.140. Since $c=\beta/\alpha^2$, at fixed $\alpha$ we have $d\ln r=-d\ln x_0-2d\ln c$. The geometric $x_0=\gamma^2/R_A^2$ still needs normalization.
   See the [singular pair](notes/Relative_Gain_Source_Action_Admission_Test.md#singular-pair-scale-and-elimination).

3. **A shift-free Casimir operator exists; geometric Dirac squares carry
   shifts.** The vertical Casimir gradient P = √x0·Σ_i J_i ⊗ e_i on V_j gives
   P†P = x0·C₂(j) with no remainder. Smooth Dirac squares add scalar and
   bundle curvature terms. Kostant's cubic Dirac square is
   C_G − C_H + ‖ρ_G‖² − ‖ρ_H‖². So D†D = j(j+1) is a second postulate of the
   same rank as c = 1.
   *Why:* it narrows which operator can supply Σ_aa = J.
   *Bears on:* A1, D-kernel.
   `notes/Math_Problems_Golden_Rule_J_Candidates.md` (candidates A–H),
   [the archived calculation](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkorchestra/archive/verification_20260531/T5.md) (verifier correction 1)

4. **Geometric home for the assignment labels.** Under the U(2) isotropy the
   tangent space of X_{1,1} splits as m = m_0 ⊕ m_3. The SU(2)_L Casimir is 2
   on m_0 (adjoint, q8 = 0) and 3/4 on m_3 (doublet, q8 = ±3, Y = ±1/2). The
   parity law q8 ≡ 2I (mod 2) forces half-integer isospin onto odd spin^c
   twists.
   *Why:* J_Z = 2 and J_W = 3/4 are the Casimirs of the two isotropy blocks,
   adjoint and Higgs doublet. The geometry fixes the labels; c, the shift and
   the W/Z channel map stay open.
   *Bears on:* A3, D-EW.
   `archive/verification_20260531/T4.md`, [the C7 tests](wastebook.md)

5. **Schur-complement form and branch bookkeeping.** Eliminating the second
   channel at spectral parameter λ gives K/(λ + cK) = λ with K = α²J. The positive root
   obeys a²/(1 − c·a) = K; the negative-root magnitude obeys
   b²/(1 + c·b) = K.
   *Why:* it matches the Schur-complement target of physres5 §06c and keeps
   the vector and scalar branch formulas apart.
   *Bears on:* D-kernel, D-branch.
   [the Schur equation](notes/Relative_Gain_Source_Action_Admission_Test.md#singular-pair-scale-and-elimination)

6. **De Vries as a custodial refinement.** ρ = 1 (κ_c = κ_n from one m_3
   block) and c = 1 (β = α² from one sewing operator) are independent
   equalities. An action producing both would make De Vries a "special
   custodial situation". The j = 1 sector has to stay a reference or endpoint
   sector, because an m_0 triplet condensate spoils the Z mass relation.
   *Why:* it separates the electroweak ray, which kkorchestra derives on the
   m_3 branch for all Wilking moduli, from the spectral ratio.
   *Bears on:* D-EW (ray admissibility), A3.
   `out/M3_DOUBLET_CUSTODIAL_LECTURE.tex/.pdf`

7. **Placement against the spectral Standard Model.** The block form overlaps
   the chiral off-diagonal Dirac structure. c = 1 follows from none of the
   order-one condition, inner fluctuations, or the KO-dimension and
   real-structure signs (checked against Chamseddine–Connes–Marcolli
   hep-th/0610241, arXiv:2001.02902, arXiv:1703.05279).
   *Why:* physres5 cannot import A1 from the NCG axioms.
   *Bears on:* A1.
   [the archived calculation](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkorchestra/archive/verification_20260531/T5.md) part (b);
   `out/CONNES_NCG_TRANSLATION_KK_PROGRAM.tex/.pdf` (the full translation; it
   names the missing object as a source-derived quadratic form on the
   retained second channel)

8. **Tower criterion for an emergent dimension.** A finite restored multiplet
   (the four m_3 scalars) gives symmetry restoration only. An extra-dimension
   claim needs an infinite labelled family whose gap closes as M_n ~ n/R, with
   the scaling computed from the source (benchmark: Witten hep-th/9503124).
   *Why:* a ready acceptance test for tower and Regge-type claims.
   *Bears on:* D-filter (branch scaling, Regge survival), App-E (the 10 → 11
   step).
   [fibre calculation](../kkFable/notes/2026-06-11-option-b-d5d6d7-ladder.md#fibre-spectrum-and-collapse)

9. **The D5–D6–D7 ladder.** Suspending the Hopf ladder S¹ ← S² → S³ over CP²
   gives D5 = M_5(n) = S(O(n)) ≅ S⁵/Z_n, D6 = the flag Y_6 = SU(3)/T², and
   D7 = X_{1,1}. In total spacetime dimension these are 9/10/11. The
   even-dimensional D6 rung was proposed as the fermion carrier that escapes
   the odd-dimensional chirality no-go through a transition.
   *Why:* the closest worked precedent for the physres5 D = 11/10/9 chain and
   its D = 10 middle line. kkFable tests it and finds an electroweak
   alternation.
   *Bears on:* App-E.
   [Hopf correspondence](#hopf-correspondence) and [D6 proposal](out/D6_FERMION_BRIDGE.md)

10. **CSDR centralizer obstruction on the flag.** Coset-space dimensional
    reduction on SU(3)/T² with parent SU(3)_W leaves only C(T²) = T². The
    electroweak U(2)_W appears only from the one-circle endpoint
    SU(3)/U(1)_8.
    *Why:* an independent reason the D = 10 flag rung cannot host the
    electroweak gauge group.
    *Bears on:* App-E, D-kernel.
    `out/ELECTROWEAK_REDUCTION_STATUS_REPORT.md`

11. **Two competing weak-angle mechanisms.** Killing inertia gives the value
    1/4 at the compactification scale, which running reaches near
    3.6–3.9 TeV. De Vries 0.2231 was read directly as the on-shell ratio.
    *Why:* a geometric coupling ratio is a running-coupling boundary
    condition, so a KK derivation of 0.2231 as a pole ratio must supply
    Δ_match.
    *Bears on:* A2, D-pole.
    [wastebook](wastebook.md)
    (C5-versus-C7 table)

12. **Manton's G₂ CSDR baseline.** Six-dimensional Yang–Mills with gauge
    group G₂ on S² gives θ_W = 30°, λ/g² = 1/6 and m_H = m_Z from one action.
    The 2026 running-width comparison misses the ratio by about 176σ and the Higgs mass by 32.34 GeV. G₂ enters here as a gauge group, with no holonomy content.
    *Why:* the standard example of a rigid common-source electroweak
    prediction, and of tree ratios failing at the pole. Its quantized version
    gives a threshold target and no De Vries operator.
    *Bears on:* A2, D-branch (scalar functional).
    [gauge and quartic comparison](out/ELECTROWEAK_REDUCTION_STATUS_REPORT.md#gauge-and-quartic-comparison)

13. **Lens endpoint and the charge lattice.** The deck group Z_n of the D5
    lens space supplies charge periods and flat characters. Z_5 cannot serve
    as the Standard Model quotient Γ ⊂ Z_6, and the weak angle still needs a
    kinetic normalization.
    *Why:* a concrete test for the physres5 embedding U(1)_geom → U(1)_em.
    *Bears on:* D-branch (α endpoint), App-E (D = 9 endpoint), §08.
    [global form](../../manuscript/sections/08_global_form.tex)

**Curator's note on the G₂ and Regge routes.** kkorchestra contains no
G₂-holonomy and no Regge-trajectory analysis. Two standard facts, unused in the
project, link its carriers to physres5 §06d. First, the flag manifold SU(3)/T²
(the D6 rung) with its nearly-Kähler metric is the link of a G₂-holonomy cone.
The smoothings of that cone are the Bryant–Salamon metrics on Λ²₋(CP²), and
M-theory on it is treated in Atiyah–Witten, hep-th/0107177. Second, the
squashed Einstein metric on the 3-Sasakian X_{1,1} (Wilking point t = −3/5)
carries a nearly parallel G₂ structure (Friedrich–Kath–Moroianu–Semmelmann,
J. Geom. Phys. 23 (1997) 256). The chirality no-go that kills the smooth
X_{1,1} is the reason the literature moves to singular G₂ spaces.

See the [closed routes](../IDEAS.md#3-closed-routes) for the calculation and scope of each exclusion.

## Open threads

1. A physical action whose natural observable is the relative gain
   E(q,0) − E(q,p), with one norm and a retained second channel. Candidates:
   an interface effective-action difference, a finite trace, a constraint or
   saddle action, or a determinant/gluing source. This is the central open
   problem. [A1, D-kernel]
2. The shape α²/(β²x₀) and the mass unit, derived from the same action. [D-kernel]
3. The Dirac/Kostant shift table for the j = 1/2 and j = 1 sectors, showing
   that the shifts cancel or stay small. [A1]
4. The D6 wall covariance A_B (or softness κ_B) in one trace convention: the
   "missing object" of the status audit.
5. Pole placement: never attempted; the De Vries number was read as the
   on-shell ratio by assumption. [A2, D-pole]
6. A scalar functional for the negative branch: none identified. [D-branch]
7. Gauge-boson transport across the D5–D6–D7 transitions (taken up by
   kkFable).
8. A source-derived Higgs quartic: CSDR/Yang–Mills λ = g²/2 overshoots, and
   Manton's 1/6 misses m_H.

## Hopf correspondence

The product $S^2\times S^1$ and the Hopf bundle over $S^2$ have different
Chern classes. The diagram $S^1\leftarrow S^2\rightarrow S^3$ records a
boundary phase, an even-dimensional monopole problem and the total space.
It compares bundle data. A continuous metric on a single bundle would
preserve its topology. Over the common base CP² the corresponding spaces are

| Low-dimensional transition | CP2-suspended transition |
|---|---|
| base point | `CP^2` |
| `S^1` phase circle | `M_5(n)=S(O(n)) -> CP^2` |
| `S^2=CP^1` monopole/projective phase | `Y_6=SU(3)/T^2`, an `S^2` bundle over `CP^2` |
| `S^3=SU(2)` Hopf total space | `X_{1,1}`, an `SO(3)=S^3/Z_2` bundle over `CP^2` |
| first Chern class of Hopf circle | `c_1(O(n))=nH` |
| monopole harmonics on `S^2` | vertical `S^2=SO(3)/SO(2)` harmonics on `Y_6` |
| even-dimensional index/monopole data on `S^2` | spin^c index and branch-defect data on `Y_6` |
| restoring the Hopf circle | restoring `S^1=T^2/U(1)_{1,1}` to recover `X_{1,1}` |
| circle boundary of a disk | `S(O(n))` as boundary of `D(O(n))` |

The [smooth flag calculation](out/D6_FERMION_BRIDGE.md#fermions-and-the-colour-index)
distinguishes components from multiplicities. At $n=5$ the base index
gives one triplet when the base group is gauged. A cyclic root orbit
on the flag gives three equivariant singlets in a different bundle.
A commuting weak action and the projections remain independent inputs.

### Radial interpretation and independent scale test

The suggested correspondence of the D5/D1 endpoint to a radial
decoupling limit uses $m_h^2=2\lambda v^2\to\infty$ at fixed $v$.
The low-energy variables then retain the angular fields. Sending
$v\to0$ at finite $\lambda$ makes the radial mode light and collapses
both vector masses. Relating the latter limit to a D7/D3 geometry
requires a specific modulus and action. The strong-quartic limit has
no perturbative control by assumption.

The [archived running comparison](out/ELECTROWEAK_REDUCTION_STATUS_REPORT.md#gauge-and-quartic-comparison)
placed the gauge and quartic crossings at 3628 and 18017 GeV. Their
ratio 4.966 differs from the ratio 5 of the Wilking stationary shape
parameters $1+t=2,2/5$ by about 0.7%. At five times the first scale,
about 18141 GeV, the recorded $\lambda/g^2-1/6$ was $1.7\times10^{-4}$.
These are conditional diagnostics from the original interpolation. No
vacuum-to-running-scale map or trials analysis accompanies the comparison.
