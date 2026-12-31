# dvFable: pre-registered forcing tests on the coefficient lock

Curated 2026-09-23 for physres5. Target labels (A1-A3, D-pole, D-assign,
D-kernel, D-partner, D-filters) are as in `family/chats-regge-kk/SUMMARY.md`.

## Provenance

- **Source.** `/home/codexssh/dvFable`, a git repository with two commits:
  `e690851` (2026-06-11 13:37: charter, README, symlinks) and `2ca4c70`
  (2026-09-23: goals, calc scripts, loop iterations 1-4, notes).

- **Working dates.** 2026-06-11 13:31 to 2026-06-12 00:37. `OPUS_IDEAS.md`
  was added 2026-07-01.

- **Symlinks into dv2**, which were not followed: [the dv2 brief](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/dv2/AGENT.md),
  `loop-history/`, `prior-work/`, `corpus/`, `references/`. Their content is
  covered by `family/dv2/` and `family/chats-regge-kk/`. `CLAUDE.md` points
  to `AGENTS.md`.

- **Method.**
  - Each iteration had two arms: Codex GPT-5.5 (xhigh) and a Claude (Fable
    5) agent. One argued for a construction, the other against, and they
    swapped roles every iteration.
  - Every algebraic claim in a verdict has a SymPy/NumPy check in `calc/`
    that asserts and exits 0.
  - Iteration 2 used GPT-5.5 in both seats after three infrastructure
    failures on the Claude side. The run logged this as a deviation.

- **Sister run.** The sister run `~/kkFable` (on the space `X_{1,1}`) was
  read once, read-only. It is outside this folder.

## Goal and final conclusion

The [original registration](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/dvFable/GOALS.md#L29-L80)
is dated 11 June 2026 (upstream commit `e690851`). Its three possible
outcomes were defined before the following comparisons.

- **T1, derivation.** State a principle without using the measured angle.
  Derive both $r=\gamma/\alpha=1$ and the unshifted $A^\dagger A=C$
  with fixed residue. Identify the photon, W and Z with $j=0,1/2,1$
  respectively, and explain why the Sugawara prescription yielding
  0.3014 is excluded. Require a second reader with the roles reversed
  and an independent consequence. Geometric realization is a further step.
- **T2, impossibility.** The original criterion required an unrestricted
  proof with independent adversarial and literature review. A restricted
  calculation must identify the hypotheses and the remaining alternatives.
- **T3, quantified coincidence.** Freeze the admitted mechanisms and
  resolve each or retire it after two consecutive restricted outcomes.
  Require two planning reviews with no new candidate. Before scoring,
  enumerate the function form, equality of coefficients, choice of root,
  spin pair, Casimir map and data convention. A search over mechanisms
  alone misses the choice between a general quadratic and a diagonal one.

The frozen test used separate PDG 2026 running-width masses, excluded
thresholds and Higgs data and examined half-integer pairs through $j=4$.
Its stated window was 0.2232 ± 0.0002. A discrepancy of at least three
standard deviations would require T1 to supply a scheme conversion or
move the question to T3. The plan allowed rescoring only at the end.
The project reached none of the three outcomes. See [the shared calculations](../IDEAS.md#3-closed-routes)
N2, N3, N6, N12 and N14 for the classes tested.

## Valuable ideas and results

1. **Frozen scorecard and the physres5 datum.** *Bears on:* A2, D-pole.

   | Datum | Convention | `sin^2` | Pull |
   |---|---|---|---|
   | PDG-live 2026 W 80.3625(77), Z 91.1880(20) | Breit-Wigner | 0.223339(153) | +1.56 |
   | same | pole | 0.223280(153) | +1.17 |
   | CMS 2026 W 80.3602(99) | Breit-Wigner | 0.223383(194) | +1.45 |
   | PDG direct ratio 0.88136(15) | as quoted | 0.223205(264) | +0.39 |
   | physres5 Sec. 3 (PDG 2025 W 80.3692(133)) | pole | 0.2231768(2608) | +0.29 |
   | PDG-live 2026 W, physres5 conversion (`Gamma_W = 2.14`) | pole | 0.2233064(1527) | +1.34 |

   The last row is my recomputation. The pull depends mainly on which W
   average is used. About three significant digits match. `(1/2, 1)` stays
   the only half-integer pair within 3 sigma for `j <= 4`.
   [Frozen calculation](calc/scorecard_2026.py). The updated [pole
   comparison](../../manuscript/sections/03_pole_observable.tex) includes
   the width errors and gives 0.2233064(1550), a 1.32σ difference.

2. **One equation in three forms** (A1). The orbit form
   `X_+ = beta^2, beta^2 gamma = sqrt C`, the gap form `X = C/(X+C)` and the
   quadratic are one equation, with `X_W = (sqrt57 - 3)/8` and
   `X_Z = sqrt3 - 1`. File: `calc/devries_core.py`.

3. **The lock, stated once** (A1, D-kernel). Every realization needs three
   conditions:
   - **B1**, induced gap: `mu^2 H_QQ = H_QP H_PQ`. Equivalently,
     `Sigma_j(0) = mu^2` in every channel, or `g^2/alpha = 1`.
   - **B2**, minimal portal: an unsubtracted self-energy with a single
     vertex.
   - **B3**, the same kinetic normalization in every channel.

   In physres5's Appendix D notation:
   - `Sigma_ha Sigma_ah = Sigma_aa` is B1;
   - `Sigma_hh = 0` is B2;
   - the unit coefficient of `lambda` in both channels is B3;
   - `Sigma_aa = J` is the bare-Casimir map.

   Generic values give `x^2 + J x - r^2 J = 0`.

4. **Which field supplies the contact?** For a vector Q in the image
   of A, take $\delta p=\partial\epsilon$ and
   $\delta Q=C^{-1}A\partial\epsilon$. The invariant vector
   $Q-C^{-1}Ap$ leaves one static square
   $\kappa\mu^2\|A^\dagger Q-p\|^2/2$. Its canonical eigenvalues are
   $0,\kappa\mu^2(1+C)$. A kinetic weight $Z_Q=z$ gives $r=\sqrt z$
   in the rescaled mixing-to-gap ratio. A separate Goldstone allows
   independent invariant mixing and the polynomial $X^2+CX-r^2C$.
   In the frame where Q transforms and the displacement fixes all mixing,
   the required extra mass coefficient would be
   $-\kappa(C+1)/(\kappa C+1)$. The inert-Q frame has a larger set of operators.
   The vector supplies a resolvent, the scalar a Proca contact, and
   the tested two-form gives $C f(C)$. A vector exchange plus a
   compensator is a separate choice of Lorentz content.

5. **Scope of the rational-function argument.** A scalar rational function
   of $C$ cannot reproduce the square root on the tower (N6). An eigenvalue
   of a matrix polynomial can contain the radical. Eliminating a finite
   set of modes can also leave a momentum-dependent resolvent. The
   [positive chain](../../notes/positive_finite_chain.md) realizes the
   desired pole in a joint limit.

6. **Single-trace assumption.** With geometric $j$ and one trace, the
   transverse operator is $B+D^\dagger D$. In the stated finite
   reduction positivity gives $\gamma^2 C\le s(\alpha C+m_0^2)$.
   A vertex can carry $C$ while a flux Laplacian gives $C-q^2$ on the
   sphere (angle controls 0.2968 and 0.3170) or $4C$ on a unit
   three-sphere. Extending this statement to an infinite chain requires
   [a separate calculation](../../manuscript/sections/F_lens_poles.tex). The warped realization of [#15](https://github.com/arivero/physres5/issues/15) produces the light eigenvalue on bounded Casimir sets from one positive trace. The static two-channel obstruction remains valid for the signed matrix.
   The alternatives are a loop or self-consistent pole equation (E1),
   a gravitational mixing term (E2), localized operators (E3), and a
   noncompact group requiring a positive physical kinetic metric (E4).
   A mechanical spin label requires its own mapping to gauge currents.

7. **Curator's note: the determinant obstruction** (my translation of the
   bound above into physres5 notation; D-kernel, D-pole).
   - The Appendix D target has `det K_J(0) = -J < 0`.
   - If the static kernel is, up to sign, the static Schur complement of a
     positive source operator (a unitary bulk with an invertible heavy
     sector, plus non-negative boundary terms), its 2x2 determinant is at
     least zero.
   - So a route needs one of three indefinite ingredients: a
     tachyonic-sign boundary mass; a wrong-sign kinetic term; or a pole
     map in which `lambda` is not the mass-squared of a positive operator.
   - Shifting `lambda` by a constant `s_0 >= J + x_+` restores positivity,
     but it changes the predicted ratio, because the relation uses `x_+`
     itself as the mass-squared ratio.

8. **Spectral principles leave the lock free** (D-kernel).
   - KSRF I holds for every value of the parameter `a`. KSRF II is
     equivalent to `a = 2`, which is vector dominance, a dynamical input.
   - A positive, causal counterexample
     `gamma^2 mu^4 C/(B + m_0^2 + lambda mu^2 C)` shows that forbidding
     extra poles (CDD factors) is a choice.
   - The bootstrap closure `h s = (w-1) g^2` is satisfied by every `h`.

9. **Residue bound** (D-pole). `Z^-1 = 1 + C/(X_+ + C)^2`, so
   `Z_W = 0.699` and `Z_Z = 0.789`. A pole map in this realization carries
   residues below one.

10. **The orbit reading, audited** (A1, D-filters).
    - The original prescription uses $L=\gamma m_0\beta c r=\hbar\sqrt C$,
      $T_r=h/(m_0c^2)$ and equal radii across channels so that $M_j\propto\beta_j$.
      The third assumption sets the common scale. See the [archived orbit
      sources](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/dvFable/notes/2026-06-11-forcing-candidates-ledger.md#L108-L131).
    - The period weight is the lock: `T = k h/(m_0 c^2)` gives
      `gamma beta^2 = sqrt C/k`. Variants give 0.2231, 0.2077 (proper-time
      clock), 0.1198 and 0.3571.
    - A rigidly rotating string gives the Regge form `J = E^2/(2 pi sigma)`.
    - At a common radius, the central force needed differs between the two
      channels by a factor 1.853.
    - Single-valued scalar orbital wavefunctions have integer angular momentum.

11. **Quadratic shapes.** Use $X^2+c_1X-c_2=0$. Sphere harmonics
    give $(d-1,\lambda)$ for the angular index. In the AdS mass-dimension
    equation the coefficients are $(-d,m^2L^2)$. Conformal weight
    inversion gives other pairs. A two-channel gap gives
    $(\delta+\lambda C,\gamma^2 C)$. For the KK matrix with entries
    $L+c_i m^2$ and $dm\sqrt L$, take the negative trace and negative
    determinant. The Poincaré form $M^4-C_2M^2+C_1C_2=0$ gives
    $X^2-KX+K=0$ with $X=M^2/C_1$, $K=C_2/C_1$. Here the equality of
    coefficients comes from the assumed product $C_1C_2$. A test of
    Bracken–Green or King characteristic identities would need this
    product fixed by the algebra itself.

12. **The sister run agrees** (A1, A3).
    - kkFable isolated the same two postulates by its own route.
    - A spin-c Dirac square gives `C_G - C_K + |rho|^2`, not the bare
      `j(j+1)`.
    - On its carrier the `j = 1/2` slot carries colour.
    - Its geometric angles are either rigid and wrong, or set by a free
      modulus.

13. **A sharper acceptance standard.** The five T1 conditions refine
    physres5's Appendix D acceptance criterion. Condition 4 is the most
    useful: a valid principle must explain why Sugawara fails.

See the [closed routes](../IDEAS.md#3-closed-routes) for the calculation and scope of each exclusion.

## Open threads

- **(i) Hessian.** The [energy difference](../kkorchestra/notes/Relative_Gain_Source_Action_Admission_Test.md)
  gives the signed block with a common norm. [The three-sphere calculation](../../calculations/s3_uniqueness.md)
  leaves one dimensionless coupling. Determine whether a physical functional selects its unit value.
- **(g) Global form.** Determine whether the line lattice and centre parity
  allow $j=3/2$ while retaining the photon and the two positive assignments.
  The decomposition $1/2\otimes1/2=0\oplus1$ alone leaves this question open.
- **(a) Boundary currents.** Classify the boundary mass operators of
  $SU(2)_2$ under boundary-state consistency. Compare $J_0\cdot J_0$,
  $L_0$ and mixtures. If both weights survive, the truncation fixes
  only the set of channels.
- **(e) Composite W.** Exhibit a duality frame and an exact identity
  that fixes both the map and $r=1$. Hidden local symmetry, the
  Abbott–Farhi and Suzuki models and higher-spin duality are comparison cases.

- **Loop-level Hosotani dynamics.** Would need to derive `g^2/alpha = 1`.

- **Bracken-Green characteristic identities.** Needs a literature pass
  before it can be admitted.

- **The T3 look-elsewhere engine.** Enumerate the hypothesis classes in
  advance and score them against the frozen datum (OPUS_IDEAS item 2).
  *Bears on:* A2, D-pole.

- **Iteration 4's arguing-for output is missing.** The geometric embedding
  and the paper wait for a terminal state.
