# Editorial review: `notes/weak-divisor.md`

Editor version: 5.6-luna (requested below-5.5 slot was unavailable).
Review scope: prose and notation only; no scientific claims were changed.

## Overall result

The introduction does start with foundational electroweak theory (lines 5--16), gives the tree relations before the construction, and explicitly labels the first extra assumption at line 25. The proposed effective-theory status and conditional charge/pole tests are stated at lines 3 and 25. This meets the requested structure. The note is generally affirmative and equation-led, with no pervasive journalistic style.

## Required line fixes

- Line 27: “Main result in the proposed theory” is press-release phrasing. Use “Proposed-theory consequences” (or make this a neutral paragraph without a heading). Replace “There are observable obstructions even when an angle can be made to agree” with the specific obstruction(s), or “The pole and current tests remain to be checked.”
- Line 43: “These are not successive free circle quotients” is a rhetorical negative contrast. Use “The projective line labels the divisor family; the construction uses one compact radial truncation of each divisor.” Keep the dimensional clarification in a separate assumption sentence.
- Line 47: “Neither the global Standard Model quotient nor a family count follows by equating group orders” is a negative slogan. Replace with the direct condition: “The global quotient and family multiplicity require an independent bundle and charge analysis.”
- Line 64: “it would be incorrect to identify” is journalistic. Write “The round metric at infinity is distinct from the induced metric at the weak point.”
- Line 112: “is not a doublet” is useful technically but should be direct: “A generic large-N wrapped multiplet has degree-N weak orbit and therefore is not a doublet.” (Define the representation/degree before this sentence if needed.)
- Line 124: “The determinant of a single commuting vector would not construct this scalar” is opaque. State the positive requirement: “The scalar requires the determinant representation of the endpoint matter multiplet.”
- Line 133: replace “It is not a solution of all eleven-dimensional flux equations” with “This restricted extension leaves the full eleven-dimensional flux equations untested.”
- Line 143: “This triple winding is relevant” is journalistic and underspecified. State the consequence: “Thus the endpoint couples to three units of the primitive metric-circle generator in this normalization.”
- Line 170: “In fact its large tension is a reason to require...” should be “Its large tension motivates a separate microscopic mechanism for a light scalar.”
- Line 214: “The unique zero” needs its domain and uniqueness hypothesis. Use “For nonzero H, this section has one zero on P(V); it is p=H^\perp.”
- Lines 239 and 263: replace “particularly simple in the actual Calabi metric” and “actual Calabi metric” with “in the Calabi metric (1)” to remove adjectival positioning.
- Line 381: “the radical does useful work here” is informal. Use “The radical therefore distinguishes the fixed-shift lattice response from smooth radial propagation.”
- Line 632: “The decisive remaining question” is journalistic. Use “The remaining question is which charged fields and kinetic terms...”

## Notation and ambiguity

- Line 16 calls (p_\ell) a “pole observable” while defining the real tree ratio. Rename it “tree charged-lepton asymmetry parameter” and reserve “pole” for the explicitly defined complex/transverse pole quantities.
- Line 70 uses (K) for the geometric vector while (K_{ij}) is the kinetic tensor. Rename the vector (for example (K_{\rm fib})) or state the distinction immediately before the equation. The wall radius (R_w), R generator, and (R_0) also make “R” visually overloaded.
- (\mathcal C) is the pole ratio while (C) is the endpoint charge (lines 16 and 118). Use a distinct charge symbol (e.g. (C_B) or (c)) throughout.
- (S) denotes both the determinant representation/scalar (lines 122--124) and later (S^{1/2}), while (s) is the tautological line in line 209. Call the scalar (\mathsf S) or (\Phi_S), and reserve (S) for one object.
- (u) is the harmonic two-form in line 84 and later a radial/profile variable in the operator discussion. Rename one of them (for example (u_{\rm harm}) and (u(y))).

No additional editorial changes are recommended until these local fixes are applied. Scientific verification of the displayed claims remains outside this review.

## Resolution

The revision names the charged-lepton asymmetry, distinguishes the primitive circle from the kinetic matrix and the Betti charge from the pole ratio, and specifies the domain of the weak section's zero. The introduction now gives the actual consequences of the theory. The working note separates the two induced metrics, the determinant representation and its scalar, and the restriction of a five-form from its dynamical extension. Section-local symbols for the radial variables are defined at their new uses. The source and physics checks covered the kinetic normalization, pole residues and the additional neutral pole between the first Dirichlet zero and the first positive radial photon pole.
