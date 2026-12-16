# Open analytical issues

Active analytical entries:

- **Equal-hopping selector (GitHub #3).** A diagonal electroweak product gauge group realizes every homogeneous twist with primitive unit link charges. In the finite chain the metric-corrected ratio of total endpoint current strengths equals the bulk hopping ratio raised to the number of links. Fixed nonzero photon charge and subexponentially growing strengths at the two interior ends force equal hopping in the length-independent family. Universality alone allows geometric site couplings. A regular compact interval supplies the growth bound, and a flat bulk selects equal hopping exactly. At fixed proper length the ordinary continuum limit sends each fixed bulk mass to zero in lattice units and produces the static boundary stiffness proportional to the bulk mass times its hyperbolic tangent. Derive a physical scaling and current probes that retain the assigned shifts and decouple the added poles. A uniform perturbative bound on every site conflicts with the infinite-chain limit. See Appendix D and [the derivation](notes/electroweak_chain_sources.md).

The manuscript still contains conditional source-completion targets in
Appendix D and the route sections.  The remaining analytical work is organized
there as theorem targets: ordered electroweak assignment, source-kernel
derivation, pole matching, scalar or auxiliary branch identification,
electromagnetic endpoint normalization, Regge survival, brane-scaling
admissibility, and Hodge/superconnection reduction.
- **Absolute scale tie (GitHub #4).** The W/Z ratio and a W-mass measurement
  excluded from the predictions test the angular relation through
  \(\Delta\bar r\); with Standard Model loops the de Vries W mass exceeds the
  SM prediction by \(17.0\pm4.9\) MeV.
  The physres6 scale tie \(\zeta=1\) needs the source model's matching scale,
  photon-generator normalization and the separate thresholds
  \(\delta_e=0.012917\), \(\delta_\mu=0.023013\).  Until they are computed,
  \(\zeta\) is a free parameter.  Sec. IX, `sec:status-scale-tie`.
- **W-mass registration and second consequence (GitHub #5).** Sec. III registers the pole-convention W mass \(80.3446\pm0.0018\) GeV against the PDG 2026 input (pull \(-1.32\sigma\); \(-1.55\sigma\) with the ratio applied to listed Breit–Wigner masses), dated 16 December 2026. Open: the source model's own \(\Delta\bar r\) and \(Z\)-vertex correction, which decide whether the pure-\(T\) reading (\(\Delta\sin^2\theta_{\rm eff}=-(0.98\pm0.28)\times10^{-4}\)) holds; the mass and decay assignment of the charge-three scalar, now a free input; the decomposition of the \(4.9\) MeV theory error with `calculations/ew_scale_tie.py`, and the update of that script and of `calculations/ssh_aspect_ratio.py` to the 2026 W input, both deferred to the calculation phase.
- **Positive-chain source data (GitHub #2).** A replicated electroweak link theory now supplies a photon generator, site currents and positive transverse gauge kernels. With aligned canonical interior scalars and a common link operator, matching both assigned shifts and the tree neutral-current angle excludes a single weak irrep and requires a scalar component with electric charge magnitude at least three. A doublet plus a hypercharge-three-halves quartet realizes the target at a specified positive VEV ratio. The weak angle, absolute shift, VEV ratio, link scales, kinetic hierarchy and absence of a boundary Higgs term remain source inputs. Derive these data from a vacuum and establish scalar and quantum pole matching. See Appendix D and [the derivation](notes/electroweak_chain_sources.md).
