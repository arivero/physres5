# DeVries String agentic manuscript project

This repository develops the DeVries String manuscript. Start with the [main PDF](manuscript/main.pdf), [open questions](OPEN_ISSUES.md) and [family index](family/README.md). The [GPT-6 model assignments](AGENTS.md#agent-models) cover analytical calculations, source audits, manuscript expansion, LaTeX compilation, independent referees, conceptual review and editing.

## Predicting a charged spectrum from neutral data

In the finite model of [Appendix F](manuscript/sections/G_finite_currents.tex),
**two identified heavy neutral pairs predict the light W, the light Z
and the next charged mass**. The [inverse](manuscript/sections/G_finite_currents.tex#L392)
uses the traces and products of the squared masses at two known levels.
It requires the subdivision and a choice of which gauge path is longer.
Neither measured light mass enters. A third pair and the current
residues test the construction. No such heavy pairs are assumed observed.

The paths have a stable minimum including their length fluctuations.
The boundary condition $\delta=2b$ and equal gauge coefficients give
the proposed mass ratio. Aligned Higgs doublets give the usual light
tree vertices and $g_{W_1 WZ}=0$. A Higgs confined to the junction
gives a different [pole shift and higher coupling](manuscript/sections/G_finite_currents.tex#L565).

With a calibrated neutral inverse, [three neutral rates](manuscript/sections/G_finite_currents.tex#L722)
determine the charged line shape even with junction absorption.
This cancellation requires a real interior and the same diagonal
weak correction in the charged and neutral channels. The
[fermion logarithm](manuscript/sections/G_finite_currents.tex#L912)
illustrates how individual poles and vertices can move.
[Issue 24](https://github.com/arivero/physres5/issues/24) remains open
for the microscopic matching and ultraviolet dynamics.

The [source map](context/source_inventory.md#calculations-transferred-from-the-neighbouring-projects)
traces the length, current, determinant and interference tests to
recent work in ConnesKK, QCDString and PhysRes2.

## Which vector gets which mass?

[Appendix E](manuscript/sections/F_lens_poles.tex) gives a geometric
example. A flat gauge connection on a lens space leaves a photon and
selects the first charged and first massive neutral harmonics at
$J=3/4$ and $2$. One Yang–Mills trace on a prescribed family of
warped intervals gives $W^2/Z^2\to x_+(3/4)/x_+(2)$ without using a
measured W mass. The limit is singular.

The same profiles fix $|g_{WWZ}|/e\to1/\sqrt3$. The next charged
harmonic carries two thirds of the squared vector overlap in the
$WZ$ channel. The first coupling disagrees with the one-doublet
electroweak tree current. At finite radius, matching the one-doublet
cubic at $C_*=x_+(3/4)/x_+(2)$ requires another neutral vector coupled
to WW within about 7% of the Z mass if Z is the lightest massive
neutral vector. The radial metric alone cannot match both canonical
vertices before the extra modes are integrated out.
The [transverse scattering test](manuscript/sections/F_lens_poles.tex#L318)
uses the energy dependence of a polarized WW amplitude and requires
no couplings to fermions. It needs the relative phase between the
forward and backward amplitudes.
The aligned graph has a vanishing extra tree contribution in this
projection. The difference follows from the gauge profiles.

Two independent tests use different geometries. On the [flag manifold](family/kkorchestra/out/D6_FERMION_BRIDGE.md#three-equal-equivariant-contributions-from-a-root-orbit)
three line bundles give three colour singlets, with the weak action
still to be supplied. A [flat interval](notes/electroweak_chain_literature.md#pole-shift-and-interference-zero)
predicts a zero of the tree annihilation amplitude at half the first
compactification mass when quarks and leptons share a boundary.

## Spin and the two negative branches

[Appendix D](manuscript/sections/E_signed_currents.tex) of the [manuscript](manuscript/main.pdf) derives the doublet and adjoint blocks of one signed functional. An exchange between two normalized singlets gives $\kappa\le 3/8$, with equality for complete exchange. The choice of exchange and the identification with the weak currents remain hypotheses. The [dated tests](notes/signed-branch-tests-2026-12-31.md) compare the sum $F^2+m_H^2$ independently of $\kappa$ and distinguish the measured W from the charged pole derived from the positive roots.

The neutral residues determine a charged mass and a tree Fermi scale. With one charged pole and a common momentum-independent kinetic form, the measured charge and Fermi constant would require a negative heavy neutral contribution at the proposed ratio. The appendix calculates the leading gauge logarithms of massive vectorlike pairs and a possible charged-singlet contribution to muon decay. The vacuum spectrum and lepton couplings needed for full matching are open.

## A compact orientifold with nonzero quark Yukawa couplings

The [manuscript](papers/charged-recombination.pdf) and [TeX source](papers/charged-recombination.tex) give a D7 recombination on a ruled threefold over $\mathbb P^1\times\mathbb P^1$. Changing the surface permits primitive colour flux and a nonzero sum of up-type residues. Four additional curves in the residual brane make the down vertex nonzero in the same vacuum. The net index is one family. The leading kinetic relation predicts too large a squared-mass ratio for the de Vries target, and extra vectorlike matter remains. The [open tasks](OPEN_ISSUES.md) include its mass spectrum and the corresponding threshold calculation.

## Electroweak working notes

The [elliptic transition](notes/elliptic-weak-transition.md) gives a four-dimensional candidate for electroweak breaking with a surviving electromagnetic section. It derives a tree-level relation among the three gauge couplings and states which vacuum data the pole calculation requires. The [weak divisor](notes/weak-divisor.md) compares the geometry with a localized membrane solution and a finite radial action. The two reductions use different physical currents.

## Immediate objective

Produce a self-contained manuscript that makes the following construction precise:

\[
Q(J)=\mu^2\begin{pmatrix}0&\sqrt J\\ \sqrt J&-J\end{pmatrix},
\qquad
x^2+Jx-J=0,
\qquad J=s(s+1),
\]

with positive branch

\[
x_+(J)=\frac{\sqrt{J^2+4J}-J}{2},
\]

and electroweak comparison

\[
\sin^2\theta_{dV}=1-\frac{x_+(3/4)}{x_+(2)}=0.22310132\ldots.
\]

The manuscript must explain the observable target as a pole-spectrum statement,

\[
\sin^2\theta_{\rm pole}=1-\frac{M_{W,\rm pole}^2}{M_{Z,\rm pole}^2},
\]

then identify which claims are derived, which claims are numerical coincidences, which claims are conjectural, and which analytical calculations remain.

The [positive finite-chain note](notes/positive_finite_chain.md) gives a positive quadratic action. In the stated joint limit its light pole converges uniformly to $\mu^2x_+(J)$, the added poles decouple and the zero-mode residue tends to one (status: derived for the free chain; the gauge generator, current map, coefficient ratio and electroweak assignment are hypotheses; [issue #2](https://github.com/arivero/physres5/issues/2)). It also derives the boundary spectral moments and limit orders, the half-line kinetic correction $0.117422\,\varepsilon$ to the angle and, for the two positive Casimir samples, a one-sided angle bound and a boundary-weight test derived from the chain's spectral measure. A uniform estimate for the spatially smeared real-time two-point function of the canonical boundary field, the massless $J=0$ sector included, gives explicit rates in each spatial dimension (status: new, derived for the free chain; unreviewed by a second reader; [issue #6](https://github.com/arivero/physres5/issues/6)).

The same note derives a one-parameter Marchenko–Pastur/SSH family of positive chains (status: derived for the free chain; new as a construction in this repository; the selector is open). The de Vries square-root onset is its equal-hopping point $\gamma=1$. The measured pole ratio with the assigned Casimirs fixes $\gamma=0.99825\pm0.00132$ with the PDG 2026 input (in general $\gamma-\varepsilon$), a value 1.3 standard deviations below one. A replicated electroweak gauge group supplies a two-current selector. For a fixed homogeneous twist, a nonzero limiting photon charge and subexponentially growing endpoint current strengths force equal hopping. Matching the two shifts and the weak neutral-current angle with canonical aligned scalar VEVs requires a scalar charge of magnitude at least three. A doublet and a quartet realize the target with matched VEVs. The dynamical source of these inputs remains open. [Gauge-chain derivation](notes/electroweak_chain_sources.md) · [Issue #3](https://github.com/arivero/physres5/issues/3).

Sec. III and Sec. XVI of the manuscript separate the archived physres6 scale tie from the angular relation (status: derived tree-level map plus a cited Standard Model reference, ported from HEPfit's approximate-formula chain and checked against its published W-mass prediction). The W/Z ratio and a W-mass measurement excluded from the predictions test the angle. Once source thresholds exist, $\alpha(0)$ and $G_F$ each test the scale tie; the thresholds are not yet derived ([issue #4](https://github.com/arivero/physres5/issues/4), script `calculations/ew_scale_tie.py`).

With leptons at the boundary site, the chain fixes $\sin^2\theta\thinspace M_W^2$ by $\alpha$ and $G_F$ up to a nonnegative tower term. The registered leptonic angle is $0.23143\pm0.00006$, against a measured $0.23148\pm0.00012$ and a Standard Model value of $0.23153\pm0.00006$; both predictions lie within $0.4$ standard deviations of the measurement. Tree unitarity and vacuum stability bound the charge-three scalar by $574$ GeV. With canonical scalars and no scalar at the boundary site, the doublet and quartet chain reaches at most $0.54$ of the Standard Model Higgs coupling to the W pair. The Higgs data exclude it. The chain exchanges the custodial relation $M_W^2=c_\theta^2M_Z^2$ for the de Vries relation and keeps the number of free inputs of the Standard Model. A source with both relations would save one parameter and has to fix $g'^2/g^2=x_+(2)/x_+(3/4)-1=0.2872$ (status: derived at tree level and checked by model reviewers on 22 December 2026, with no human review. Georgi derived the angle relation to first order in 2004; the two-sided bound and the parameter count are derived here. The coupling formula is known for one site and for two and three links, and the bound for one heavy $W'$; both are derived here for chains of any length ([literature](notes/electroweak_chain_literature.md)). With leptons at the boundary site a perturbative quartet chain is excluded by the Z-pole angle, so the decoupled chain is strongly coupled inside. The registered numbers assume Standard Model loops, and a source that supplies the Higgs coupling at the de Vries ratio is open). [Derivation](notes/electroweak_chain_sources.md) · [Issue #5](https://github.com/arivero/physres5/issues/5) · scripts `calculations/site_zero_angle.py`, `calculations/charge_three_scalar.py`, `calculations/chain_higgs_coupling.py`.

[The finite pole test](manuscript/sections/D_theorem_targets.tex#L467) ([manuscript](manuscript/main.pdf), [issue 8](https://github.com/arivero/physres5/issues/8)) bounds the W/Z ratio for every positive length of the uniform chain with fixed shifts. A two-site model with larger links can realize an aligned 125 GeV eigenstate at tree level by changing the charged shift and the lepton profile. It then predicts a massive photon replica coupled to that current.

[Charged poles from neutral current data](manuscript/sections/D_theorem_targets.tex#L641) ([issue 9](https://github.com/arivero/physres5/issues/9)) gives a chiral lepton realization and the minimum total photon replica strength for a fixed tree angle product. For two sites, ideal delocalization and the unshifted product predict different W poles from the same neutral data. A continuous deformation of the unrestricted model moves the pole at fixed calibration. A dynamical law for the shifts and profile and the radiative matching remain open.

The massive replicas of the chain supply the vector of a 16-state supersymmetry multiplet ([note](notes/vector_poles_and_multiplets.md), [issue #7](https://github.com/arivero/physres5/issues/7); status: derived at tree level for the free chain, elementary). Their couplings to the boundary currents obey $\sum e_k^2M_k^2=(1+\delta)\thinspace e^2\mu^2$ and vanish in the de Vries limit. The negative root has no residue in a positive chain.

## Reading the project history

The [family index](family/README.md) links each result to its current
source, including the [combined quartic study](family/golden/golden.md).
The [review archive](reviews/README.md) gives the commits for earlier
reports. [The closed ledger](CLOSED_ISSUES.md#chain-studies) separates
completed studies from unresolved questions retired on GitHub.

## Repository layout

- `AGENTS.md` — durable Codex instructions. Keep this concise; task-specific detail lives elsewhere.
- `.codex/config.toml.example` — optional local Codex profile template.
- `.codex-plugin/` and `skills/` — reusable Codex skills for manuscript work.
- `manuscript/` — REVTeX source, sections, macros, figures, and bibliography.
- `calculations/` — analytical notes, numerical checks, and tests.
- `codex_tasks/` — task packets to paste into Codex Cloud or assign to separate Codex agents.
- `prompts/` — prompts for Codex, [concept review](prompts/06_concept_review.md), referee review and chapter work.
- `context/` — project memory, source inventory, style rules, and completion criteria.
- `references/pdfs/` — source PDFs copied from the sandbox.
- `family/` — curated work from the sibling de Vries–Rivero projects (dv2, dvFable, physres6, marathon, kkorchestra, kkFable, signed-dv, golden, weak, and the chats workspace). Start with `family/IDEAS.md`; `family/README.md` maps the folders.
- `scripts/` — build, test, context-pack, and project sanity scripts.

## Local quick start

```bash
cd devries_agentic_project
python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install pytest pyyaml
make test
make manuscript
```

The LaTeX build uses `latexmk` and `pdflatex`. The calculation tests use standard Python plus `pytest`.

## Codex use

Start with a planning pass:

```bash
codex --cd . --ask-for-approval on-request "Read AGENTS.md and codex_tasks/T00_bootstrap_repo.md. Produce an execution plan before editing."
```

For Codex Cloud, push this repository to GitHub, connect the repository in Codex web, then create separate tasks using the files in `codex_tasks/`. The file `CODEX_CLOUD.md` gives the cloud execution order.

## Manuscript work rule

Every nontrivial statement in the manuscript must be one of:

1. derived from equations written in the manuscript;
2. supported by a cited source in `references.bib` and `context/source_inventory.md`;
3. explicitly labeled as conjecture, programmatic interpretation, or open calculation.

## First run checklist

```bash
make inventory
make numbers
make manuscript
make test
```

Then run the Codex task sequence in `codex_tasks/T00_bootstrap_repo.md` through `T09_50_page_expand_compile.md`.

Source records are listed in [the reference catalogue](references/README.md).

## License

Text, figures, PDFs and data: CC BY 4.0 (LICENSE). Code, including
scripts, Lean and code blocks: MIT (LICENSE-CODE). Third-party material
keeps its own terms and is not covered. Please credit Alejandro Rivero
and link the commit used.

For CC BY 4.0, citing this repository alone is sufficient attribution to
Alejandro Rivero. A separate name credit and commit link are optional.

The third-party material exclusion covers externally authored PDFs in
`references/pdfs/` and their extracts in `context/source_fragments/`.
Seven PDFs remain tracked; the six externally authored retained copies are
available under CC BY 4.0 as detailed in [their record](references/pdfs/README.md).
Other reference copies and extracts remain local. The Rivero paper and its
extract are retained separately.
