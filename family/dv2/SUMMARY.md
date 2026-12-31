# dv2: clean restart, gap-equation reformulation, and the D10 boundary-current milestones

Curated 2026-09-23 for physres5. Target labels (A1-A3, D-pole, D-assign,
D-kernel, D-partner, D-filters) are as in `family/chats-regge-kk/SUMMARY.md`.

## Provenance

- **Source.** `/home/codexssh/dv2`, a git repository with two commits:
  `ab7433c` (2026-05-25, "paper") and `710399a` (2026-09-23, archive commit).
  558 files, 37 MB, of which 15 MB are third-party PDFs and 1.7 MB a corpus
  copy.

- **Working window.** 2026-05-25, from 12:14 to about 18:30 CEST, per
  [the May log](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/dv2/loop/LOOP-LOG.md) (whose timestamps are partly out of order). A review
  subagent added `OPUS_IDEAS.md` on 2026-07-01.

- **Method.**
  - Each sub-question went to a Codex arm (GPT-5.5, xhigh) and a Claude Opus
    arm, and the two answers were cross-checked.
  - The Claude arm ran out of tokens during iteration 2. After that, the
    Codex arm worked alone ("solo" in the log), following user directives.

- **Relation to siblings.**
  - `prior-work/` is the chats workspace as of the fork; the later versions
    are in `family/chats-regge-kk/`.
  - `corpus/` equals `chats/devries-string-2026-05-24-{clean,index}`.
  - dv2 added `d10-superstring-kk-brane-symmetry.md` and ledger row C88 to
    its prior-work copy. Both are contained in
    `paper/d10-unified-boundary-current-vacuum.tex`, Part I.
  - The upstream dvFable archive linked the working instructions and logs, `prior-work/`, `corpus/` and
    `references/`.

## Goal and final conclusion

**Original goal.** Decide whether the de Vries relation has a physical
origin or is a coincidence, and write the answer up at Phys. Rev. D
standard, as a test of LLM research on an open problem. The rule was
solve-or-no-go. A later user "CORRECTION" made construction the default and
admitted only unrestricted no-gos. User directives then added D10 brane
articles and a seven-milestone plan.

**Conclusions.**

1. **A(J) cannot be an elementary gauge mass matrix.** This is a positivity
   (PSD, Gram) argument, and both arms derived it independently.
   The original brief calls this no-go circular as a verdict on the relation,
   since it removes only one reading of the numbers.

2. **The positive root has a scalar reformulation** as the
   self-consistency (gap) equation `X = C/(X+C)`. There are three
   realizations:
   - a rainbow/NJL bubble;
   - a rank-one Feshbach two-channel Hamiltonian;
   - the large-N saddle of `V = X^2/2 - C log(X+C)`.

   Each carries one free normalization. dvFable later withdrew the
   iteration-1 claim that the canonical `X^2/2` norm fixes it.

3. **The D10 boundary-current route forces nothing.** The seven milestones
   end in a scoped theorem. Setting: Type IIA on `M4 x CP2 x CP1`, a D8-like
   boundary `W9 = M4 x CP2 x S1_Q`, Payen endpoint variables and Borel-Weil
   sectors. Under these assumptions, at least one mandatory pass condition
   fails on every path that would make the number a prediction. The file's
   summary: "D10 boundary data are compatible with de Vries"; the route does
   not force it.

4. **Mass scheme.** [Sec. III](../../manuscript/sections/03_pole_observable.tex)
   gives 1.32 standard deviations with poles and 1.55 in the running-width
   control. The historical comparison below used the direct mass ratio.

## Valuable ideas and results

1. **Positivity (PSD/Gram) bound.**
   - A PSD matrix with a zero diagonal entry has a vanishing row. A(J) has
     `M11 = 0` and `M12 = sqrt J`, so it is not PSD.
   - By Sylvester's law its signature (1,1) survives any positive kinetic
     redefinition. So Q(J) has to be read as a reduced kernel, a Hessian or
     a pre-Goldstone object, never as an elementary mass-squared matrix.
   - Loopholes checked:
     - the propagator reading gives a tachyon or ghost;
     - scalar-vector mixing disappears in unitary gauge;
     - the 5D interval operator is positive;
     - monopole harmonics with half-integer j give a positive operator;
     - the complex-pole shift (about 3e-4) is far too small.
   - Loopholes left open: a composite or magnetic-dual W, and a
     Proca/non-gauge vector.
   - *Bears on:* A1, D-kernel. The kernel form of this bound, in physres5
     notation, is in the curator's note of `family/dvFable/SUMMARY.md`.

2. **Mass ratio versus coupling ratio.**
   - The de Vries relation contains no `g` or `g'`. It matches the SM angle
     only once `rho = 1` is imposed.
   - On physres5's electroweak ray, `M_W^2/M_Z^2 = g^2/(g^2+g'^2)`, so the
     relation fixes `g'/g`. A derivation therefore has to output a coupling
     ratio or Weinberg-length ratio.
   - *Bears on:* D-assign, A3.

3. **Gap form.**
   - `X = C/(X+C)` gives a rank-one Feshbach
     `H_eff = mu^4 C/(E - mu^2 C)`, with positive Kallen-Lehmann density
     `mu^4 C delta(nu - mu^2 C)` and positive residue. The solution
     saturates, `0 < X_+ < 1`.
   - This is physres5's Schur-complement kernel with one closed channel.
   - See the [D10 derivation](paper/d10-new-advances-2026-05-25.tex).
   - *Bears on:* A1, D-kernel, D-filters.

4. **The lock as one number.**
   - A generic local image oscillator gives `X = r^2 J/(X+J)` with
     `r = gamma/alpha`. De Vries needs `r = 1`.
   - A single displacement square,
     `alpha mu^2 ||A^dag Q - p||^2 - alpha mu^2 ||p||^2`, forces
     `gamma = alpha`. The field-normalization-invariant form is
     `c_m = c_g Z_q^(1/2)`.
   - This is physres5's condition `Sigma_ha Sigma_ah = Sigma_aa`.
   - See the [D10 derivation](paper/d10-new-advances-2026-05-25.tex).
   - *Bears on:* A1, D-kernel.

5. **Wilson-contact bookkeeping.**
   - The raw Wilson second variation gives contact `-mu^2 J_j`, while the
     finite branch needs `-mu^2`.
   - The unit inverse image metric equals the static Schur complement of a
     retained image oscillator.
   - The Wilson second derivative is a connected two-current response, so
     it must not be added again as a 1PI contact.
   - See the [D10 derivation](paper/d10-new-advances-2026-05-25.tex).
   - *Bears on:* D-kernel.

6. **Mixed Hom sector.**
   - `H^0(CP1, Hom(O(0),O(2j))) = V_j` supplies the image field
     `Q_j = A_j y_j/sqrt(J_j)` inside `Im A_j`.
   - Neither Payen nor the D8 DBI/WZ terms supply the needed one-square
     action, so `r = c_g sqrt(Z_y)/c_m` stays free.
   - This names the local term that a disk-level string computation would
     have to produce.
   - *Bears on:* A1, D-kernel.

7. **Current-metric normalization.**
   - The KK current metric `G_ab = L_2^2 delta_ab` gives `kappa_cur = 1`
     when the full current couples.
   - If the boundary sees only the horizontal current, the Bailin-Love
     split (`beta = 0.328482`) gives `kappa = 0.75274` and
     `sin^2 = 0.24227`.
   - See the [D10 derivation](paper/d10-new-advances-2026-05-25.tex).
   - *Bears on:* A1, D-kernel.

8. **Finite branch versus tower branch.**
   - Finite branch: `SU(2)_2` gives exactly `{0,1/2,1}` and removes
     `j=3/2`. The photon is `j=0` (`A_0 = 0`, `Q eta_0 = 0`); the W is the
     lowest centre-odd sector; the Z is the lowest centre-even non-singlet
     in `1/2 x 1/2 = 0 + 1`.
   - Tower branch: a Peter-Weyl rotor gives the gap `mu^2 j(j+1)` and keeps
     `j=3/2` at 96.54 GeV and `j=2` at 99.58 GeV.
   - *Bears on:* A3, D-assign, D-filters.

9. **Source test for the image channel.** Five candidate sources were
   tested: D8 normal mode, endpoint rotor, boundary-current oscillator,
   Hubbard-Stratonovich field and RR vertical mode. Only the
   boundary-current oscillator supplies a propagating `Im A_j` pole.
   *Bears on:* D-kernel.

10. **Archived 2026 running-width comparison.**
    - Predicted `M_W = 80.3748 GeV`.
    - On-shell pull +1.56 sigma with the PDG-live W mass
      (80.3625 +- 0.0077) and +1.45 sigma with the CMS 2026 W mass
      (80.3602 +- 0.0099).
    - The raw scalar scale is 122.39 GeV against `m_H` = 125.20 +- 0.11.
    - `j=3/2` sits 1.14 GeV above the CMS 95.4 GeV diphoton feature (2.9
      sigma local, 1.3 global).
    - The relation must never be compared with
      `sin^2 theta_eff = 0.23148`.
    - *Bears on:* A2, D-pole, D-partner, D-filters.

11. **Selector-potential slice** (compatibility data only).
    - `kappa_cur = 1`, `v_Q^2 = mu_B^2 (1 + sqrt3)`,
      `lambda_H = (3 + sqrt57)/(32 (1 + sqrt3)) = 0.12067`,
      `M_H^2 = 2 lambda_H v_EW^2`.
    - This spells out what a scalar functional `F_sc` would have to output.
    - *Bears on:* D-partner.

12. **D10 carrier picture** (`paper/d10-unified-...`).
    - KK symmetry as a target-space symmetry of the IIA sigma model.
    - D0 as the electric `C1` probe.
    - The D8-like object on `W9` as the source of the Romans mass.
    - The spin-c line `F_Q/2pi = 6 h_Q + x/2` (Freed-Witten on `CP2`).
    - *Bears on:* D-kernel inputs.

See the [closed routes](../IDEAS.md#3-closed-routes) for the calculation and scope of each exclusion.

## Which operator is being tested?

A Freund–Rubin vector reduction can have diagonal terms $L+c_i m^2$
and mixing $d\,m\sqrt L$, with $L$ a nonnegative Hodge eigenvalue.
The test for elementary Higgs or KK vectors is positivity of the Gram
matrix in a positive kinetic metric. If the first diagonal entry vanishes,
Cauchy–Schwarz forces the mixed entry to vanish. Congruence preserves
inertia. An internal spin of one half is allowed: scalar harmonics on
the [round three-sphere](../../calculations/squashed_s3_verdict.md) with
radius two have eigenvalue $j(j+1)$ even for half-integer $j$. Their
four-dimensional Lorentz spin is a separate datum.

Derivative mixing with a Goldstone disappears from the transverse
physical sector. In a stable interval problem the static reduction
preserves positivity. A pole in the rational self-energy at $X=-J$
requires an interpretation of its spectral variable before inferring
a particle or a tachyon. Moving from running-width masses to complex
poles changes the comparison but preserves the Gram argument.
Composite currents and independently massive vectors require separate
spectral and unitarity analyses.

The orbit form $X_+=\beta^2$, $\beta^2/\sqrt{1-\beta^2}=\sqrt J$
ensures $0<X_+<1$. A prediction would require a dynamical reason to
equate that speed combination to the Casimir and a current map that
fixes $g'/g$. In the seven conditions in the [D10 paper](paper/d10-new-advances-2026-05-25.tex)
these are separate tasks. The restricted endpoint lattice in its source
balance argument is under review in [#14](https://github.com/arivero/physres5/issues/14).
The D10 construction and the earlier [vacuum calculation](paper/d10-unified-boundary-current-vacuum.tex)
use those hypotheses throughout.

## Open threads

- **Derive the Hom one-square boundary term** from disk-level two-point and
  contact terms of the Payen endpoint action coupled to D8 DBI/WZ
  (OPUS_IDEAS item 1). *Bears on:* A1, D-kernel.

- **A new compactification ansatz for the `-h_Q^2` deficit** (lens-space
  `S1_Q` fibrations, flag, branched covers), with an automated
  charge-lattice congruence checker (item 2).

- **Milestone 7 in full** (item 3): on-shell to MS-bar conversion, running of
  `lambda_H` from 0.12067, and a production estimate for `j=3/2`.
  *Bears on:* A2, D-pole, D-filters.

- **The open positivity loopholes:** a composite or magnetic-dual W, and a
  Proca/non-gauge vector. dvFable queues these as candidate (e).

## Three tests on a proposed image field

For a Wilson expansion $T_aT_b=\{T_a,T_b\}/2+[T_a,T_b]/2$. The antisymmetric part vanishes against a symmetric mass perturbation and contraction of the symmetric part gives $J$. A connected exchange of the retained image field already contributes this group factor. An independent one-particle-irreducible contact must be obtained after subtracting that exchange. Counting the connected insertion twice would fix a coefficient artificially.

At $j=0$ the map $A_0=0$ has zero image. A separate constant Hom mode must decouple from the photon or be multiplied by a vanishing factor such as $J_0$. For $j>0$, $A_j^\dagger A_j=J\,1$ is invertible. Hence the complement of the image in $V_j\otimes\mathbb C^3$ has dimension $2\dim V_j$. Without a projection or a separate stiffness this many zero modes survive in the image-only mass term. A model must also bound the open-string oscillators, normal brane displacement and KK tower in the same units. The [smooth lens model](../../manuscript/sections/F_lens_poles.tex) separates these questions by deriving a radial gap and retaining an angular tower.

## Flux and endpoint images

[Issue 14](https://github.com/arivero/physres5/issues/14) distinguishes three integrality questions. In the doubled convention of the [D10 paper](paper/d10-new-advances-2026-05-25.tex), take vanishing background B, $h$ the plane hyperplane class, and $F/(2\pi)=M h/2$ with odd $M$ as in the [Freed–Witten plane example](https://arxiv.org/pdf/hep-th/9907189#page=8). Since $p_1=3h^2$, the spin$^c$ index is $(M^2-1)/8\in\mathbb Z$ for each allowed $M$. The degree-four coefficient of $e^{Mh/2}\sqrt{\widehat A}$ is instead $(2M^2-1)/16$. Requiring that one component of the Wess–Zumino vector to be integral on each stack imposes an additional lattice assumption. Spin$^c$ quantization alone leaves the rank unrestricted.

For 32 units of D8 charge, allowing an odd flux label $M_i$ per unit, the two lower coefficients in the original ansatz are
$$
 Q_6=\tfrac12\sum_i M_i,\qquad
 Q_4=\tfrac18\sum_i M_i^2-3=1+\sum_i\frac{M_i^2-1}{8}.
$$
The last expression gives the complete minimum and its equality cases. One putative $(-4,-1)$ package would require every $M_i=\pm1$ and $\sum M_i=8$, hence exactly twenty positive and twelve negative signs before imposing the image rule. This is a fixed multiplicity calculation in rational cohomology.

For the [type I′ interval](https://arxiv.org/pdf/hep-th/9905148#page=2) with the reflection transverse to each O8, each endpoint is individually fixed. In the ordinary line plus image realization, dualizing the Chan–Paton line reverses its curvature. On the cover $\mathcal F_{\rm img}=-\sigma^*\mathcal F$. If the involution acts trivially on the plane, every pair has opposite $M$ at the **same** boundary. It contributes zero to $Q_6$ and a positive even-in-flux contribution to $Q_4$ before the fixed-plane subtraction. No such collection gives twenty versus twelve. Complex conjugation of the plane would also reverse $h$ but adds two real reflected directions at $\mathbb{RP}^2$. The combined locus then has codimension three. A holomorphic projective involution with a fixed line and point likewise gives codimension three and five components with the transverse reflection.

This establishes the covering-space image test for an ordinary fixed O8 and the extra ingredients needed to combine distinct involutions. A simultaneous quotient has to specify the orientifold group and its product action, surviving RR forms, discrete B-field, equivariant bundles, twisted charges and tadpoles. A rational charge sum written before projection does not define that common system. The physical existence of such a quotient and its allowed ranks remain open.
