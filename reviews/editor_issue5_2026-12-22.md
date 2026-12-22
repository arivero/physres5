# Editor report, issue 5 (22 December 2026)

Scope: added lines of the uncommitted working tree in the seven files named in the task. Items are ordered by importance.

## Symbols and consistency

- `manuscript/sections/09_status_and_tests.tex:238` — “\(0\le d\le\sum_iK_i\)” — **Category:** symbol / two values for one bound (Appendix D has \(\delta=\sum_{i\ge1}K_i\), and \(K_0=1\)) — **Replacement:** “\(0\le d\le\sum_{i\ge1}K_i\), where \(K_i\) is the site kinetic weight of Appendix~\ref{app:target-gauge-chain-higgs}”.

- `manuscript/sections/D_theorem_targets.tex:380` — “\(v_2^2+9v_4^2)/v^2\)” and \(\kappa_k=(v/\varphi_k)s_k\) (line 374) — **Category:** symbol undefined here; \(v\) is a radial parameter at line 74 — **Replacement:** after line 375 add “Here \(v=246.2\) GeV is the Standard Model vacuum value.”

- `manuscript/sections/D_theorem_targets.tex:385` — “A field \((T,Y)\)” — **Category:** \(T\) used for the generator (line 349), the isospin, and in `09_status_and_tests.tex:278` the oblique parameter — **Replacement:** “A field of weak isospin \(T\) and hypercharge \(Y\)”; at line 353 add “where \(T\) in \(V_4\) denotes the quartet isospin generators and \(\tau\) the doublet ones.”

- `README.md:42` — “(status: derived at tree level and checked by two model reviewers, NOVELTY; …)” — **Category:** unresolved placeholder — **Replacement:** insert the novelty statement, for example “new as a derivation in this repository”, after confirming it.

## Contrast formulas

- `notes/electroweak_chain_sources.md:147` — “The square-root onset of $x_+$ alone breaks B by the factor $1/c_\theta$.” — **Category:** emphatic “alone” — **Replacement:** “In the small-$J_Z$ limit the square-root onset of $x_+$ gives a violation of B by the factor $1/c_\theta$.”

- `notes/electroweak_chain_sources.md:104` — “and the whole departure from the Standard Model sits in the ratio of the two masses. This is a shift of $T$ alone.” — **Category:** emphatic “alone”, metaphor — **Replacement:** “The departure from the Standard Model is in the ratio of the two masses, a shift of the oblique parameter $T$.”

- `notes/electroweak_chain_sources.md:155` — “the interior enters low energies through the two light masses alone” — **Category:** emphatic “alone” — **Replacement:** “the low-energy data of the interior are the two light masses.”

- `notes/positive_finite_chain.md:373` — “This is a one-parameter fit, and the angle supplies no second check of the onset.” — **Category:** negative framing — **Replacement:** “The angle determines the single fit parameter; a check of the onset requires a second datum.” (Merge with the sentence “A test of the onset needs a second datum”.)

## Adjectives doing the work of a test

- `README.md:42` — “The Standard Model value, $0.23153\pm0.00006$, agrees equally well.” — **Category:** adjective for a test (the deviations are 0.4σ and 0.6σ) — **Replacement:** “The registered value lies within $0.6\sigma$ of the measured values and the Standard Model value, $0.23153\pm0.00006$, within $0.4\sigma$.” (Verify against the two listed measurements.)

- `notes/electroweak_chain_sources.md:175` — “With $\lambda_2'$, $\lambda_4$ and $\lambda_5$ of size one” — **Category:** undefined range — **Replacement:** “With $|\lambda_2'|,|\lambda_4|,|\lambda_5|\le1$ the mass is at most $349$ GeV.” (Confirm that this is the scanned range.)

## Hard-to-parse sentences

- `OPEN_ISSUES.md:21` — “The source therefore needs a common modulus with \(F\simeq v\), or a site-zero doublet … or interior multiplets of isospin three or more.” — **Category:** sentence over 30 words, \(F\) and \(v\) undefined — **Replacement:** “The source therefore needs one of three additions. (i) A common modulus of all VEVs with decay constant \(F\simeq v=246\) GeV. (ii) A site-zero doublet carrying at least \(0.92\) of \(M_W^2\), with interior shifts that restore the ratio. (iii) Interior multiplets of isospin three or more.”

- `manuscript/sections/09_status_and_tests.tex:264` — “In the doublet--quartet chain a boundary doublet that restores \(\kappa_W\ge0.971\) carries at least \(0.92\) of \(M_W^2\). At fixed \(J=3/4,2\) on the interior sites it brings the W mass within …” — **Category:** unexplained threshold, unclear “it” — **Replacement:** “In the doublet--quartet chain, \(\kappa_W\ge0.971\) (two standard deviations below the average) requires a boundary doublet carrying at least \(0.92\) of \(M_W^2\). With \(J=3/4,2\) kept on the interior sites, the W mass then lies within \(1.8\) MeV of the Standard Model value.”

- `manuscript/sections/09_status_and_tests.tex:253` — “They lie \(0.4\sigma\) and \(0.6\sigma\) above … The Standard Model value differs from them by …” — **Category:** unclear referent — **Replacement:** “The PDG and LEP/SLD values lie \(0.4\sigma\) and \(0.6\sigma\) above Eq.~\eqref{eq:status-leptonic-angle}. The Standard Model value differs from these two values by \(0.4\sigma\) and less than \(0.1\sigma\).”

- `manuscript/sections/D_theorem_targets.tex:397` — “Both have three free inputs.” — **Category:** unclear referent — **Replacement:** “The Standard Model and this chain each have three free inputs.”

- `manuscript/sections/D_theorem_targets.tex:419` — “The couplings \(g\) and \(g'\) belong to the boundary site, so a decoupled interior leaves Eq. … as a condition on that site or on gauge kinetic terms generated in the interior.” — **Category:** over 30 words; a decoupled interior versus interior kinetic terms is unclear — **Replacement:** “The couplings \(g\) and \(g'\) belong to the boundary site. A source of Eq.~\eqref{eq:appendix-coupling-ratio} must therefore act on that site or generate gauge kinetic terms in the interior.”

- `manuscript/sections/D_theorem_targets.tex:422` — “Dynamical selection of the vacuum inputs, a source for …, and loop corrections to the tree matching remain open.” — **Category:** sentence over 30 words — **Replacement:** “Four items remain open: dynamical selection of the vacuum inputs; a source for a modulus with \(F\simeq v\) or for a boundary doublet; a source for Eq.~\eqref{eq:appendix-coupling-ratio}; and loop corrections to the tree matching.”

- `notes/electroweak_chain_sources.md:157` — “has its minimum, $0.231$, near the W mass, so $1-C_\ast=0.2231$ is reached by the running couplings at no scale.” — **Category:** inverted syntax — **Replacement:** “has its minimum, $0.231$, near the W mass; the running couplings therefore reach $1-C_\ast=0.2231$ at no scale.”

- `notes/electroweak_chain_sources.md:214` — “The data ask for $F\simeq v$, a noncanonical metric on the space of VEVs.” — **Category:** metaphor; apposition equates $F\simeq v$ with a metric — **Replacement:** “The data require $F\simeq v$, which needs a noncanonical metric on the space of VEVs.”

- `notes/electroweak_chain_sources.md:153` — “In this chain B is the result of a compensation: the concavity of $x_+$ raises the W mass and a vacuum that violates custodial symmetry lowers it.” — **Category:** pronoun referent — **Replacement:** “In this chain B results from a compensation: the concavity of $x_+$ raises $M_W$, and the custodial-violating vacuum lowers $M_W$.”

- `README.md:42` — “it reaches at most $0.54$ of the Standard Model Higgs coupling to the W pair” preceded by a long “The Higgs data exclude …” — **Category:** sentence over 30 words with status clause — **Replacement:** “With canonical scalars and no scalar at the boundary site, the doublet and quartet chain reaches at most $0.54$ of the Standard Model Higgs coupling to the W pair. The Higgs data exclude it.”

## Resolution

All items were applied on 22 December 2026. The novelty statement of `README.md` was set after the literature report of the same day.
