# kkFable: Option-B re-derivation on the Aloff–Wallach space X_{1,1}

Curated for physres5 on 2026-09-23.

**Tags** follow `../kkorchestra/SUMMARY.md`: A1 matrix, A2 pole placement,
A3 ordered assignment; D-pole, D-EW, D-kernel, D-branch, D-filter (Appendix D
targets); App-E (dimensional interpolation); §08 (global form).

## Provenance

- **Source:** `/home/codexssh/kkFable`, a git repository with six commits and
  a clean working tree. The workspace was created 2026-06-11. Notes N0–N7 and
  the verdict ledger were committed that day; N9–N12 and the collaborator
  addenda on 2026-06-12. The final commit (dated 2026-09-23) records the N12
  §5b addition and the didactic paper, both written 2026-06-12.
  `OPUS_IDEAS.md` (2026-07-01) holds three follow-up proposals from a later
  review.
- **Siblings:** successor of `kkorchestra` (see `../kkorchestra/SUMMARY.md`).
  The original workspace linked the initial claims, `wastebook.md`, `docs/`,
  `sources/`, `archive/`, `tasks/`, plus `prior-notes/`, `prior-out/`,
  `calc-history/`, `PRIOR-AGENTS.md` and `PRIOR-NOTES-INDEX.md`. Only
  `notes/`, `out/`, `sources-local/`, the charter and `OPUS_IDEAS.md` were
  authored here, and no symlink was followed or copied. The sibling `dvFable`
  imports kkFable's results in
  [its comparison of the two projects](../dvFable/SUMMARY.md): the c = 1 lock, the
  bare-Casimir objection, the N5 assignment obstruction, the N3 free-modulus
  angle, and the didactic paper as a style model.
- **Method:** pencil-and-paper derivations under the inherited no-Python
  rule. Five independent checks (A–E) by GPT-5.5 through the codex CLI, with
  neutral prompts, are recorded in the note addenda as colleague
  verification; all confirmed.
- **Not copied:** `sources-local/`, which holds five third-party PDFs with
  agent digests. Cite them as Dolan–Nash hep-th/0207078 and hep-th/0207007;
  Fabbri–Fré–Gualtieri–Termonia hep-th/9903036 (the M^{111} spectrum);
  Castellani hep-th/9912277 (G/H geometry); and Duff–Nilsson–Pope
  arXiv:2502.07710 ("Kaluza–Klein Supergravity 2025"). Also not copied: the
  charter `README.md`/`AGENTS.md` (summarized here), LaTeX build files,
  `.gitignore` and the git history.

## Goal and final conclusion

**Goal.** Settle kkorchestra's open fork "Which SU(3)?". Under Option A the
CP² base carries the electroweak SU(3) and colour is absent; all prior physics
used this reading. Under Option B the base carries colour SU(3)_c and the SO(3)
fibre carries weak SU(2)_L. The distinction determines which fields can carry the weak current.

**Conventions (N0).** Take $H_8=\mathrm{diag}(1,1,-2)$, eigenvalue
$q_8$, with $\lambda_8=H_8/\sqrt3$. The isotropy is
$U(1)_{1,1}=Z(U(2))\subset S(U(2)\times U(1))\subset SU(3)$.
The vertical $\mathfrak m_0$ and base $\mathfrak m_3$ have metric
parameters $x_1,x_2$, with $t=x_1/x_2-1$. Use $I$ for fibre spin and
$J=j(j+1)$ for the secular invariant.

**Triality convention.** The updated [matter calculation](notes/2026-06-11-option-b-hypercharge-locus-and-matter.md)
uses $6Y\equiv 2t(\lambda)+3(2I_w)\pmod 6$ with its choice of colour
triplet. In this convention the negative triality sign in the archived
option B verdicts, line 28, must be reversed. The [archived assignment](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkFable/notes/2026-06-11-option-b-devries-assignment.md)
pointer to T5 refers to [this calculation](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkorchestra/archive/verification_20260531/T5.md).

**Scope.** The isometry algebra has rank three. The isotropy circle has
zero right Killing field. The elementary function and Dirac tests cover
specific bundles. [The matter calculation](notes/2026-06-11-option-b-hypercharge-locus-and-matter.md)
also contains tensor doublets and a charged singlet of the internal
vector-spinor. The [two-link test](notes/2026-06-11-option-b-hypercharge-locus-and-matter.md#a-common-representation-test-on-two-links)
uses the same rule for twists on both links. A physical assignment
requires a charged source for the Betti vector and a light chiral spectrum.
For the original N0–N12 numbering see the [June note index](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkFable/notes/README.md).

## Valuable ideas and results

1. **A colourless doublet for the algebraic block.** On $X_{1,1}$ a
   colour-singlet function has $I=0$. A twisted internal tensor supplies
   a colourless doublet. On a normalized copy its generators give
   $D^\dagger D=3/4$. The relative coefficient of the signed action,
   the image amplitude and the physical currents still need a source.
   See the [block and the Betti charge](notes/2026-06-11-option-b-hypercharge-locus-and-matter.md#which-current-acts).

2. **The order of the assignment follows from monotonicity.** x₊(J) increases
   with J and M_W < M_Z. So given the pair {3/4, 2}, the W channel must carry
   3/4; the swapped order gives cos²θ = 1.287.
   *Why:* A3's ordering needs no extra input. The open parts are the pair
   itself and the channel identification.
   *Bears on:* A3. [Assignment](../IDEAS.md#4-assignment-and-the-electroweak-ray-a3-d-assign)

3. **Electroweak alternation along the ladder.** The rungs D5 = S⁵/Z_n,
   D6 = SU(3)/T² and D7 = X_{1,1} (total dimension 9/10/11) have gauge
   algebras u(3), su(3) and su(3)⊕so(3), ranks 3/2/3. Hypercharge is gauged
   only at D5 and weak SU(2) only at D7. At D6 both are flux labels.
   *Why:* a direct test of the physres5 full-gauge chain D = 11/10/9. On this
   family the D = 11 rung lacks U(1)_Y and the D = 10 rung carries no
   electroweak gauge bosons. The D = 9 rung matches the SU(3)×U(1)_geom
   endpoint, with U(1) the hypercharge circle.
   *Bears on:* App-E.
   `notes/2026-06-11-option-b-d5d6d7-ladder.md` (N9)

4. **Quintet deformation.** The axial traceless fibre metric transforms
   with $I=2$. The surviving right circle has a massless vector for
   positive radius. This path lies outside the electroweak vacuum ray.
   The ratio of axial and transverse inverse couplings squared scales
   as $x_\parallel/x_\perp$. Absolute couplings depend on the volume.

5. **The flux tower.** In the [ladder calculation](notes/2026-06-11-option-b-d5d6d7-ladder.md#fibre-spectrum-and-collapse)
   the least scalar eigenvalue at $r=2I_3$ is proportional to
   $|r|/(2x_\perp)+r^2/(4x_\parallel)$. Nonzero flux decouples toward
   D6. Enlarging the circle suppresses the second term while the first
   survives at fixed transverse radius. Only the vertical contribution
   obeys a pure momentum law across the family.

6. **Tensor candidates for the Higgs.** The mixed metric and three-form
   sectors on $X_{1,1}$ contain doublets at twists $\pm3$. Their
   potential and the gauge constraints determine whether any survives.
   See the [tensor decomposition](notes/2026-06-11-option-b-hypercharge-locus-and-matter.md#internal-tensors-and-twists).

7. **Geometry enforces the Standard Model Z₆ charge correlation.** Y = m/6 is
   fixed by the lepton doublet. Every slot then obeys
   6Y ≡ 2t(λ) + 3·(2I_w) (mod 6), where t is the colour triality. The element
   ζ = diag(−1,−1,1) lies in U(1)_{1,1} and acts as −1 in SU(2); it is the Z₂
   in U(2) = (SU(2)×U(1))/Z₂. Five of seven slots (Q_L, u_R, d_R, L, ν_R)
   land with the right quantum numbers.
   *Why:* a worked example of a compactification fixing the global quotient
   and the charge lattice.
   *Bears on:* §08, D-branch (α endpoint: charge lattice).
   [Charge balance and parity](notes/2026-06-11-option-b-hypercharge-locus-and-matter.md)

8. **Weinberg's simple-factor rule.** A coupling ratio is rigid only while
   both generators sit in one simple factor. Across two factors,
   sin²θ = x₁/(x₁ + k_Y·x₂) is a free shape modulus.
   *Why:* any KK, interval or G₂ route to the W/Z ratio must keep the two
   channels inside one simple factor, or derive the modulus.
   *Bears on:* A2, A3, D-kernel.
   [N28](../IDEAS.md#3-closed-routes)

9. **A common rule on two links.** The [table](notes/2026-06-11-option-b-hypercharge-locus-and-matter.md#a-common-representation-test-on-two-links)
   allows the same primitive line twists on $X_{1,1}$ and $M^{1,1,1}$.
   Both contain all seven representations under that hypothesis. Ordinary
   untwisted functions on the latter have integral weak spin. The earlier
   $S^5\times S^2$ calculation used Hopf momentum for hypercharge and
   supplied only the two fermion doublets in its stated sector. Each
   charge assignment needs a four-dimensional current of its own.

10. **The didactic paper.** A 14-page self-contained account of the old
    Kaluza–Klein toolbox worked end to end on X_{1,1}: isometries become gauge
    bosons, Weinberg's inertia rule, Frobenius spectroscopy, spin^c parity and
    index counting.
    *Why:* a teaching reference, and the style model dvFable adopted.
    `out/OPTIONB_X11_DIDACTIC.tex/.pdf`

**G₂ and Regge.** kkFable contains no G₂-holonomy analysis and no Regge
trajectories beyond item 5. Its digest of Duff–Nilsson–Pope
(arXiv:2502.07710, §3) records the link to physres5 §06d. That review names
singular G₂ compactifications (Acharya–Denef–Hofman–Lambert; Atiyah–Witten) as
the known escape from the chirality no-go that kills X_{1,1}.

See the [closed routes](../IDEAS.md#3-closed-routes) for the calculation and scope of each exclusion.

## Open threads

1. The D6 ↔ D5 half of the ladder: does the D5 hypercharge boson leave
   through the vacuum expectation or a change of coupling?
   [App-E]
2. The shape of the reduced potential along the quintet direction ("hat
   formation"), seeded by the two Einstein points t = +1 (3-Sasakian) and
   t = −3/5 (squashed).
3. The forced CSDR Higgs computation on X_{1,1}: the sign of the reduced
   potential on the internal-tensor doublets. `OPUS_IDEAS.md` #2 [D-kernel]
4. The charge-locking lemma as a classification theorem over Castellani's
   list of 7D coset Einstein spaces. `OPUS_IDEAS.md` #3
5. Determine whether simultaneous transverse and axial scaling can yield a light tower including the base contribution. [D-filter]
6. The strong-coupling fate of the surviving U(1) at the collapse endpoint.
7. A composite (quark-bilinear) Higgs with its own custodial symmetry under
   Option B. See the [quark bilinear](notes/2026-06-11-option-b-hypercharge-locus-and-matter.md#7-loopholes-and-repair-paths-named-bounded).
8. The postulates c = 1 and D†D = j(j+1): unchanged from kkorchestra and
   still open for a physical source. See [the doublet block](notes/2026-06-11-option-b-hypercharge-locus-and-matter.md#which-current-acts).
