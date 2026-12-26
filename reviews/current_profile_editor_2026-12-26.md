# Appendix D current-profile editor report

Date: 2026-12-26

Editor: GPT-5.6 Luna (closest available model; the requested pre-5.5
lightweight editor was unavailable in this session).

Scope:
- Only `manuscript/sections/D_theorem_targets.tex`, subsection
  `Charged poles from neutral current data` (lines 641--796 in the reviewed
  working tree).
- Review criteria: project scientific style, banned contrast formulas,
  journalistic language, and adjectival positioning. No manuscript changes
  were made.

Result: Pass with minor optional wording alerts.

Findings:
- No instances of the banned contrast patterns (`not ... but`, `rather than`,
  `not merely`, or close variants) occur in this subsection.
- The exposition is affirmative and equation-led. Technical adjectives such
  as `positive definite`, `canonical`, `strictly positive`, `ideal`, and
  `admissible` have mathematical or model-specific roles and do not need
  removal.
- Line 652, `The cost of preserving the angle product`, is mildly metaphorical
  and journalistic relative to the surrounding derivation. A more neutral
  heading would be `Constraint from preserving the angle product` or
  `Residue constraint at fixed angle product`.
- Line 700, `Indeed,` is filler and can be removed without changing the
  argument: `The vector f_t minimizes ...`.
- Line 703, `The endpoint profiles are a and, by the spectral limit as
  t\to1, the ideal profile`, is compressed. If retained, state explicitly
  which endpoint corresponds to which profile; this is a clarity edit rather
  than a style violation.
- Line 752, `The heavy pole in that case requires a probe other than the chosen
  lepton current`, is understandable but could use the physical reason:
  `the chosen lepton current has no residue for the heavy pole, so another
  probe is required`.
- The headings `Two distinct predictions` and `Lepton realization and
  remaining freedom` are descriptive and acceptable. The use of `ideal
  delocalization` is a cited technical term, not decorative adjectival prose.

Disposition: No blocking editorial issue. The three wording suggestions are
optional; the subsection may remain unchanged while preserving the project's
style constraints.

## Resolution

The revision uses the heading “Residue constraint at fixed angle product”,
removes the introductory adverb, gives both endpoint profiles separately
and identifies the vanishing heavy charged residue in the ideal limit.
