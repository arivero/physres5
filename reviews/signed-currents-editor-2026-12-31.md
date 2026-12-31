# Spin and current matching review

31 December 2026 · [Manuscript source](../manuscript/sections/E_signed_currents.tex) · [Dated comparison](signed-branch-tests-2026-12-31.md)

## Lightweight editor

The model list had no editor below GPT-5.5. GPT-5.6 Luna reviewed the new appendix, the sections on the negative branch and conclusions, and the bibliography. The following is the editor report with the resolutions.

- In the spin argument, state which action defines the Casimir and which symmetry permits the exchange. The revision specifies left multiplication on the first factor and diagonal invariance of the two singlets. It spells out the rank-one condition and the difference between rational functions on a tower and interpolation at two levels.
- Limit saturation to the normalized exchange and distinguish a free hypercharge coefficient. The insertion now specifies the unit norm, both projections and the overall coupling assumption.
- Limit the Higgs exclusion to a canonical single radial field. State the quadric hypothesis when applying the mass bound and give the missing lepton inputs for muon decay. The tests now state these restrictions explicitly.
- Replace qualitative rankings of scalar interpretations with the matching conditions for potentials, poles and compactification modes. Section V now distinguishes the two-channel determinant from an effective theory retaining only a positive mode. Its opening uses the cited pole comparison and omits the repeated priority claim.
- Repair the incomplete sentence after the wide display in the conclusion. Qualify the mass-prediction significance, tree coupling bounds, static alternatives and parameter count. The conditional SM inference of the top mass is retained.
- Identify the internal references by archive or working manuscript, revision and date. The new external citations have publication or listing information. The editor also suggested a paper-wide bibliography style pass before journal submission. The inherited bibliography outside this calculation retains its existing format.

## Source and note recall

A random draw from the bibliography selected Fabbri1999Harmonics. The entry and the existing inventory record for Eqs. (3.21)–(3.22) and Table 3 distinguish modes that start from the same internal harmonic. The spin labels in this appendix require a further current map before a vector pole can be identified. No compactification mass formula was imported.

The local note draw selected [NegativeBranchScalar.lean](../notes/lean/NegativeBranchScalar.lean). Its source package calls for the same operator, projection, inner product, normalization and observable kind. The appendix specifies these for the reduced functional. The physical scalar potential and matching remain in the open ledger. The Lean-style note records obligations and supplies no proof of the identification.

## Analytical scope

A trace over the two unit modes and a trace over complete spin multiplets give different results. A single charged pole and two canonical neutral poles yield the first-moment reconstruction. The independent sign check on the heavy contribution survives constant changes of kinetic coefficients. Momentum dependence and independent contact interactions change the hypotheses. The test of complete exchange uses one common Z uncertainty. The measured W enters a separate diagnostic.

The first manuscript build identified two long displays in the neutral and threshold equations. The revision reduces the horizontal spacing and separates the gauge-index expressions from the current matching.
