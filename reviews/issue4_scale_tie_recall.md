# Issue #4 recall pass (scale tie and HEPfit convention)

Date: 2026-11-26. Entries drawn with `shuf` from `manuscript/references.bib` and `notes/lean/`.

Random bibliography entry inspected:
- `PDGZListing2025` with its source-inventory entry (`context/source_inventory.md`, current electroweak input audit).

Consequence:
- The listing gives \(M_Z=91.1879(20)\) GeV and \(\Gamma_Z=2.4955(23)\) GeV as mass-dependent-width parameters. Sec. III uses them for \(\zeta_\mu\) and \(\Delta\bar r_{\rm req}\). The issue's frozen inputs (91.1876, 2.4952) shift \(\Delta\bar r_{\rm req}\) from 0.036228 to 0.036221, a change of \(7\times10^{-6}\) against the propagated error \(4.6\times10^{-5}\). HEPfit's internal \(\bar M_Z\) uses a tree-level Z width; the resulting \(\Delta\bar r_{\rm SM}\) spread (0.037223 against 0.037319) is below the theory error \(2.6\times10^{-4}\), and Sec. III states both.
- The forwarded helper report on arXiv:2112.07274 supplied a second published SM prediction (\(80.3545\pm0.0057\) GeV, Table I). The ported formula gives 80.3544 GeV at those inputs. Sec. III, the source inventory, the script and its test now carry this cross-check, with the note that the published fits use HEPfit's semi-analytical implementation.

Random local Lean-style note inspected:
- `notes/lean/ParentDirectoryLoop31.lean`.

Consequence:
- `O10SingleSourcePackage` requires `v_supplied` and `same_source_variable`. The physres6 scale tie is a `v_supplied` datum (\(v=\sqrt2M_-(2)\), i.e. \(\zeta=1\)). Sec. IX shows that this datum reaches measured inputs only through the thresholds \(\delta_e,\delta_\mu\) at a stated matching scale. The O10 package is therefore incomplete for an absolute coupling claim until it also carries the threshold map; this is the open entry for #4 in `OPEN_ISSUES.md`.

Issue-ledger consequence:
- The #4 entry in `OPEN_ISSUES.md` already names the thresholds; no new entry.
