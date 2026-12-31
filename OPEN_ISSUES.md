# Open analytical issues

## Next calculations, 1 January 2027

1. **Predict the weak currents from the geometry** ([#24](https://github.com/arivero/physres5/issues/24), [Appendix E](manuscript/sections/F_lens_poles.tex)). The lens holonomy orders the vector harmonics. Its concentrated limit gives the proposed mass ratio and $|g_{WWZ}|/e=1/\sqrt3$. At any finite radius the same angular sector gives $g_{WWWW}/e^2\ge4|g_{WWZ}/e|^2$. Compute the transverse WW scattering amplitude after subtracting known poles, including the radial exchange and scalar terms. Test a changed angular or gauge embedding with a finite stabilized metric and matter currents. Require a common vacuum ray, a positive scalar Hessian including metric fluctuations and a cutoff that controls charged pair production. Withhold the measured W pole, the cubic vertex and the higher charged state when fixing inputs.
2. **Test both flat-tower scales** ([#20](https://github.com/arivero/physres5/issues/20), [comparison](notes/electroweak_chain_literature.md#6-a-second-observable-for-the-flat-tower)). Specify the quark profile and fold the coherent neutral and charged propagators with the experimental likelihoods. For quarks and leptons at the same endpoint test the interference dips near 3.2 and 3.55 TeV together with the pole shifts. A fit with contact operators alone must cut below the zero and control the truncation.
3. **Carry chiral matter through the recombination** ([#10](https://github.com/arivero/physres5/issues/10)). Test the original plane and the quadric separately. Compute the thresholds from the gauge and flux data described below.
4. **Fix the physical charged sector** ([#13](https://github.com/arivero/physres5/issues/13), [circle determinant](family/chats-regge-kk/devries-regge-kk-research-project/claim-ledger.md#a-signed-circle-determinant-for-the-charged-pairs)). The periodic Dirac example gives an interior minimum. Derive the charges, statistics, boundary phases, masses and competing terms of the electroweak bundle in one action.
5. **Determine the global orientifold projection** ([#14](https://github.com/arivero/physres5/issues/14), [endpoint calculation](family/dv2/paper/d10-new-advances-2026-05-25.tex)). Test whether the unprojected 20:12 split can descend to a consistent mixed quotient. Specify the involutions, group closure, discrete field, image fluxes and localized charges. Ordinary O8 pairs cancel the required odd flux.

## Physical interpretation and matching

- **Physical origin of the signed exchange ([Appendix D](manuscript/sections/E_signed_currents.tex)).** The action on a doublet and a traceless matrix gives the two internal Casimirs. Derive which normalized currents see the respective positive modes. The proposed singlet exchange assumes the negative projection, one copy per channel, a unit coefficient and complete exchange. Determine whether a physical interaction selects these data. Derive the scalar potential and its pole correction. A canonical potential with the shifted magnitude as its tachyonic coefficient gives 176.99 GeV, while direct identification with a pole gives 125.153 GeV. The latter is a [conditional test](notes/signed-branch-tests-2026-12-31.md).

- **Matching beyond a constant kinetic correction.** For the two-neutral-pole action with standard currents, changing the same constant kinetic coefficients in all amplitudes cannot reach the measured charge and Fermi rate at the proposed pole ratio. The first neutral moment fixes the tree Fermi scale and requires a nonnegative heavy contribution. The pair logarithms and the optional charged-singlet exchange in Appendix D have independent inputs. Derive the heavy masses in one vacuum, the light lepton content and couplings, and the difference between static and pole amplitudes including the finite electroweak thresholds. Keep the charge and muon corrections independent of the target masses.

- **Quark vertices and a predictive threshold ([paper](papers/charged-recombination.pdf), [source](papers/charged-recombination.tex), [issue 10](https://github.com/arivero/physres5/issues/10)).** A change from the plane to the quadric allows supersymmetric colour flux. A common recombination has nonzero holomorphic up and down vertices. Its tree ratio exceeds $13/16$. Determine whether the same gauge data can lift the 129 vectorlike doublet pairs at the separated point and the six vectorlike down pairs remaining on the smooth branch. Calculate the correction to $K_Y-13 K_2/3-4 K_3/3$ without choosing it from the light pole. Check the neutral variance and static contact in the same action. The original plane and the realization of three chiral families remain separate questions.

- **A colour-preserving elliptic transition ([calculation](notes/elliptic-weak-transition.md)).** A split anticanonical gauge divisor fixes one tree-level coupling relation. A D7 recombination realizes the neutral doublet product and the compact flux in the Sen limit. It lacks an elementary up-type singlet and retains vectorlike states. Determine whether an intersecting up-type curve can carry consistent gauge data through the transition. Derive which doublets remain light, their kinetic metric and the threshold combination in §9 without using a W or Z pole. The two-neutral-pole and contact tests (15)–(16) use the same charges.

- **Weak divisor and determinant sector ([working note](notes/weak-divisor.md)).** In the proposed $M^{1,1,1}$ lift the charge lattice and the electric Betti kinetic term give $K_Y/K_2=21/8$. The fixed-shift positive chain then misses the target even when the allowed hypercharge lifts are varied. The finite Calabi filling gives the wall moments in (12), pole and current tests in (16)–(20), and the combined low-energy contact bound (23). Derive the actual light charged sector and both current profiles in one vacuum. In particular determine whether a dynamical determinant field and its induced connection exist on the endpoint cover, and whether kinetic matching can satisfy pole, parity and electromagnetic contact measurements together. The wrapped-state and flat-space matching assumptions are open.

## Questions remaining after the chain studies

- Derive the lepton profile, relative shifts and a physical scaling of the link couplings from one vacuum. The earlier finite-chain construction supplies current kernels but leaves the light pole ratio conditional.
- Test the Higgs couplings, charged decays, higher poles and loop matching together. The registered W and leptonic-angle comparison uses Standard Model loops. A mass fit alone leaves the absolute charge and muon thresholds undetermined.
- See the [archived chain decisions](CLOSED_ISSUES.md#chain-studies) for assumptions, bounds, numerical inputs and the status of the original GitHub issues.

## Matter and further source questions

The [comparison of two links](family/kkFable/notes/2026-06-11-option-b-hypercharge-locus-and-matter.md#a-common-representation-test-on-two-links)
specifies candidate representations. Derive which wrapped states couple to the Betti vector and compute their masses and chirality. For the [three singlets on the flag](family/kkorchestra/out/D6_FERMION_BRIDGE.md#three-equal-equivariant-contributions-from-a-root-orbit)
derive a commuting weak action, a reason for selecting that bundle and a projection that preserves a chiral sector. The [January ledger](CLOSED_ISSUES.md#results-of-1-january-2027) distinguishes the completed representation counts from these questions.

The manuscript still contains conditional source-completion targets in
Appendix C and the route sections.  The remaining analytical work is organized
there as theorem targets: ordered electroweak assignment, source-kernel
derivation, pole matching, scalar or auxiliary branch identification,
electromagnetic endpoint normalization, Regge survival, brane-scaling
admissibility, and Hodge/superconnection reduction.
