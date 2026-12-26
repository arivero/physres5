# Lightweight editorial review: finite pole subsection

Scope: only the new material in `manuscript/sections/D_theorem_targets.tex`
(`Finite pole ratio and a retuned two-site model`) and the new paragraph in
`manuscript/sections/09_status_and_tests.tex`.

## Actionable findings

1. **Resolve the epsilon-range contradiction (high priority).** The paragraph
   first states the profile bounds for `0 <= epsilon <= 1/8`, while the next
   displayed bound is labelled `epsilon >= 1/8`. State the exact interval on
   which the integration estimate is proved and whether the result is intended
   for all larger epsilon by monotonicity. As written, the finite-ratio claim
   does not have a clear domain (and the later two-site example uses
   `epsilon=1/2`).

2. **Separate theorem, assumption, and inference.** The sentence beginning
   “The bound applies for `g^2>3/8`...” imports a resolved-channel condition and
   a boundary-coupling lower bound from the cited result, but the exact mapping
   of those hypotheses to this two-link model is not stated. Add the precise
   assumptions or label the inequality conditional on that mapping. Likewise,
   “the solution lies strictly between those profiles” should state the
   continuity/sign argument (and the domain in which the square root is real).

3. **Strengthen the scalar-potential claim’s limits.** The local potential is
   explicitly an effective construction with independently chosen alignment,
   current profile, and charged shift. Say at the first claim that this proves
   existence only for a local effective potential around the selected vacuum;
   it does not provide a microscopic scalar potential, global stability, or
   radiative matching. “The orbit is stationary and the transverse Hessian is
   positive” needs the stated domain/tube and a one-line condition showing the
   claimed Hessian property.

4. **Clarify the residue and extra-pole conventions.** Define the site basis,
   normalization, and sign convention before Eq. (two-site-residue), and state
   whether `e_{A'}` is a coupling to the same current used for `e`. “The
   relative sign uses a positive component at site zero” is too compressed for
   a PRD derivation. Also identify the mass eigenvalue whose ratio is quoted.

5. **Replace compressed/journalistic wording.** “At zero interior weight,”
   “recovering the target,” “retuning the charged shift,” “registered numbers,”
   and “consume the choices” should be replaced by explicit parameter statements
   (e.g. `epsilon=0`, “satisfying the target ratio,” and “fix the two remaining
   inputs”). “A retuned two-site effective potential yields...” should say which
   inputs are imposed and which outputs follow.

6. **Avoid adjectival positioning where the equation carries the content.**
   Consider replacing “light squared mass,” “positive decreasing profile,”
   “normalized constant vector,” “heavy eigenmode,” and “additional pole” by
   the corresponding eigenvalue/profile/eigenmode definitions. This will make
   the branch and pole claims easier to audit.

7. **Remove or rewrite contrast-like fragments.** There is no full “not X, but
   Y” formula in the new text, but “no boundary scalar” and “independently” in
   the construction read as implicit exclusions. State the retained field
   content and the independent choices directly, and avoid relying on contrast
   to carry the claim.

8. **Status paragraph needs a sharper scope.** In `09_status_and_tests.tex`,
   “The registered numbers assume Standard Model radiative matching” is vague:
   identify which numbers and whether the matching is an input, a fitted
   convention, or an unperformed calculation. The next sentences should say
   explicitly that the finite-length result is tree-level and that the aligned
   125 GeV state is a local effective-potential construction whose radiative
   matching remains open. “It changes the charged shift” should name the shift
   or give its defining equation.

## Overall editorial disposition

The new material is close to PRD style in its equation-led structure, but it
should not be treated as publication-ready until the epsilon domain and the
conditional status of the quartet/scattering input are made explicit. The
remaining edits are mostly terminology and scope tightening.


## Resolution

The derivative is integrated on the short interval. Monotonicity then extends the endpoint result to every larger metric weight. The text now specifies the resolved quartet assumption, the boundary coupling, the two current profiles and the sign and normalization of the extra pole. It describes the local potential and its Hessian explicitly. The conclusion distinguishes the static coupling bounds from finite poles and identifies the shift determined by the target mass ratio. Technical terms describing the eigenvalues and the positivity of the profile were retained where used in a proof.
