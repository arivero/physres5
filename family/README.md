# The de Vries–Rivero family

The ten projects below study the proposed pole relation
$1-x_+(3/4)/x_+(2)$. Start with [the shared results](IDEAS.md).
[Section 3](IDEAS.md#3-closed-routes) gives the calculation and scope of each
closed route. The links in that table point to the evidence before consolidation.

## Canonical files

| Project | Read first | What to use it for |
|---|---|---|
| [chats-regge-kk](chats-regge-kk/SUMMARY.md) | [Boundary-current manuscript](chats-regge-kk/devries-regge-kk-research-project/codexVersion.tex) and [claim ledger](chats-regge-kk/devries-regge-kk-research-project/claim-ledger.md) | Current normalization, geometric couplings and the assumptions behind the pole map. |
| [dv2](dv2/SUMMARY.md) | [D10 calculations](dv2/paper/d10-new-advances-2026-05-25.tex) and [vacuum construction](dv2/paper/d10-unified-boundary-current-vacuum.tex) | Contact terms, the current metric and endpoint charge balance. |
| [dvFable](dvFable/SUMMARY.md) | [Tests of the quadratic coefficients](dvFable/SUMMARY.md) | Hypotheses, admissible deformations and the June registration. |
| [physres6](physres6/SUMMARY.md) | [Electromagnetic coupling](physres6/manuscript/main.tex) | The extra assumption connecting the compactification scale and the vacuum. |
| [marathon](marathon/SUMMARY.md) | [Casimir ladder](marathon/main.tex) and [references](marathon/refs.bib) | Root identities, conjugates, tower and historical attribution. |
| [kkorchestra](kkorchestra/SUMMARY.md) | [Relative gain](kkorchestra/notes/Relative_Gain_Source_Action_Admission_Test.md), [custodial lecture](kkorchestra/out/M3_DOUBLET_CUSTODIAL_LECTURE.tex), [reduction](kkorchestra/out/ELECTROWEAK_REDUCTION_STATUS_REPORT.md) | A two-channel Hessian, its normalization and geometric tests. |
| [kkFable](kkFable/SUMMARY.md) | [Matter representations](kkFable/notes/2026-06-11-option-b-hypercharge-locus-and-matter.md) and [ladder](kkFable/notes/2026-06-11-option-b-d5d6d7-ladder.md) | Charge selection, tensor modes and metric dependence of flux energies. |
| [signed-dv](signed-dv/SUMMARY.md) | [Signed spectrum](signed-dv/draft/fused_manuscript.tex) and [current pole comparison](../manuscript/sections/E_signed_currents.tex) | Opposite shifts, scalar normalization and the observable sum. |
| [golden](golden/golden.md) | [The quantized quartic](golden/golden.md) | Two original scale choices, proposed tests and corrections. |
| [weak](weak/SUMMARY.md) | [Scalar seed](weak/PAPER.tex) and [extended model](weak/model/paper/main.tex) | Potential curvature, mixing and parameter count. Use the corrected normalization in the summary. |

## Using the archive

Edit the canonical file for each result. Keep an issue-dependent source until
its question is settled. [Issue 13](https://github.com/arivero/physres5/issues/13)
still protects the original Hosotani calculation. The [D6 fermion bridge](kkorchestra/out/D6_FERMION_BRIDGE.md)
contains the equivariant count. The [matter calculation](kkFable/notes/2026-06-11-option-b-hypercharge-locus-and-matter.md)
compares both links with one twist rule. The [January ledger](../CLOSED_ISSUES.md#results-of-1-january-2027)
maps all thirteen rescued observations to their current derivations.

The [September collection at the pre-triage revision](https://github.com/arivero/physres5/tree/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family)
preserves earlier drafts, reports and file manifests. For example, use
`git show f1d01bc:family/dv2/SUMMARY.md` for its original file list. Some
source notes cited by those projects were never imported. Their references
identify provenance and require independent verification before use.
Earlier PDF editions of the Claude draft, the PRL letter and supplement,
and the dv2 self-consistency draft are historical copies. Their TeX sources
are available at the pre-triage revision linked above.
The active [manuscript](../manuscript/main.pdf) now places the chain tests
in Appendix C, the signed branches in Appendix D and the ordered gauge spectrum in Appendix E. Older project labels
refer to the [earlier layout](../manuscript/mainlargo.pdf).

## Lineage

```
ChatGPT corpus ──► chats-regge-kk ──► dv2 ──► dvFable
                        │                        ▲ cross-import
kkorchestra ──► kkFable ─────────────────────────┘

physres5 ──► physres6 ──► marathon (synthesis; also draws on golden and signed-dv)
hans ⇄ signed-dv (same prompt, same night; merged manuscript in signed-dv)
weak (2026-05-16) ─► golden, golden2 (2026-05-26, same matrix and scale)
```

In `~/physres5lineage/` the projects keep their dependencies: dvFable
symlinks dv2 and kkFable symlinks kkorchestra (relative links), and
kkorchestra's notes cite PDFs under the old path `~/physres6/references/`,
now `~/physres5lineage/physres6/references/`.
