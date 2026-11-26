# Issue #3 recall pass (aspect-ratio family)

Date: 2026-11-26. Entries drawn with `shuf` from `manuscript/references.bib` and `notes/lean/`.

Random bibliography entry inspected:
- `AsbothOroszlanyPalyi2016` (arXiv:1509.02295), read from the arXiv PDF, ch. 1.

Consequence:
- Eq. (1.1) puts the intracell hopping \(v\) on \(|m,B\rangle\langle m,A|\) and the intercell hopping \(w\) on \(|m+1,A\rangle\langle m,B|\), with the chain starting on \(|1,A\rangle\). §1.3.1, Eq. (1.21), places the zero-energy edge state on \(|1,A\rangle\) for \(v=0,w=1\). §1.5 gives winding number 1 for \(v<w\). The note's conventions (\(v=1\), \(w=\sqrt\gamma\), termination on \(A_0\), edge atom for \(\gamma>1\)) match. The source-inventory entry now records these locations.

Random local Lean-style note inspected:
- `notes/lean/O4SourceKernel.lean`.

Consequence:
- `CHMCurrentEntryData` carries `photonZeroReference` and `currentEntryEqualsJ` as separate obligations. In the aspect-ratio family the photon-zero condition (vanishing response at \(J=0\)) gives only \(\gamma\le1\), and the square-root shape is a further datum. This matches Appendix D, `app:target-equal-hopping`, which lists the selector separately from the \(J=0\) condition. No new Lean axiom is needed; the open selector stays in `OPEN_ISSUES.md`.

Issue-ledger consequence:
- None beyond the existing equal-hopping entry in `OPEN_ISSUES.md`.
