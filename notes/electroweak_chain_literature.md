# Literature for the electroweak chain

Sources for the [note on electroweak chains](electroweak_chain_sources.md). A literature search by a Claude model on 22 December 2026 checked the original sources at the cited equations unless indicated otherwise. Section 6 contains the independent flat-interval calculation and source comparison of 1 January 2027. No person has reviewed the page.

## 1. The tree-level relation between angle and W mass

The [note](electroweak_chain_sources.md) derives $s_\theta^2M_W^2=(1+d)\pi\alpha/(\sqrt2\thinspace G_F)$ with $0\le d\le\delta$. Below, n is the number of interior sites and eps the weight of one of them. The two remarks are derivations of the literature report, checked numerically there.

1. **d ≥ 0 fails for some interior masses.** Concavity alone gives d ≤ n·eps.
   - Counterexample: n = 12, eps = 0.3, with a mass term of 0.01 (in units of the link scale) on the first interior site only, gives d = −0.0120. The light-W profile rises above its site-0 value beyond the vev.
   - Either condition is sufficient for d ≥ 0: eps·n(n−1) ≤ 2, for any interior masses; or every interior site, taken alone, has a W mass of at least the physical M_W.
2. **S and U involve two different quantities.** Write d_W for d, and define d_Z by 1 + d_Z = (1 + n·eps)/(1 + F_Z′(−M_Z²)), where F_Z is the Z boundary self-energy.
   - Then αS = 4s²c²d_Z and α(S+U) = 4s²d_W, so αU = 4s²(d_W − c²d_Z).
   - The formula U = 4s⁴d/α needs d_Z = d_W, which is approached for large interior masses or long chains. For small masses and custodial vevs U tends to 0, as in the papers below. A quartet-dominated chain with small masses gives U < 0.
   - S ≥ 0 needs the same condition as d ≥ 0, with M_Z in place of M_W.

| Paper | Statement (equation) | Difference from the note |
|---|---|---|
| Georgi, [hep-ph/0408067](https://arxiv.org/abs/hep-ph/0408067) | (6.8)–(6.10): neutral-current angle s1², M_W² = e²v²/4s2². (6.15): S = (4/α)(s1² − s2²) > 0. (6.13), (6.17): T = U = 0. This is the relation of the note with 1+d = s1²/s2². | First order in 1/g_j², one U(1), custodial breaking, no upper bound |
| Chivukula et al., [hep-ph/0406077](https://arxiv.org/abs/hep-ph/0406077) | (6.13): αS = 4s²c²M_Z²(Σ_Z − Σ_M), U = 0. (7.1): αS − 4c²αT > 0 | Higgsless; small or negative S needs T < 0 |
| Chivukula et al., [hep-ph/0408262](https://arxiv.org/abs/hep-ph/0408262) | (3.15): Ŝ = M_W²Σ_r > 0, "always strictly positive". (3.16): T̂ = 0 | Fermions on any one SU(2) site; zero-momentum parameters |
| Casalbuoni et al., [hep-ph/0405188](https://arxiv.org/abs/hep-ph/0405188) | (18), (21): ε3 = g²Σ y_i(1−y_i)/g_i² ≥ 0, zero only if a link is cut | Open linear moose, lowest order |
| Barbieri, Pomarol, Rattazzi, [hep-ph/0310285](https://arxiv.org/abs/hep-ph/0310285) | Sec. 5, (19): S > 0 for any warp factor | 5D SU(2)×SU(2)×U(1), no Higgs |
| Barbieri et al., [hep-ph/0405040](https://arxiv.org/abs/hep-ph/0405040) | (20): Ŝ, T̂, W, Y for bulk SU(2)×U(1) with a bulk Higgs | Flat continuum version of the chain with a doublet; no sign theorem |
| Agashe et al., [0704.1821](https://arxiv.org/abs/0704.1821) | Sec. 4: S > 0 for a bulk Higgs with any metric and profile | Closest to the mechanism of the note; custodial group; no general proof with kinetic mixing |
| Cabrer et al., [1011.2205](https://arxiv.org/abs/1011.2205) | (10)–(12): S integrand ≥ 0, U ≃ 0, T free | Closest gauge structure (bulk SU(2)×U(1), any Higgs profile); leading order |

**Fermion distribution with S = 0**

- **Ideal delocalization**, [hep-ph/0504114](https://arxiv.org/abs/hep-ph/0504114), (5.7), (5.25): fermion weights follow the light-W profile, g_i x_i = g_W v_i^W. Then Ŝ = T̂ = W = 0 and Y ≠ 0, (5.21).
- **Bulk SU(2)×U(1) with a Higgs**, [1103.1388](https://arxiv.org/abs/1103.1388), (3.24): a flat fermion density gives S = W = Y = 0 and leaves T. In the chain that means weights 1 : eps : … : eps (translation of this page).

## 2. Limits on Φ+++ and Φ++

| State and decay | Limit | Source | Photon fusion used? | W coupling needed? |
|---|---|---|---|---|
| Charge 3, scalar, stable (cτ above a few m) | 820 GeV | [2003.11494](https://arxiv.org/abs/2003.11494), recast of ATLAS 36 fb⁻¹ | Yes, plus Drell–Yan | No |
| Charge 3, spin 1/2, stable | 1390 GeV | ATLAS 139 fb⁻¹, [2303.13613](https://arxiv.org/abs/2303.13613) | Yes, plus Drell–Yan | No |
| Φ++ → W+W+, Y = 3/2 quartet | 260 GeV | [2312.13356](https://arxiv.org/abs/2312.13356), Table 8, recast of ATLAS 139 fb⁻¹ | No | No |
| Same, T3 = 1/2 | 288 GeV | [2501.09796](https://arxiv.org/abs/2501.09796), Fig. 5 (read from the figure, ±30) | No | No |
| Φ++ → W+W+, triplet | 350 GeV; 230 GeV via W* | ATLAS 139 fb⁻¹, [2101.11961](https://arxiv.org/abs/2101.11961) | No | Only for 230 GeV |
| Φ+++ → 3W, prompt | None published | [1802.09251](https://arxiv.org/abs/1802.09251): 5σ reach 325 (600) GeV at 100 (3000) fb⁻¹ | No | Yes, includes W* modes |

**What survives with photon-mediated pairs only**

- **Stable Φ+++:** 820 GeV stands. That scalar has T3 = 0, and Z exchange changes its Drell–Yan rate by only −10% (u quarks) or +6% (d quarks). With the 139 fb⁻¹ limits an estimate is 1.0–1.05 TeV, assuming equal efficiency for spin 0 and 1/2.
- **Prompt Φ++:** 260–288 GeV stands for 100% W+W+, because T3 − Qs² = 0.04 makes production almost purely photonic. Adding photon fusion gives about 300 GeV (estimate).
- **Prompt Φ+++:** applying the ATLAS four-W limit to six W with equal acceptance gives 350 GeV, or 420 GeV with photon fusion. This is an indicative estimate.
- **Displaced decays** (0.1 mm to about 1 m): no charge-3 search was found.

**Which regime applies.** Babu, Nandi and Tavartkiladze ([0905.2710](https://arxiv.org/abs/0905.2710), (3.7)) give Γ(3W) = 3g⁶v_Φ²M⁵I/(2048π³M_W⁶), with I = 0.22 at 500 GeV (integral computed for this page). If the light-W coupling at the scalar's site is reduced by a factor x, Γ scales as x⁶v_Φ² (derived here). At M = 300 / 500 / 800 GeV:
- Prompt (cτ < 0.1 mm) needs x³v_Φ > 2.4×10⁻³ / 1.5×10⁻⁴ / 2.9×10⁻⁵ GeV.
- Stable (cτ > 10 m) needs x³v_Φ < 7.5×10⁻⁶ / 4.6×10⁻⁷ / 9.2×10⁻⁸ GeV.

The August 2026 reanalysis [2608.03988](https://arxiv.org/abs/2608.03988) concerns the leptonic search only.

## 3. The effective leptonic angle

Inputs to the PDG 2026 listing average 0.23148(12), which is their plain weighted mean:
- **LEP+SLD** 0.23153(16); **Tevatron** 0.23148(33); **ATLAS** 7 TeV 0.2308(12).
- **CMS** 8 TeV 0.23101(53), 13 TeV 0.23152(31), τ polarisation 0.2319(19); **LHCb** 7+8 TeV 0.2314(11), 13 TeV 0.23147(50).
- The preliminary ATLAS 8 TeV value 0.23140(36) enters only the review's combination, 0.23150(13), Eq. (10.67).

**0.23154(6)** is a Standard Model prediction from measured inputs (review Tables 10.2, 10.3). The global fit gives 0.23152(5), Table 10.5.

## 4. What would sharpen the test

Each line gives the present error first.

- **Δα_had, 0.00010:** lattice QCD plus perturbation theory already gives 0.027821(34)(35), so 0.00005. Reaching 0.00003 needs half the lattice error and a higher matching scale ([2607.03370](https://arxiv.org/abs/2607.03370)).
- **m_t, 0.27 GeV (plus 0.52 theory):** 0.20 GeV with profiled tt̄+jet, 0.6 GeV without profiling; depends on theory progress ([2504.00672](https://arxiv.org/abs/2504.00672), Sec. 8).
- **M_Z, 2.0 MeV:** no official target was found. LHCb has 8.3 ⊕ 3.9 MeV, expects about 100 times more data and "could challenge" LEP ([2505.15582](https://arxiv.org/abs/2505.15582)). FCC-ee would reach 0.1 MeV.
- **α_s, 0.0009:** about 0.0005 within ten years, mainly from lattice ([2203.08271](https://arxiv.org/abs/2203.08271), Table XIII).
- **M_W missing orders, 4 MeV:** 1 MeV ("conservative") or 0.1 MeV ("aggressive"), both undated ([2609.18607](https://arxiv.org/abs/2609.18607), Table 5). The missing α²α_s term is now known, +3.14 MeV ([2603.06571](https://arxiv.org/abs/2603.06571)); its authors give no new error.
- **M_W experiment, 7.7 MeV:** about 5 MeV ([2504.00672](https://arxiv.org/abs/2504.00672), Sec. 1).
- **sin²θ_eff, 0.00012:** ATLAS alone projects 0.00015 ([1902.04070](https://arxiv.org/abs/1902.04070), Table 27), so about 0.00009 combined (estimate). It dominates the error on d: 5.2×10⁻⁴, against 1.9×10⁻⁴ from M_W and 1.1×10⁻⁴ from Δα_had.

PDG 2026 fits use neither new result. The lattice value is 2.2σ above PDG's 0.02758(10) and would move the predictions by about −4 MeV in M_W and +0.00008 in sin²θ_eff (estimate).

## 5. Scalar couplings to W pairs along a chain

The search covered INSPIRE titles, full-text queries and two citation lists. No version for longer chains with site scalars was found, and one could have been missed.

| Paper | Formula | In the notation of the note |
|---|---|---|
| Kanemura et al., [1301.7303](https://arxiv.org/abs/1301.7303), (6), (7), Table I | κ_h = Σ_i C_i v_i R_ih/v with C_i = 2[T(T+1) − Y²]; septet: cosβ cosα + 4 sinβ sinα | κ_k for any scalars at one site (A = 1); the septet has C = 16 |
| Grinstein et al., [1401.0070](https://arxiv.org/abs/1401.0070), (6)–(8) | Σκ_i²/C_i = 1 before mixing | Shares add to one, at one site |
| Abe, Chen, He, [1207.4103](https://arxiv.org/abs/1207.4103), (2.24b), (2.35), (2.36) | κ_h = (r³cosα − sinα)/(1+r²)^{3/2}, r = f2/f1; κ_h² + κ_H² = (1+r⁶)/(1+r²)³ for every α | Two links: Σ(v/f_k)⁶, and the bound on any mixture |
| Accomando et al., [1208.0268](https://arxiv.org/abs/1208.0268), (23), (24) | κ = a_h(1−z²) + c_h z², z² = f1²/(f1²+2f2²), a_h and c_h free; leftover WW growth ∝ (1−3z²+3z⁴+3z⁶)/4 − κ² | Three links: share-weighted mean, and Σ(v/f_k)⁶ (identified here) |
| Foadi et al., [hep-ph/0312324](https://arxiv.org/abs/hep-ph/0312324), (3.9) | WW growth of a chain without scalars falls by 1/(N+1)² | N+1 equal links: Σκ_k² = 1/(N+1)² |
| Gaugephobic Higgs, [hep-ph/0611358](https://arxiv.org/abs/hep-ph/0611358), (2.9) | ξ = Σ_k g²(WWH_k)/g²(SM) | The sum for a bulk Higgs; couplings are numerical only (κ = 0.54 at V = 300 GeV, Table 1) |
| Csáki et al., [hep-ph/0305237](https://arxiv.org/abs/hep-ph/0305237), (5.22), (5.23) | A Higgs at the interval's end couples ∝ v f_W(πR)² and decouples as v → ∞ | A_k at the far end; earliest example found |
| Top-triangle moose, [1101.6023](https://arxiv.org/abs/1101.6023), (4), Table III; also [1108.4000](https://arxiv.org/abs/1108.4000), (6) | f = v sin ω, κ = sin ω | Doublet at site zero, κ = √s0 |
| Dilaton, [0708.1463](https://arxiv.org/abs/0708.1463), (10) | κ = v/f | The common modulus |

**Unitarity sum rule**

- **Published rule:** Σκ_i² − 4Σb_r² = 4 − 3c²M_Z²/M_W², with b_r the W+W+ coupling of doubly charged scalars in units of gM_W. It is due to Gunion, Haber and Wudka and was read in [1401.0070](https://arxiv.org/abs/1401.0070), (17), (26). Heavy vectors add a term, [1207.4103](https://arxiv.org/abs/1207.4103) (2.33).
- **The chain of the note:** neutral 0.28845 minus doubly charged 0.20258 equals the gauge side, 0.08587. The rule held for every n and eps tried. With doublets alone both sides give 0.23780.
- **κ_W < 1 for doublets and bifundamental links:** [1507.01185](https://arxiv.org/abs/1507.01185), (II.18), has Σκ² = 1 − 3ξ_V²M_W²/M_W′² for one heavy W′ and custodial symmetry.
- **Short chains allow more:** κ_W ≤ 0.68 at n = 1, 0.55 at n = 2 and 0.54 from n = 3 (eps → 0, the same VEVs; repeated on 25 December).

**S and T with coupling κ**

- **[0706.0432](https://arxiv.org/abs/0706.0432)** gives a replacement rule with κ = cos α, (2.10): Ŝ, T̂ = a_{S,T}[κ² ln m_h + (1−κ²) ln Λ] + b_{S,T} (unnumbered), so m_eff = m_h(Λ/m_h)^{1−κ²}, (2.13). It leaves the constants a_{S,T} unspecified.
- **Explicit form**, [1306.4644](https://arxiv.org/abs/1306.4644), crediting [0706.0432](https://arxiv.org/abs/0706.0432): S = +(1−κ²)/(12π) ln(Λ²/m_h²), (3.19); T = −3(1−κ²)/(16πc²) ln(Λ²/m_h²), (3.20). The function `leading_log` of the calculations agrees.
- **Which Λ:** the W′ mass in a moose. The three-site result, [hep-ph/0607191](https://arxiv.org/abs/hep-ph/0607191), (1.1), (1.2), has these coefficients below M_W′ and −41/(24π), −3/(32πc²) above it. If a second neutral scalar restores unitarity, Λ is its mass: [1409.1709](https://arxiv.org/abs/1409.1709), (VII.28), (VII.29).

**κ_V = 1.023 ± 0.026**

- **Inputs:** ATLAS 1.035 ± 0.031 (all channels, [2207.00092](https://arxiv.org/abs/2207.00092)) and CMS 0.99 ± 0.05 (H → WW* only, [2206.09466](https://arxiv.org/abs/2206.09466)). The average is their plain weighted mean. The full CMS combination, 1.014 ([2207.00043](https://arxiv.org/abs/2207.00043)), is listed without an error and left out.
- **Assumptions in both:** one factor for W and Z, one for fermions, and no decays beyond the SM, so the total width follows from κ_V and κ_F.
- **κ_W alone** has no PDG average: ATLAS 1.02 ± 0.05, CMS 1.06 ± 0.07. The value 0.537 of the chain lies 9.7 and 7.5 standard deviations below. With extra decays allowed and κ_V ≤ 1, ATLAS finds 1.00 (+0.00, −0.02), so the exclusion survives without the assumption on the width.

**Interior multiplets.** Tree unitarity requires g_i²(n²−1)√n ≤ 16π√3 with n = 2T+1 ([1202.5073](https://arxiv.org/abs/1202.5073), (18), (22)). At the interior coupling g²/eps (applied here) the quartet needs g²/eps ≤ 2.9, so eps ≥ 0.15, and isospin three needs eps ≥ 0.62. The septet at site zero passes.

**Partly read:** [1902.04070](https://arxiv.org/abs/1902.04070), [2511.03883](https://arxiv.org/abs/2511.03883), [2609.18607](https://arxiv.org/abs/2609.18607) and [2203.08271](https://arxiv.org/abs/2203.08271) (relevant sections), [2608.03988](https://arxiv.org/abs/2608.03988) (first two pages), and for section 5 the sections with the cited equations. The paper of Gunion, Haber and Wudka was not opened.

## 6. A second observable for the flat tower

### Pole shift and interference zero

Take a flat interval of length $L=\pi/M_c$, $SU(2)\times U(1)$ in the bulk, a single canonical Higgs doublet and the light leptons at $y=0$, a free far end and no localized kinetic terms. $M_c$ is the first mass before breaking. Specify the quark current separately. At tree level a boundary current sees coupling $g$ to the constant mode and $\sqrt2g$ to each excited cosine. In units of the squared zero-mode coupling the unbroken propagator is

$$
 G(s)=\frac1s+2\sum_{n\ge1}\frac1{s-n^2 M_c^2}
     =\frac{L}{\sqrt s}\cot(L\sqrt s).
$$

One can obtain this identity by solving $f''+s f=0$ with $f'(L)=0$ and taking the ratio of the boundary value to its inward derivative, with the normalization fixed by the pole at zero. A boundary mass $m_0^2$ is a rank-one insertion. Summing insertions gives $G_m=G/(1-m_0^2G)$, equivalently $G_m^{-1}=\sqrt s\tan(L\sqrt s)/L-m_0^2$. The orthogonal photon and massive neutral combinations use the same $G$. This is the boundary action of [Barbieri et al., §5.1, Eqs. (16)–(19)](https://arxiv.org/pdf/hep-ph/0405040#page=11).

Three consequences use the same $M_c$.

1. With $\eta=L^2/3$, the light squared mass is $m^2=m_0^2(1-\eta m_0^2)+O(\eta^2 m_0^6)$, while $G_m(0)=-1/m_0^2$ for a broken generator. A boundary Higgs rescaling at fixed $L$ gives $\partial\ln m/\partial\ln v=2/[1+2mL/\sin(2mL)]$. The unit Higgs coupling is the decoupling limit.
2. **All same-boundary tree exchanges vanish at $\sqrt s=M_c/2$**, including the sum of the photon and neutral tower exchanges. The zero persists for any finite boundary mass in these directions. This is a statement about the specified annihilation amplitude. Widths, loops, finite resolution, backgrounds, crossed channels and extended quark profiles change the observed dip.
3. At low momentum the heavy contact coefficient between distinct boundary fermions of given chirality, in the convention of $G(s)$, is $-\eta(g^2T_3^f T_3^{f'}+g'^2Y_fY_{f'})$. The charged channel uses the same $\eta$ and the usual ladder generators. In the universal oblique convention $\mathcal W=\mathcal Y=\eta m_W^2$ at leading order. A bound on one helicity or one oblique parameter requires a matching calculation before use on this correlated direction.

For the input set $\alpha(0),G_F,Z^2$, put $w_0=g^2 v^2/4$, $z_0=w_0/c^2$, $t^2=s_\theta^2/c^2$, $c^2=1-s_\theta^2$. The photon residue and the static charged amplitude fix $e,v$. Holding the neutral pole fixed gives $\delta\ln z_0=\eta z_0$ and $\delta\ln z_0=-(1-t^2)\delta\ln s_\theta^2$. Thus

$$
 \delta\ln W^2=-\delta\ln s_\theta^2-\eta w_0
 =\frac{2t^2}{1-t^2}\eta w_0+O((\eta w_0)^2).
$$

This calibration compares two W predictions made without a measured W. The required shifts in [issue 20](https://github.com/arivero/physres5/issues/20) use the separate Standard Model loop references of the [main text](../manuscript/sections/09_status_and_tests.tex). The estimates use the tree tower correction, omit mixed heavy-sector loops and use $t^2\simeq0.287$.

| W shift over the reference | Required $\eta w_0$ | Approximate $M_c$ | Same-wall amplitude zero |
|---|---:|---:|---:|
| 16.8 MeV | $5.2\times10^{-4}$ | 6.4 TeV | 3.2 TeV |
| 13.7 MeV | $4.2\times10^{-4}$ | 7.1 TeV | 3.55 TeV |

With the earlier 4.8 MeV uncertainty held fixed, the second comparison is about 2.9 standard errors. The earlier inferred top mass belongs to the first calculation. A new inference would need the dependence of the updated prediction on the top input. The first-level estimates have substantial uncertainty because $M_c$ scales as the inverse square root of the shift. The radius is a fitted parameter here.

### What the published bounds actually test

All numbers below are lower limits at 95% confidence or credibility under the cited analyses. The table entries were read from rendered primary PDFs. Historical fits use different data selections and theory assumptions.

| Source | Limit on $M_c$ | Application |
|---|---:|---|
| [ATLAS, 7 TeV, Fig. 9 and Table 14](https://arxiv.org/pdf/1209.2535#page=25) | 4.16 or 4.71 TeV | Same-point fermions, neutral KK photon and Z with interference and $\sqrt2$ enhancement. The two observed limits use priors flat in the fourth or second coupling power. |
| [CMS, 8 TeV, sections 3.6 and 9.7](https://arxiv.org/pdf/1408.2745#page=31) | 3.40 TeV | Charged single-lepton search with localized fermions and a bulk Higgs. The Higgs placement differs here. |
| [Cheung and Landsberg, Table I](https://arxiv.org/pdf/hep-ph/0110346#page=22) | 2.8 TeV for $\mu,\tau$, 4.5 TeV from Bhabha, 6.6 TeV combined LEP2, 6.8 TeV all data | Virtual exchange in the TeV-scale extra-dimension benchmark. The stronger combinations include quark data, with HERA and Tevatron data in the last one. |
| [Barbieri et al., §5.1](https://arxiv.org/pdf/hep-ph/0405040#page=11) | 4.5 TeV precision data, 6.3 TeV LEP2, 6.4 TeV combined | Universal boundary fermions and boundary Higgs. The bulk-Higgs combined limit in §5.2 is 6.1 TeV. |

For a common fermion boundary the 6.4 TeV central estimate lies below the historical 6.6 TeV LEP combination and near the 6.4 TeV precision combination. The 7.1 TeV estimate lies above both. A different quark profile changes this comparison already at tree level. For a normalized quark density $p_q(y)$ the $n$th relative coupling is $\sqrt2\int_0^L p_q(y)\cos(n\pi y/L)\,dy$. A flat density kills all excited overlaps before symmetry breaking, and the opposite endpoint inserts $(-1)^n$. The purely leptonic subsets apply independently of that choice and do not reach either central estimate.

[CMS EXO-25-001, §7.1 and Figs. 3, 7](https://arxiv.org/pdf/2610.04782#page=12) constrains a joint $\mathcal W,\mathcal Y$ region using signed dilepton masses through 6 TeV and overflow. Its EFT interpretation assumes a scale well above that range. The full propagator changes sign within the data range for both estimates above. The isolated finite-width resonance templates in Fig. 10 also differ from this two-tower amplitude. A present-day exclusion requires the coherent propagator with a specified quark profile, widths and the experimental likelihood, or a controlled cut below the zero with the correlated contact operators. The historical comparison settles which published limits transfer directly. The collider reinterpretation remains open.

## 7. Further estimates from the original review

The following three estimates come from the 22 December 2026 review and remain conditional.


- **Kinetic terms at site zero are independent counterterms.** A prediction from induced interior terms needs them to dominate, δ ≫ 1. The light masses are then linear in the shifts, M² = ΣJ/ΣK, and the de Vries function is lost.
- **How a decoupled interior can feel g and g′.** Loops of the gauge bosons at site zero, which align the vacuum, are the only channel.
- **Three limits that can be sharper.** The ceiling of 574 GeV on the charge-three scalar follows from tree unitarity and stability at one site, so couplings between sites do not weaken it (a check with two sites gave 574.4 GeV). Fields of isospin 7/2 with |Y| ≤ 2 already reach κ_W = 1.00. For a common dilation of all VEVs with canonical fields F ≥ 397 GeV holds even with one interior site, so κ ≤ 0.62.
