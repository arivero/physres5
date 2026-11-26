# Issue #2 recall pass (positive finite chain)

Date: 2026-11-26. Entries drawn with `shuf` from `manuscript/references.bib` and `notes/lean/`.

Random bibliography entry inspected:
- `WittenG2Anomaly2001` (hep-th/0108165), local PDF `references/pdfs/25_Witten_Anomaly_Cancellation_G2_hep-th-0108165.pdf`, abstract and introduction.

Consequence:
- Chiral matter at \(G_2\) singularities is consistent through anomaly inflow from the bulk C-field. The positive chain is bosonic and quadratic, so it carries no anomaly condition by itself. If its \(J=0\) mode is to become a \(U(1)_{\rm em}\) photon of a localized \(G_2\) sector, the charge lattice entering the gauge-generator item of §10 of `notes/positive_finite_chain.md` inherits the inflow condition. This is already covered by the "gauge generator" hypothesis listed in Appendix D, `app:target-positive-chain`.

Random local Lean-style note inspected:
- `notes/lean/ParentDirectoryLoop34.lean`.

Consequence:
- `KKFixingImport` lists `positiveBranchGaugeSpectrum`, `negativeBranchModulusFixer`, `gaugeZeroCandidate` and `diagonalMinusJOpen`. The chain realizes the first as the light pole of a positive action, supplies the third as the \(J=0\) mode with residue \(1/(1+N\varepsilon)\), and avoids the \(-J\) diagonal entirely. It assigns \(x_-\) to the excluded growing transfer solution, so a modulus-fixer reading of the negative branch needs a sector outside this chain.
- `BranchInvolutionTarget` asks for an involution exchanging the branches. In the chain the inversion of transfer roots \(r\mapsto r^{-1}\) acts as \(x\mapsto -x/(1-x)\) and exchanges \(x_+\) and \(x_-\) at every \(J\). §6 of the note now records this.

Issue-ledger consequence:
- None beyond the existing #2 entry in `OPEN_ISSUES.md`.
