# weak: Casimir-locked seesaw for the electroweak bosons

Curated for physres5 on 2026-09-23. The source repository was read and left unchanged.

**Correction of 31 December 2026.** The [signed-branch derivation](../../manuscript/sections/E_signed_currents.tex)
distinguishes the negative eigenvalue, the curvature of the canonical
potential and a pole mass. The quoted 122.39 GeV is the square root of
the magnitude of a quadratic coefficient. The curvature mass for that
coefficient is 173.1 GeV. The corrected [extended draft](model/paper/main.tex) states the
curvature separately.

Numbers were recomputed during curation with M_Z = 91.1876 GeV, M_W = 80.3692 GeV, m_H = 125.20 GeV, v = 246.21965 GeV (from G_F) and m_t = 172.7 GeV.
The 17 copied scripts were run from a scratch copy on 2026-09-23 and all exit with code 0. seeds.py carries 12 assertions; most others print results and end with one exit status; L_gauge.py, L_scalar.py and recast_91GeV.py contain no check.

**physres5 hooks.** A1: the Casimir matrix Q(J) = μ²[[0, √J], [√J, −J]]. A2: pole placement. A3: ordered assignment (J_W, J_Z) = (3/4, 2).
Appendix D targets: D-pole (pole placement and Δ_match), D-assign (electroweak assignment and ray admissibility),
D-kernel (local route kernel: light subspace, inner product ⟨·,·⟩_J, normalization Λ_J, entry conditions Σ_hh = 0, Σ_aa = J, Σ_ha Σ_ah = J, pole map),
D-partner (negative branch, scalar functional F_sc, α endpoint), D-branch, D-Regge and D-SUSYQM (the three additional filters).

**Notation map.** weak writes M_R² = m₀²[[0, √C₂(R)], [√C₂(R), −C₂(R)]] with C₂(2) = 3/4 (doublet), C₂(3) = 2 (triplet) and eigenvalues λ±(R).
This is Q(J) with μ = m₀, J = C₂(R) and λ± = x±(J). The golden papers call the same scale M∞ or M*.

## 1. Provenance

- Source: `/home/codexssh/weak`, git, 34 commits. Content commits run 2026-05-16 04:53 → 14:41 (last content commit `5823d99`); `9a9e025` (2026-09-23) committed the agent notes, criticism files, chat transcripts, UFO model, reference PDFs, validation scripts and OPUS_IDEAS.md.
- The [original collection](https://github.com/arivero/physres5/tree/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/weak/) preserves the May derivations, early alternatives and critiques. The retained articles are [the short model](PAPER.tex) and [the extended model](model/paper/main.tex). The historical target tables use the supplied mass anchors. Use [the current comparison](../../manuscript/sections/E_signed_currents.tex) for complex poles.
- Relation to physres5: the seed is A1 with the A3 assignment. weak sets λ₊(2)m₀² = M_W², λ₊(3)m₀² = M_Z², |λ₋(2)|m₀² = m²_{h,bare}, and in main.tex |λ₋(3)|m₀² − Δ = v²/2. physres5 reads the same objects as a kinematical pole-spectrum statement; weak tries to realize them as a particle model.
- Relation to golden/golden2 (2026-05-26): same matrix in mass variables, same m₀, same j = 3/2 value 96.5 GeV. The eigenvalue |λ₋(2)|^½ m₀ = 122.39 GeV is m_{h,bare} here and v/2 in golden2; [The golden matching program](../golden/golden.md#5-open-calculations) and the weak model’s rank-one spurion treat the same 122.4 → 125.2 GeV gap.

## 2. Manuscripts

The short paper gives the seed, representation scan, rank-one shift and
SO(32) embedding. The extended paper adds the two-branch sum, the
triplet loop and the 91 GeV scalar. Its original 0.012 bound on the
quartic assumed a linear dependence of the squared sine on the coupling.
At zero triplet expectation a quartic portal produces no bilinear mixing.
The revised rate discussion states the missing assumptions. Treat the
outputs of the historical recast scripts accordingly.

## 3. Goal and final conclusion

**Goal.** Replace the free Higgs-potential parameters by representation data: one 2×2 Casimir-locked mass-squared block per SU(2) representation (doublet and triplet) with a shared scale; read the eigenvalues as M_W², M_Z², the bare Higgs mass² and (in main.tex) v²/2; then find a Lagrangian origin, a mechanism for the Higgs shift, and collider tests.

**Conclusion stated by the authors.** A "numerically suggestive ansatz". Its genuine outputs are M_Z from M_W (−6.8×10⁻⁵, the de Vries quotient) and m_{h,bare} = 122.38 GeV. Δ = (26.42 GeV)² is fitted to m_H. The √C₂ entry and b = 1 remain postulates, the Wigner–Eckart route is excluded, the triplet half of the bidirectional spurion has no mechanism, and the step from scalar eigenvalues to vector masses lacks a derivation.

**Curator's conclusion.** The particle model tests A1 and A3. It records
failed routes to Σ_ha Σ_ah = J, moves J into the channel metric and
proposes a rank-one shift and a sum of the two negative magnitudes.

## 4. Valuable ideas and results

1. **A1 assumptions.** The zero in the (1,1) entry is a postulate.
   The signed diagonal −bJ and mixing a√J then leave the shape
   (a/b)² after a common mass rescaling. The archived tolerance on a/b
   applies to the direct eigenvalue identification.
   *Reason:* an explicit accounting of which parts of A1 are convention and which carry content.
   *Bears on:* A1, D-kernel.

2. **Symmetry tests.** A parity S → −S preserves S² and forbids SΦ for
   even Φ. A constant shift of S also forbids the nonderivative mixing.
   The sign and coefficient of Φ†TᵃTᵃΦ are independent choices.
   An adjoint-spurion contraction saturates at j² < j(j+1) (ratio √(j/(j+1)) = 0.577 for the doublet, 0.707 for the triplet); a Hosotani Wilson line gives weight²; loops and heavy-field lifts give C₂.
   The singlet–doublet matrix element of any SU(2) generator vanishes because 1 ⊗ ½ contains no singlet; the axial generator of the SO(4) bidoublet gives Σ|⟨1|T_A|3⟩|² = 3 against the required 2, and every (j, j) parent gives 4j(j+1) ≠ 2.
   The tests in [the short model](PAPER.tex) §6(a) leave room for a tensor of modes Dq = (Tᵃq)ₐ with D†D = C₂.
   This gives the mixing on its image. A physical gauge realization remains open.
   *Bears on:* D-kernel, D-SUSYQM, A1.

3. **The Casimir can live in the channel metric.** Writing the second field as φ = φ̃/√J (its kinetic term then carries 1/J) turns the seed into the J-independent golden-ratio matrix G = μ²[[0, 1], [1, −1]] with channel metric K = diag(1, 1/J); det(G − xK) = 0 is x² + Jx − J = 0.
   *Reason:* the entry conditions Σ_aa = J and Σ_ha Σ_ah = J collapse into one statement, ⟨a_J, a_J⟩ = 1/J for the current channel, which is the inner product ⟨·,·⟩_J of the physres5 source package; a boundary or interval route can supply it as a J-dependent mode normalization.
   *Bears on:* D-kernel (inner product and Λ_J), A1.

4. **Representation scan.** Among the ten SU(2) pairs with C₂ < 12, {2, 3} wins by a factor ≈ 300 in maximum fractional error; the next pair (2, 4) misses M_Z by 5.9%.
   The custodial decomposition (2, 2) = 1 ⊕ 3 selects {1, 3} and fails (the singlet block is identically zero); a two-mode 5D SU(2) KK truncation selects {3, 3} and fails (no doublet slot) (PAPER.tex §3.2).
   Caveat: the m_{h,bare} target is the doublet's own negative root, so for every {2, n} pair the discriminating number is M_Z/M_W alone; the texture is held fixed and no trials factor is computed.
   *Reason:* a first look-elsewhere table for A3 and two rejected selection rules.
   *Bears on:* A3, D-assign.

5. **Rank-one shift.** Fixing the whole positive eigenstate, or
   restricting to rank one at fixed positive eigenvalue, gives δM² = −Δ P₋.
   For J = 3/4, P₋ = [[½ − √57/38, −2√19/19], [−2√19/19, ½ + √57/38]].
   A trace-preserving shift moves M_W to 84.60 GeV and a determinant-preserving one to 78.47 GeV; Δ = 698 GeV² = (26.42 GeV)² (PAPER.tex §4.2).
   A general symmetric change can rotate the positive eigenstate at fixed
   eigenvalue. The [construction](../IDEAS.md#6-partner-branch-scalar-functional-and-α-d-partner)
   gives an example retaining the zero entry.
   *Bears on:* D-partner, D-pole.

6. **Negative-branch sum rule.** m_H² + v²/2 = μ²(|x₋(3/4)| + |x₋(2)|) holds to 4.1×10⁻⁴ with μ from M_W and 5.4×10⁻⁴ with μ from M_Z (19–25 GeV² out of 45 987 GeV²) (main.tex §7).
   Since x₋ = −J − x₊, it is a trace identity over both blocks: M_W² + M_Z² − m_H² − v²/2 = Tr[Q(3/4) + Q(2)] = −(11/4)μ².
   Equivalently, the doublet shift m_H² − |x₋(3/4)|μ² and the triplet shift |x₋(2)|μ² − v²/2 agree to 3–4%, both ≈ (26.6 GeV)².
   Caveat: the combination was chosen after inspection, and the triplet half has no mechanism (IDEAS §3, N35).
   *Reason:* an F_sc candidate built from two scheme-clean inputs (the Higgs pole and G_F), with precision comparable to that of the vector ratio.
   *Bears on:* D-partner, A2.

7. **Fermion no-go.** A common-scale Casimir seed spans at most x₊(∞)/x₊(3/4) = 1.76 in mass squared, so it cannot host the lepton hierarchy; the negative branch fits the leptons only with SU(2) representations of dimension 4, 884 and 14 867 ([N36](../IDEAS.md#3-closed-routes)).
   *Reason:* supports the physres5 separation of flavour from the electroweak mass-angle problem.
   *Bears on:* physres5 §7 (flavour boundary).

8. **SO(32) placement.** SO(32) ⊃ SO(28) × SO(4) ⊃ SO(28) × SU(2)_diag carries triplets in the adjoint 496 and doublets only in the spinor 32 768; the chain accommodates {2, 3} and selects neither the pair nor the removal of singlets (PAPER.tex §5.1). The source also records that arXiv:2407.05397 classifies scalars under a flavour SU(5) and never passes through SU(2)_W.
   The chiral spinor of $\mathrm{Spin}(32)$ restricts to
   $(8192,2,1)\oplus(8192',1,2)$ under the spin cover of the
   $\mathrm{SO}(28)\times\mathrm{SO}(4)$ subgroup. Under the diagonal
   weak group both summands carry doublets. The adjoint bidoublet instead
   gives $2\otimes2=1\oplus3$. This comparison concerns those two
   representations only. A model with the spinor must specify a global
   group that admits it. For the proposed $(s,c,b)$ extension the earlier
   $m_b^2/m_s^2\simeq2070$ exceeds the positive single-scale span of
   about 1.76. No generation multiplicity follows from this embedding.
   *Bears on:* A3, physres5 §7.

9. **Particle content implied by a literal reading of A1.** A Y = 0 triplet scalar degenerate with the Z at 91.19 GeV, gauge-phobic and fermion-phobic, with an unresolved production and decay model (main.tex §11; recast_91GeV.py); an R = 4 channel at 96.54 GeV and 227.85 GeV with a doubly charged member (main.tex §10).
   main.tex §10 and §13 read j as the SU(2)_L isospin of composite scalar channels, by analogy with meson isospin.
   *Reason:* shows what A1 predicts when its eigenvectors are taken as fields; physres5 must state whether the J = 2 positive eigenvector is the Z pole itself (pole map) or a scalar partner.
   *Bears on:* D-pole, D-assign, D-Regge.

10. **Literature map for two-channel scalar matrices.** Calmet–Oliver (hep-ph/0606209), H. D. Kim's SUSY bosonic see-saw (hep-ph/0501059), the Chivukula–Dobrescu–Georgi–Hill top see-saw with the fermionic texture [[0, M], [M, −m]] (hep-ph/9809470), the radiative bosonic see-saw of Haba–Ishida–Okada–Yamaguchi (arXiv:1508.06828) and Caracciolo–Parolini–Serone partial compositeness (arXiv:1211.7290); none ties the entries to √C₂ and −C₂ (PAPER.tex §5.3).
    In the Kim-type block [[0, ε], [ε, +M²]] the light eigenvalue is tachyonic (codexModel.tex §2); in Q(J) the diagonal entry is −J, so the tachyonic eigenvalue is the larger one, |x₋| > x₊.
    *Reason:* ready references for the physres5 source inventory, and a precise statement of how Q(J) differs from the standard bosonic see-saw.
    *Bears on:* A1.

See the [closed routes](../IDEAS.md#3-closed-routes) for the calculation and scope of each exclusion.

## 5. Which operators could give the entries?

Let $C=C_2(R)>0$. With a vanishing first entry the most general
linear trace has second diagonal $c_0-bm_0^2 C$. The determinant
is $-|m_{12}|^2$. The choices $c_0=0$ and $m_{12}=a m_0^2\sqrt C$
are independent of the determinant sign. Minimality selects the first
odd power of the generator norm only after the choice to use odd powers.
Three interpretations of the mixing remain useful.

1. **Common coefficient.** If the diagonal is $-m_0^2 C$, the equality
   $|m_{12}|^2=-m_{22}m_0^2$ relates two operators. A parent theory
   would have to match both couplings on the same pair of normalized modes.
2. **Radial interaction.** Define $\rho_R=\sqrt{\Phi_R^\dagger\Phi_R}$
   and take the radial field to have canonical normalization in this
   convention. Since $\sum_a T^a T^a=C1$, the invariant
   $S\sqrt{\Phi_R^\dagger T^aT^a\Phi_R}=\sqrt C\, S\rho_R$
   gives a mixed derivative proportional to $\sqrt C$ about $\rho_R=v_R>0$.
   Writing $\eta m_0^2 S\sqrt C(\rho_R-v_R)$ subtracts the singlet
   tadpole and gives $\eta m_0^2\sqrt C$ in the mass matrix.
   If a dimensionless ratio $\rho_R/v_R$ is used, the prefactor
   must include $v_R$. The norm is nonanalytic at the symmetric point.
   This construction needs a broken-phase effective description, a
   tadpole prescription, and $\eta=1$ for the target.
3. **Channel metric.** For $\phi=\tilde\phi/\sqrt C$ the potential
   matrix is $m_0^2\left(\begin{smallmatrix}0&1\\1&-1\end{smallmatrix}\right)$
   and the kinetic form is $\mathrm{diag}(1,1/C)$. For the reverse
   substitution $\phi=\sqrt C\,\tilde\phi$ the respective forms are
   $m_0^2\left(\begin{smallmatrix}0&C\\C&-C^2\end{smallmatrix}\right)$
   and $\mathrm{diag}(1,C)$. Both give the same generalized eigenvalues.
   A source for the metric would have to produce both representation weights.

For an adjoint field $S^a$, $S^a\Phi^\dagger T^a\Phi$ is cubic before
breaking. Its mixed derivative at $v_Rw$ probes the vectors $T^a w$.
Their squared norms sum to $C$, yet the singular values of the matrix
with those columns depend on its Gram matrix. An invariant two-mode
projection and its kinetic norm are the remaining tests. For a heavy
$\chi_R^a$ in $\mathrm{adj}\otimes R$, a vertex
$g_\chi\chi_R^{a\dagger}T^a\Phi_R S+\mathrm{h.c.}$ yields at tree level
a term proportional to $-|g_\chi|^2 C |S|^2\Phi_R^\dagger\Phi_R/M_\chi^2$
after elimination. That contraction closes both generator indices.
An expectation value or an additional source is necessary for a mass mixing.

The [partial-compositeness sketch](model/lagrangian/L_PC_sketch.py) inserts
$y|\epsilon|\sqrt C$ and correlates the composite diagonal with the
mixing. Summing over the adjoint index gives
$\sum_A\mathrm{tr}_R(T^AT^A)=\dim(R)C$.
Dividing by $\dim(R)$ averages over the representation. A singlet
projection of a single generator has zero trace and a real unit
adjoint direction has operator norm $j$. Thus the script implements
a chosen normalized mixing. Fermionic chiral protection in partial
compositeness also leaves the elementary scalar mass to be explained.

### Scope of the literature comparison

The [May 2026 search](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/weak/LITERATURE.md#L5-L22)
used about twenty INSPIRE queries, including author and arXiv checks,
and considered roughly forty records. It covered Higgs and top seesaws,
Casimir spectra, triplet models, discrete flavour symmetries and
algebraic Higgs estimates. The comparison found no example in that
sample fixing both entries by one Casimir. The search gives no priority
claim beyond those records.

| Source | Relation to the proposed seed |
|---|---|
| [Calmet and Oliver](https://arxiv.org/abs/hep-ph/0606209), Eqs. (3)–(4) | Two diagonal mass parameters and a potentially complex mixing. A negative eigenvalue is a condition on those parameters. |
| [Haba, Ishida, Okada and Yamaguchi](https://arxiv.org/abs/1508.06828), Eqs. (4), (8)–(9) | Radiative breaking of $U(1)_{B-L}$ generates a doublet matrix with entries $v_\Phi^2(\lambda_{H_1\Phi},\lambda_{\rm mix},\lambda_{H_2\Phi})$. The hierarchy $\lambda_{H_1\Phi}\ll\lambda_{\rm mix}\ll\lambda_{H_2\Phi}$ permits a negative light eigenvalue. The three quartics remain independent. |
| [Kim](https://arxiv.org/abs/hep-ph/0501059) and [Chivukula et al.](https://arxiv.org/abs/hep-ph/9809470) | Supersymmetry mediation in the first case and a fermionic top seesaw in the second. |
| Chanowitz and Golden, Phys. Lett. B **165**, 105 (1985) | Custodial triplet contributions to vector masses. Here the triplet labels the proposed Z comparison. |
| [1509.01923](https://arxiv.org/abs/1509.01923) and [1512.05061](https://arxiv.org/abs/1512.05061) | Bosonic seesaw breaking and classically scale-invariant dynamics. |
| [1604.07712](https://arxiv.org/abs/1604.07712) and [1610.07137](https://arxiv.org/abs/1610.07137) | Axion-like dark matter and bosonic-seesaw portals. |
| [1701.00598](https://arxiv.org/abs/1701.00598) | Dynamical generation of several seesaw scales. |
| [1706.03503](https://arxiv.org/abs/1706.03503) | Neutrino seesaw in six-dimensional gauge–Higgs unification. |
| [hep-ph/0407358](https://arxiv.org/abs/hep-ph/0407358) | Collective breaking and triplet fields. |
| [0705.2275](https://arxiv.org/abs/0705.2275), [0706.2534](https://arxiv.org/abs/0706.2534) and Davis, Mod. Phys. Lett. A **40**, 2450209 (2025) | Discrete flavour symmetry, a Koide review and a permutation approach. |

## 6. Open threads

- **Higgs curvature** (main.tex §12, Q2). Set
   n = m₀²|λ₋(2)| in the archive's dimension notation. For canonical
   V = −nφ²/2 + λφ⁴/4, stationarity requires λv² = n and V″(v) = 2n.
   The quoted λ ≃ 0.247 fixes the vacuum for that n. Interpreting n as
   the physical squared mass would require halving the quadratic
   coefficient and rematching the quartic. *Bears on:* D-partner.

- **Scheme.** The archived on-shell comparison uses 0.22290(28), compared with 0.23121 in MS-bar and 0.23153 for the effective angle. The W anchor contains Δr ≈ 4%. The prior pole result 0.2231768 ± 0.0002608 (0.29σ) is superseded by 0.2233064 ± 0.0001550 (1.32σ) in [Sec. III](../../manuscript/sections/03_pole_observable.tex).

### 6.1 Known errors and inconsistencies

| Location | Issue |
|---|---|
| `model/paper/main.tex` abstract vs §6 | m₀ is anchored on M_W in the abstract (106.57 GeV) and on M_Z in §6 (106.578 GeV) |
| `main.tex` §6 and §12 (Q3) vs §13 | 0.22310 is compared with an on-shell value 0.22290(28) that matches no stated input (the PDG 2024 masses give 0.22320), and §13 quotes 0.09% agreement |
| `main.tex` §7 vs §12 (Q6) | v/√2 is called a model output, later "matched but not strictly derived" |
| `main.tex` §14 | LRSM ratio 0.881 conflicts with the LRSM gauge-mass formulas ([archived LRSM test](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/weak/SUMMARY.md#L116-L116)) |
| `model/lagrangian/Q6_triplet_gauge_CW.py`, final block [8] | the summary says the triplet gauge loop matches the top shift and quotes (10–20 GeV)²; its own step [4] gives (6.78 GeV)², 15.6 times short; main.tex uses the step [4] number |

### 6.2 Open calculations

1. Derive Σ_ha Σ_ah = J from a first-order operator whose square gives the block, or from a J-dependent channel norm (§4 item 3), using the failed routes of §4 item 2 as the checklist.

2. A mechanism for the triplet half of the spurion, or a decision to drop the sum rule.

3. A pole map from the J = 2 eigenvalue to the Z pole without a triplet VEV. The five decision gates of codexModel.tex (Fermi scale, alignment, precision, dark sector, implementation) are a usable acceptance template.

4. Look-elsewhere statistics for A3 with the texture varied (weak OPUS_IDEAS #1; physres5 OPUS_IDEAS #1).

5. Convert the print-style scripts into asserting tests, and repair the MG5/UFO pipeline once new fields enter the model (weak OPUS_IDEAS #2).

6. weak OPUS_IDEAS #3 proposes promoting the LRSM ratio to a paper-grade prediction; the check in [archived LRSM test](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/weak/SUMMARY.md#L116-L116) shows it fails as stated.
