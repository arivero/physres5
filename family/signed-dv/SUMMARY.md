# signed-dv family: signed de Broglie–de Vries roots and the κ = 3/8 correction

**Pole comparison, 31 December 2026.** The [dated tests](../../reviews/signed-branch-tests-2026-12-31.md)
use the 2026 Z pole and the observable Fermi scale. They give
κ_H = 0.3720 ± 0.0149 and κ_F = 0.37631 ± 0.00072 with W derived from
the positive roots. The second difference from 3/8 is 1.82 standard
deviations. The [calculation](../../manuscript/sections/E_signed_currents.tex)
derives 3/8 as the maximum for a specified normalized exchange. It also
separates the identification with observables from an identification
with parameters in the scalar potential. The project verdicts below
use their original anchors.

## Publication status (2026-09-24): journal submission paused

Journal submission of this manuscript is paused. Agent-assisted submissions
are rising fast, and journal editors and referees are a scarce resource; we
keep their time for results that clearly need it. The manuscript stays
available here, and the critic verdicts below record its readiness, not a plan
to submit.

Context: in *We Must Pace the Frontier* (12 September 2026,
<https://darioamodei.com/post/we-must-pace-the-frontier>), Dario Amodei argues
for giving institutions time to absorb AI: "society must have a say in how
this technology is used, and more time for the necessary public deliberations
— which pacing the frontier would bring us — is surely a good thing." Peer
review is one of those institutions, and holding back agent output of modest
importance is our small share of that pacing. The essay itself does not
discuss journals; the application to them is ours.

Curated on 2026-09-23 for physres5 from two sibling projects. Both projects
read the negative roots of the physres5 secular equation x² + Jx − J = 0 at
J = 3/4 and J = 2 as Higgs-sector mass slots. They also test a proposed
correction ΔM₋² = κ(M_Z² − M_W²)σ₃ with κ = C_F/C_A = 3/8. Statements
attributed to a project quote that project. Items marked **[C#]** are curator
checks. Neither source project contains them; `curator_checks.py` in this
folder reproduces them, and its section numbers match the tags.

Tags for physres5 targets: **A1** the 2×2 matrix Q(J); **A2** pole placement;
**A3** the ordered assignment (J_W, J_Z) = (3/4, 2). The five subsections of
`manuscript/sections/D_theorem_targets.tex` are **D-pole** (pole placement),
**D-assign/ray** (electroweak assignment and ray admissibility), **D-kernel**
(local route kernel), **D-partner/α** (partner branch and scalar data, with
the α endpoint), and **D-filters** (branch scaling, Regge survival, SUSY-QM
origin).

## 1. Provenance

| | hans | signed-dv |
|---|---|---|
| Source | `/home/codexssh/hans`, work in `signed_dbdevries/` | `/home/codexssh/signed-dv-custodial-project` |
| Git | `master`, 19 commits, head `faf607f`, clean tree | `main`, 42 commits, head `e090bfc`, clean tree |
| Research window | 2026-05-14 01:59–02:37 CEST, 18 commits, cycles 0–16 | 2026-05-14 02:04–03:41 CEST, 41 commits, 24 cycles, 7 critic passes |
| Last commit | 2026-09-23, adds `OPUS_IDEAS.md` | 2026-09-23, adds `OPUS_IDEAS.md` |
| Main output | conditional no-go and mechanism scorecard; PRD-style note `draft/main.tex` | EPJ Plus manuscript `draft/fused_manuscript.tex` (16 pp.) with a GO verdict |

Both runs started from the same autonomous-agent prompt: signed-dv's
`prompt.md` and hans's `project_prompt.md` are byte-identical. They ran the
same night, and hans started five minutes earlier. Work moved in both
directions:

- hans cycle 0 (`b539b87`) archived signed-dv's first artifacts under
  `signed_dbdevries/sister_project_import/`. In cycles 15–16 hans imported
  signed-dv's look-elsewhere and scheme results and reran `look_elsewhere.py`,
  reproducing p = 1.564×10⁻⁶.
- signed-dv cycle 7 imported hans's paired exotic D-term, minimal
  negative-sector EFT, conditional no-go, and charge-lattice scans.
- In cycles 15–17 signed-dv merged four of its results into A. Rivero's May
  2026 note "noteOpus": the C_F/C_A rewriting with its closed form, the
  look-elsewhere statistic, the D-term with the charge no-go, and the SMEFT
  map. noteOpus supplies the Poincaré-Casimir quartic, the (−1)^F spurion and
  the higher-spin tower. The merged `draft/fused_manuscript.tex` lists A. Rivero
  as sole author and acknowledges Claude Opus 4.7.

hans holds the mechanism and no-go side. signed-dv holds the statistics, the
scheme analysis and the merged manuscript. The construction goes back to
H. de Vries (Physics Forums post, November 2004) and A. Rivero,
arXiv:hep-ph/0606171 (2006).

Relation to physres5: both projects use the same roots x±(J). physres5 uses
x₊(3/4)/x₊(2) for the W/Z pole quotient. This family keeps that quotient and
reads the partner roots as |x₋(3/4)| ↔ m_H² and |x₋(2)| ↔ v²/2 = (2√2 G_F)⁻¹,
in units μ² = M_Z²/x₊(2).

## 2. Goal and final conclusion

**Goal.** The projects asked whether ΔM₋² = (C_F/C_A)(M_Z² − M_W²)σ₃ follows
from a mainstream framework, with SU(2) Casimirs C_F = 3/4 and C_A = 2. The
candidates were custodial SU(2)_L × SU(2)_R EFT, composite Higgs, quiver or
deconstructed models, SUSY D-terms, gauge Reggeization, and D-brane UV
completions.

**Spectrum.** Masses in GeV, with the projects' anchor M_Z = 91.1876 GeV:

| slot | root | read as | uncorrected | with κ = 3/8 | data |
|---|---|---|---|---|---|
| (1,+) | x₊(2) = √3 − 1 | M_Z | 91.1876 (input) | — | 91.1876 |
| (½,+) | x₊(¾) = (√57 − 3)/8 | M_W | 80.3744 | — | 80.3692 ± 0.0133 (PDG 2024) |
| (½,−) | x₋(¾) = −(√57 + 3)/8 | m_H | 122.389 | 125.199 | 125.20 ± 0.11 (PDG 2024); 125.13 ± 0.11 (PDG-Live 2026) |
| (1,−) | x₋(2) = −(√3 + 1) | v/√2 | 176.161 | 174.175 | 174.1036 (from G_F) |

The correction shifts |M²| of the two partner slots by ±κ(M_Z² − M_W²) and
preserves their sum. The corrected slots have exact closed forms:
m_H²/M_Z² = (15√19 + 33√3 + 5√57 + 81)/128 = 1.885081 and
(v/√2)²/M_Z² = (3√57 + 9√19 + 199 + 119√3)/128 = 3.648388.

**Final conclusion.**

1. **κ = 3/8 is a phenomenological ansatz that has not been derived.**
   Custodial symmetry supplies the spurion M_Z² − M_W² = g′²v²/4 and allows
   κ(M_Z² − M_W²)σ₃ on an assumed two-state negative sector. Every surveyed
   framework leaves κ free. Every explicit realization inserts 3/8 by hand:
   the Wilson coefficient c_Y = 3/16 in ½Ψ₋ᵀ[c_Y g′²(H†H)σ₃]Ψ₋, the exotic
   hypercharge q_S = 3/8 in a paired D-term, or a continuous kinetic-mixing
   parameter. hans's verdict is "symmetry-motivated but not derived".
   signed-dv's verdict is "phenomenological only — an algebraic identity
   supported by a one-parameter post-diction".
2. **Empirical content.** The fit gives two post-dictions (M_W from M_Z, and
   m_H with κ) and one mismatch: M_F exceeds v/√2 by 4×10⁻⁴ in mass, or
   25 GeV² in mass squared. The inputs are one anchor and one ratio. The Higgs
   slot alone wants κ_H = 0.3751 (PDG 2024) or 0.3656 (PDG-Live 2026), each
   ±0.015 from δm_H. The v slot wants κ_F = 0.3884. With the projects' anchor
   a single κ cannot fit both slots.
3. **Look-elsewhere p-value.** The manuscript's headline is p_LEE ≲ 10⁻⁴
   (an "agnostic radical pool"), with a Bayes factor of 10⁴–10⁵. The script
   `algebra/look_elsewhere.py` scans (a√p + b√q + c√r + d)/D with integer
   coefficients in [−50, 50]:
   - Family B (any radical triple from {1,2,3,5,7,11,13,17,19,57},
     D ∈ {64,128,256}): 107,443/6.87×10¹⁰ = 1.56×10⁻⁶.
   - Family A (the dV radicals, D = 128): 2.76×10⁻⁶.
   - The script's Bayes factor is 6.4×10⁵.

   The curator recount **[C9]** reproduces these numbers and finds three
   problems:
   - The scan window (10⁻⁵ absolute on m_H²/M_Z²) is narrower than the dV
     formula's own residual of 3.1×10⁻⁵, so the formula under test fails the
     scan's criterion. The archived Family C code assigns one hit by definition. Its Bayes factor cannot serve as a common-window comparison.
   - A window equal to the 1σ uncertainty of m_H²/M_Z² (3.3×10⁻³, from
     δm_H = 0.11 GeV) gives 5.3×10⁻⁴ for Family B and 9.1×10⁻⁴ for Family A.
     The Bayes factor then drops to about 1.9×10³.
   - No script computes the ≲10⁻⁴ figure. Neither figure includes a trials
     factor for the choice of κ, the slot map, or the target.
4. **Manuscript status.** Critic 7 (cycle 22) issued GO for EPJ Plus; the
   source file is `critique/cycle22_final_pass.md`. [archived final state](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/signed-dv/FINAL_STATE.md) records
   `run_checks.sh` exiting 0 in 43.8 s and a clean two-pass pdflatex build:
   16 pages, all 34 citation keys resolved. The curator reran the copies in
   this folder from a scratch mirror. `run_checks.sh` exits 0 in 43.6 s,
   `hans-extras/algebra/run_all_checks.py` reports 14/14 PASS, and
   `draft/fused_manuscript.tex` compiles to 16 pages with no warnings.
5. **FCC-ee inconsistency.** The source `README.md` says ~8σ.
   [archived executive summary](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/signed-dv/EXECUTIVE_SUMMARY.md) says ~12σ and names the ATLAS central value
   80.3665 GeV as its reference. The manuscript conclusion (§13) says ~10σ.
   Checks **[C4]** show which reference each figure fits:
   - Against ATLAS 80.3665 GeV the dV M_W sits 7.9 MeV high: 7.9σ at
     δM_W = 1 MeV.
   - The 12σ figure fits the PDG-Live 2026 average, 80.3625 GeV (11.9 MeV).
   - The ~10σ figure fits PDG 2024, 80.3692 GeV, at δM_W = 0.5 MeV
     (10.5–11.2σ).

   The three documents use three reference values, and EXECUTIVE_SUMMARY
   pairs its 12σ with the wrong one. All three compare against Breit–Wigner
   masses (item 14 of §5).

## 3. Valuable ideas and results for physres5

Manuscript section numbers refer to `draft/fused_manuscript.tex`.

1. **Partner-slot reading: |x₋(¾)| ↔ m_H² and |x₋(2)| ↔ v²/2.**
   *Targets:* **D-partner/α**, A3. *Source:* manuscript §3 and §9;
   `algebra/scalar_scale_identification.py`.
   This gives App. D's scalar functional F_sc two concrete candidates: the
   Higgs pole mass and the vacuum-ray normalization from G_F. Under A3 the
   doublet label J = ¾ lands on the Higgs boson on the partner branch.
2. **A κ-free sum rule.** By Vieta, (v/√2)² + m_H² = [11/4 + x₊(¾) + x₊(2)] μ²,
   with μ² = M_Z²/x₊(2).
   *Target:* **D-partner/α**. *Source:* manuscript §5, eq. (trace), and App. B.
   This tests the partner-branch reading with no fitted parameter. The unit is
   σ = 2m_Hδm_H = 27.5 GeV². On the Breit–Wigner anchor (M_Z = 91.1879 GeV,
   PDG 2024 m_H) the residual is −25 GeV², or −0.9σ. On physres5's
   complex-pole anchor it is +9 GeV² with the PDG 2024 m_H and −8 GeV² with
   the PDG-Live 2026 m_H, about ±0.3σ **[C7]**.
3. **Vieta and the hidden-coupling factorization.** The signed trace ratio
   and the determinant ratio both equal J_W/J_Z = 3/8. Also
   cos²θ_dV = (J_W/J_Z)·F_dyn, with F_dyn = [√(1+4/J_W) − 1]/[√(1+4/J_Z) − 1]
   **[C1]**.
   *Targets:* A3, **D-assign/ray**. *Source:* [historical deformation tests](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/signed-dv/hans-extras/stress_tests.md)
   and the source note `notes/original_hidden_coupling_note.tex`.
   The ratio of the two A3 labels sits inside the pole quotient, and it equals
   the proposed κ. A derivation of A3 fixes 3/8 as J_W/J_Z. Using it as a σ₃
   coefficient remains a separate assumption.
4. **On-shell-subtracted deformation:**
   P_J(x) + λ(x − x₊(J)) = (x − x₊)(x − x₋ + λ).
   *Targets:* **D-partner/α**, A1. *Source:*
   `hans-extras/algebra/deformation_scan.py`.
   The deformation moves the partner root and holds the pole quotient exactly.
   It is the explicit form of physres5's "auxiliary status" option. A
   partner-branch correction therefore costs one parameter and has no effect
   on sin²θ.
5. **Two-state projector.** A real symmetric perturbation
   $a1+b\sigma_3+c\sigma_1$ has eigenvalues $a\pm\sqrt{b^2+c^2}$.
   With $a=0$ any such perturbation can be diagonalized to a multiple
   of $\sigma_3$. A source must select the basis and the inner product
   of $u_\pm(J)$ independently, suppress the identity perturbation and
   match a single hypercharge insertion to the full Casimir factor.
   A doublet has $(T_R^3)^2=1/4$ and $C_F=3/4$. The [normalized
   exchange](../../manuscript/sections/E_signed_currents.tex) supplies
   the proposed ratio only at saturation. It assumes the projection
   and the unit coefficient of the exchange energy.

6. **Custodial-parent obstruction.** The quadratic has no g′ parameter, and
   the W/Z split comes from the J labels. The family x² + Cx − χC degenerates
   only by sending x₊ → 0. A regular parent equation needs an extra C_* and a
   chosen interpolation.
   *Target:* **D-assign/ray**. *Source:* [historical deformation tests](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/signed-dv/hans-extras/stress_tests.md);
   `algebra/explore_deformations.py`.
   This independently supports physres5's single-ray admissibility rule:
   custodial g′ → 0 limits need new structure outside the construction.
7. **Rapidity form.** x₊ = tanh²η and |x₋| = sinh²η, with sinh η tanh η = √J.
   Hence x₋(J) = −x₊(J)/(1 − x₊(J)) **[C1]**.
   *Targets:* **D-partner/α**; **D-filters** (SUSY-QM origin). *Source:*
   manuscript §2, eq. (rapidity).
   This gives the partner root a kinematic meaning: β² and (γβ)² of one
   orbit. It complements physres5's eq. (negative-from-positive), and it
   offers one variable whose two projections produce both branches.
8. **Scheme evidence for low-energy placement.** The scale μ from W and from Z
   agrees to 7 MeV with PDG masses, and to 0.58 GeV with MS-bar(M_Z) inputs.
   sin²θ_MS-bar(M_Z) = 0.2315 lies 4% away. One-loop running never returns
   M_W/M_Z = 0.881419 above M_Z.
   *Targets:* A2, **D-pole**. *Source:* manuscript §8.
   This supports A2 over running or high-scale placement. The section comes
   from the noteOpus spine, and the repository has no RGE script for it.
9. **α-endpoint arithmetic [C8].** Take M_W² = g²v²/4 and the reading
   (s = 1, −) ↔ v/√2. Then g² = 2x₊(¾)/|x₋(2)| and α = g² s²_dV/4π. This
   gives 1/α = 135.29 uncorrected and 132.26 with κ = 3/8, against
   1/α_Gμ = 132.10.
   *Target:* **D-partner/α**. *Source:* curator only.
   This places the reading in the tree-level G_μ scheme. Its accuracy equals
   the accuracy of the v/√2 slot, so it adds no independent evidence.
10. **Higher-spin tower.** M₊(s) accumulates at μ ≈ 106.6 GeV: 96.54, 99.58,
    101.45 and 102.68 GeV for s = 3/2 to 3. |M₋(s)| grows like μ√J.
    *Target:* **D-filters**. *Source:* manuscript §7, Table 2;
    `algebra/higher_spin_slots.py`.
    This is a worked case for the Regge-survival filter. A tower reading puts
    extra positive-branch states at 96–107 GeV, and a source route must remove
    or exhibit them. The manuscript presents 96.54 GeV as a prediction and
    compares it with the LEP/CMS 95–98 GeV hints.
11. **Look-elsewhere machinery.**
    *Target:* **D-pole**. *Source:* `algebra/look_elsewhere.py` and
    `curator_checks.py` §9.
    The script writes to standard output. To request a file, pass `--report PATH`. It is a template for item 1 of physres5's `OPUS_IDEAS.md`, a scan
    over alternative (J_W, J_Z). [C9] adds two lessons: set the window from
    the experimental σ, and count trials over the modelling choices.
12. **Complex-pole re-anchoring [C7].** On physres5's M_Z,pole = 91.1538 GeV:
    - κ_F moves from 0.3886 to 0.3763.
    - M_F(κ = 3/8) − v/√2 falls from +72 MeV to +7 MeV.
    - κ_H with the PDG-Live 2026 m_H moves from 0.3656 to 0.3720.
    - The dV M_W offset falls from +5.5 MeV to +4.0 MeV.

    *Targets:* A2, **D-partner/α**. *Source:* curator only.
    physres5's own pole convention (A2) sharpens the partner-slot coincidence
    the projects reported. Any import of their numbers should use this anchor.
    The coefficient is still not derived.

See the [closed routes](../IDEAS.md#3-closed-routes) for the calculation and scope of each exclusion.

## 5. Open threads

- **SMEFT scales in the archived comparison.** O_H hosts the size at
  c_H/Λ² ≈ 0.095 TeV⁻², about 2% of the κ_λ bound. O_H□ needs 15× its bound.
  The T parameter excludes O_HD by a factor of 73. The g′²v² form requires
  Λ ≈ 2.3 TeV for c_H = 1. The projects found no UV completion with
  c_H ∝ g′².
- **Snapshot dependence.** κ_H falls from 0.3751 to 0.3656 when m_H moves from
  125.20 to 125.13 GeV. δm_H = 0.11 GeV alone spans κ_H ± 0.015. The quoted
  10⁻⁵ agreement therefore describes one central value.
- **Post-diction.** Two inputs, a scale and a ratio, produce four outputs.
  Anchoring on M_W or m_H in place of M_Z reproduces the other slots at similar
  precision (`algebra/mw_tension_and_anchors.py`). The signed-dv higher-spin
  scan found no slot within 5 GeV of a known SM mass.

**Operator convention for the historical estimates.** Write
$V(X)=-m^2X+\lambda X^2+c_H X^3/\Lambda^2$, $X=H^\dagger H$.
At fixed $v,\lambda$ retune $m^2$ for $V'(v^2/2)=0$. Then
$m_h^2=v^2 V''(v^2/2)=2\lambda v^2+3c_Hv^4/\Lambda^2$.
The archived EFT numbers above use different conventions in the
manuscript and script and need rematching before use.

**Submission blockers**, from [archived submission checklist](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/signed-dv/SUBMISSION_CHECKLIST.md) and critic 7:

1. Confirm the author block and affiliation, and add an ORCID. The block
   currently reads A. Rivero, EUPT, Universidad de Zaragoza, with an
   institutional e-mail address.
2. Change `\documentclass{article}` with PRD options to `svjour3`, then
   recompile.
3. Lock the PDG inputs to a dated snapshot. The text mixes PDG 2024 headline
   numbers with a PDG-Live 2026 caveat.
4. Confirm the publication status of Antusch–Hinze–Saad, arXiv:2510.01312.
5. Finish the remaining editorial tasks:
   - Write the cover letter from the source's
     `draft/cover_letter_template.md` (not copied).
   - Plan the arXiv hep-ph posting.
   - Shorten the acknowledgments and place the AI-use disclosure as EPJ Plus
     policy requires.
   - Change "equivalent" to "parallel" in the acknowledgments.

**Consistency defects found during curation.** Fix these before submission.
The numbers come from `curator_checks.py`.

6. The FCC-ee significance appears three ways (§2, item 5). Choose one
   reference value, one FCC-ee resolution and one mass scheme.
7. The Table 1 predictions (80.3724, 176.1602 and 122.3879 GeV) disagree with
   the table's own ratios times M_Z = 91.1880 GeV, which give 80.3748,
   176.1617 and 122.3897 GeV **[C3]**. The W entry is off by 2.4 MeV, which
   exceeds its quoted ±1.8 MeV. [archived executive summary](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/signed-dv/EXECUTIVE_SUMMARY.md) repeats 80.3724.
8. Fix M1 changed the displayed m_H to 125.20 ± 0.11 GeV, but the derived
   numbers still use the noteOpus value 125.25 ± 0.17 **[C5]**:

   | Quantity | Printed (m_H = 125.25) | With m_H = 125.20 |
   |---|---|---|
   | m_H-slot scale | 109.069 ± 0.148 GeV | 109.025 ± 0.096 GeV |
   | trace identity | 0.027% | 0.055% (0.093% with 125.13) |
   | δ(m_H²) | +708 GeV² | +696 GeV² |
   | χ²/dof | 0.13/2 (curator refit: 0.26/2) | 0.99/2 (4.7/2 with PDG-Live 2026 W, Z, H) |

9. Eq. (spurion), M²_{s,−} → M²_{s,−} + (−1)^{2s+1}βm², moves both slots
   away from the data when applied to the signed eigenvalues: 119.4 and
   178.2 GeV. Table 2's 125.30 and 174.10 GeV come from shifting |M²_{s,−}|
   instead **[C6]**. App. B repeats the signed form. In physres5's signed
   variables the correction reads x₋(¾) → x₋(¾) − κΔ and x₋(2) → x₋(2) + κΔ,
   with Δ = x₊(2) − x₊(¾).
10. Eq. (pauli), σ⁺⊗C₁C₂ + σ⁻⊗1 + ½(1 − σ_z)⊗C₂, has determinant −C₁C₂.
    Its characteristic polynomial λ² + Jm²λ + Jm⁴ has complex roots for
    J < 4, while the quartic requires +C₁C₂ **[C2]**. physres5's symmetric
    Q(J) = μ²[[0, √J], [√J, −J]] has the correct trace and determinant (A1).
11. The look-elsewhere statistic has the three problems listed in §2, item 3.
12. The Conclusions (§13) call the C_F/C_A form an "exact rewriting" of the
    (−1)^F spurion. §6.1, after fix M2, says the two differ by 3.4% in β.
13. [archived submission checklist](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/signed-dv/SUBMISSION_CHECKLIST.md) still lists critic 7 as "(in-flight)", while
    [archived final state](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/signed-dv/FINAL_STATE.md) and the cycle-22 critique record GO.
14. Every comparison uses PDG Breit–Wigner (running-width) masses, and the
    text calls them pole masses. physres5's complex-pole inputs lower M_Z by
    34.1 MeV and M_W by 28.5 MeV. Item 12 of §3 gives the consequences.

**Research threads:**

15. Derive κ. signed-dv `OPUS_IDEAS.md` item 1 proposes tree-level matching
    of candidate UV completions onto O_H and O_HD, to test whether
    c_H ∝ g′² emerges with κ = C_F/C_A. The candidates are a real singlet, a
    custodial triplet, a hypercharged scalar with a kinetic-mixed U(1), and
    the 2HDM alignment limit. hans `OPUS_IDEAS.md` item 3 proposes extending
    the conditional no-go to all orders in the T_R³ spurion and adding
    one-loop matching in the two boundary models.
16. Harden the look-elsewhere statistic, as both `OPUS_IDEAS.md` files
    propose: decoy targets for an empirical null, a description-length prior,
    windows set by the experimental σ, and a trials factor over the modelling
    choices.
17. Build one dated input file with Monte Carlo propagation to κ, the sum rule
    and the FCC-ee statement, including the complex-pole conversion (both
    `OPUS_IDEAS.md` files).
18. Find a bound-state origin for the negative root (Bethe–Salpeter or
    anti-bound state), as the signed-dv referee report proposes. It would give
    physres5's partner branch a dynamical source.
19. Settle the physical meaning of μ = 106.58 GeV (106.54 GeV on the
    complex-pole anchor) and the fate of the 96–107 GeV positive-branch tower.
20. hans cites p = 1.564×10⁻⁶ but its repository lacks `look_elsewhere.py`
    (hans `OPUS_IDEAS.md` item 1). This folder now holds both.

## 6. Curator checks

`curator_checks.py` needs numpy, scipy and sympy. It runs in about 10 s and
writes nothing. Its inputs are:

- PDG 2024 and PDG-Live 2026 values, as recorded in
  [the original manuscript](draft/fused_manuscript.tex) and [input record](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/signed-dv/hans-extras/literature/experimental_inputs.md);
- G_F = 1.1663788×10⁻⁵ GeV⁻²;
- physres5's complex-pole M_Z = 91.1538 GeV and M_W = 80.3407 GeV, from
  `manuscript/sections/03_pole_observable.tex`.

| Tag | Check | Result |
|---|---|---|
| C1 | exact identities | x₊ + x₋ = −J; x₊x₋ = −J; x₋ = −x₊/(1 − x₊); cos²θ_dV = (3/8)F_dyn; trace and determinant ratios both 3/8 |
| C2 | manuscript eq. (pauli) | determinant has the wrong sign: char. poly λ² + Jm²λ + Jm⁴ |
| C3 | Table 1 | entries off by 1.5–2.4 MeV from ratio × M_Z |
| C4 | FCC-ee offsets | 7.9 MeV vs ATLAS 2024; 5.2–5.6 MeV vs PDG 2024; 11.9–12.3 MeV vs PDG-Live 2026 |
| C5 | m_H input dependence | derived numbers use 125.25 ± 0.17; χ² refit 0.26 / 0.99 / 4.7 for 2 dof |
| C6 | spurion sign | signed rule gives 119.41 / 178.19 GeV; magnitude rule gives 125.30 / 174.11 GeV |
| C7 | anchor dependence | §3 item 12. Sum-rule residual −25.0 / −42.5 GeV² on the Breit–Wigner anchor and +9.4 / −8.1 GeV² on the complex-pole anchor, for m_H = 125.20 / 125.13 |
| C8 | α endpoint | 1/α = 135.29 uncorrected, 132.26 corrected; 1/α_Gμ = 132.10 |
| C9 | look-elsewhere recount | window 10⁻⁵: A 2.76×10⁻⁶, B 1.56×10⁻⁶ (reproduces the script). Window = dV residual 3.1×10⁻⁵: A 8.5×10⁻⁶, B 5.1×10⁻⁶. Window = 1σ (3.3×10⁻³): A 9.1×10⁻⁴, B 5.3×10⁻⁴ |
