# The quantized quartic and its electroweak tests

Consolidated 31 December 2026 from two May drafts of *Experimental Predictions of String Theory*. The [Codex manuscript](https://github.com/arivero/physres5/blob/743c8caa9434f3014fc7f58d06d09e92a652eaa9/family/golden/golden/quantized_quartic_superstrings_kaluza_klein.tex), the [Claude manuscript](https://github.com/arivero/physres5/blob/743c8caa9434f3014fc7f58d06d09e92a652eaa9/family/golden/golden2/quartic_strings_kk.md) and its [illustrated PDF](https://github.com/arivero/physres5/blob/743c8caa9434f3014fc7f58d06d09e92a652eaa9/family/golden/golden2/quartic_strings_kk.pdf) preserve the original sections and figures. The [September comparison](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/golden/SUMMARY.md) records the historical inputs. Section numbers prefixed by *golden* or *golden2* refer to those drafts.

The proposed spectrum gives a parameter-free ratio after a choice of two internal representations and a common mass unit. The absolute scale, the identification with charged and neutral currents, the scalar observables and the survival of higher modes each require further physical assumptions. The two drafts made different choices. Sections 2 and 3 keep the corresponding predictions separate.

## 1. The quartic and its algebra

### Mass and squared mass

Let $j$ be the internal SU(2) label, $J=j(j+1)$, $z=M/\mu$ and $u=z^2$. The variable called $x$ in *golden* is $z$. In the [main manuscript](../../manuscript/sections/02_casimir_operator.tex) it is $u$. The notation $J^2$ in *golden2* before quantization denotes the classical squared angular momentum, which becomes our $J$. Their $M_\infty$ and $M_*$ both denote $\mu$.

$$
 z^4+Jz^2-J=0,\qquad
 u_\pm=\frac{-J\pm\sqrt{J(J+4)}}2,\qquad
 J=\frac{u^2}{1-u}=\frac{M^4}{\mu^2(\mu^2-M^2)}.
$$

For $J>0$ the two real roots in $z$ are $\pm\sqrt{u_+}$ and the other roots are $\pm i\sqrt{-u_-}$. We write $M_+=\mu\sqrt{u_+}$ and $B_-=\mu\sqrt{-u_-}$ for their magnitudes. At $J=0$ the branches coincide at zero. The positive branch lies below $\mu$ and is strictly increasing because $du_+/dJ=(1-u_+)/(2u_++J)>0$. The inverse rule therefore gives a specific test of a proposed representation once a mass and $\mu$ are supplied.

The two-channel matrix of the main text has trace and determinant $-J$ in the common units. Consequently

$$
 u_++u_-=-J,\quad u_+u_-=-J,\quad
 B_-^2-M_+^2=\mu^2 J,\quad M_+B_-=\mu^2\sqrt J .
$$

On either nonzero solution the other root is $-J/u=-u/(1-u)$. The signed transformation is an involution. The positive quantity $\tilde u=u/(1-u)$ introduced as a winding variable in *golden2* §7 is exactly $-u_-$ on $u_+$. In particular $\tilde u_+=(\sqrt{57}+3)/8$ at $J=3/4$ and $1+\sqrt3$ at $J=2$. A microscopic interpretation as winding would require a compact coordinate, a charge lattice and a transformation of its radius.

### Two stationarity constructions

For $z\ge0$ the polynomial functional of *golden* §§9, 44 and 66 gives

$$
 V(z)=\frac{z^6}{6}+\frac{J z^4}{4}-\frac{Jz^2}{2},
 \qquad V'(z)=z(z^4+Jz^2-J).
$$

For positive $J$, $V''(0)=-J$ and at the positive stationary point $V''=2z^4(2-z^2)/(1-z^2)>0$. Within the basis $Az^6+BJz^4-CJz^2$, the coefficients obey $2B=3A$, $C=3A$ for a common stationary equation at all levels, with $A>0$ for stability. This follows by dividing the derivative by $2z$ and matching the coefficients of $3Au^2+2BJu-CJ$. These conditions test that basis.

The balance in *golden* §48 is $u+J-J/u=0$. On $u>0$ it also follows from

$$
 U(u)=u+J/u+J\log u,\qquad
 U'(u)=\frac{u^2+Ju-J}{u^2}.
$$

The derivative is negative below $u_+$ and positive above. A fixed-angular-momentum rotor with inertia proportional to $z^2$ can supply the inverse term. The logarithm and the relative coefficient still require a derivation. More generally, a positive factor multiplying the stationary polynomial leaves its physical zero unchanged. The two potentials can have different curvature and kinetic normalization. Neither alone assigns a pole mass to the radial excitation.

### The two samples

Taking the lowest two nonzero representations gives $a=u_+(3/4)=(\sqrt{57}-3)/8$ and $b=u_+(2)=\sqrt3-1$. The ordered assignment gives

$$
 C_*=\frac{a}{b},\qquad \frac{W}{Z}=\sqrt{C_*}=0.881418559879\ldots,\qquad
 1-C_*=0.22310132\ldots .
$$

The squared ratio lies in $\mathbb Q(\sqrt3,\sqrt{19})$ because $\sqrt{57}=\sqrt3\sqrt{19}$. Its conjugates come from independently changing the two branch signs. Some are negative. A square in this totally real field has only nonnegative conjugates, hence the unsquared mass ratio requires another quadratic extension. The [Casimir ladder](../marathon/main.tex) develops the field argument. The historical comparison is credited to Hans de Vries, November 2004, in the [reference record](../marathon/refs.bib).

## 2. Spectrum and normalization

### Dependence on the anchor

The following values reproduce *golden* §6. The charged mass **80.3625 GeV is the input** in the running-width convention. This fixes $\mu=106.5616$ GeV. The comparison column names the proposed reading of each pair.

| $j$ | $M_+$ (GeV) | $B_-$ (GeV) | May assignment |
|---|---:|---:|---|
| 0 | 0 | 0 | Photon |
| 1/2 | 80.3625 | 122.3710 | Charged input and Higgs seed |
| 1 | 91.1741 | 176.1347 | Neutral prediction and vacuum scale |
| 3/2 | 96.5240 | 227.8147 | Proposed higher mode |

In a second comparison the September curators used $M_Z=91.1876$ GeV, $M_W=80.3692$ GeV, $m_H=125.20$ GeV, $v=246.21965$ GeV and $m_t=172.7$ GeV. Fixing $\mu$ by that **Z input** gives $\mu\simeq106.58$ GeV, $B_-(1/2)\simeq122.39$ and $B_-(1)\simeq176.16$ GeV. The differences from $v/2$ and $v/\sqrt2$ are about −0.59% and +1.18%. The second magnitude is about 2% above the top input. The two vacuum identifications would require a squared ratio of 2. The actual ratio is about 2.0717. See [N33](../IDEAS.md#3-closed-routes).

For the current pole comparison, $Z^2=\mathrm{Re}\,s_{p,Z}$ and $W^2=\mathrm{Re}\,s_{p,W}$. Convert both running-width inputs by $M_{\rm pole}=M_{\rm BW}/\sqrt{1+(\Gamma_{\rm BW}/M_{\rm BW})^2}$. With the 2026 listing, $Z=91.1538(20)$ GeV gives the **derived** $W=80.3446(18)$ GeV. The independent measurement gives $80.3340(78)$ GeV. The ratio differs by 1.32 standard errors under the assumptions of [Sec. III](../../manuscript/sections/03_pole_observable.tex). Direct use of the running-width masses instead gives 1.55 standard errors. These errors describe the inputs only. The physical pole map and its radiative remainder remain open.

### The proposed radial scale

The separate *golden2* hypothesis $\mu=v\sqrt3/4$ gives $\mu^2=3v^2/16=J_Wv^2/4$. For $v=246.21965$ GeV the scale is about 106.62 GeV. At tree level,

$$
 (M_+(1/2),B_-(1/2))=
 \frac{v}{4}\left(\sqrt{\frac{3(\sqrt{57}-3)}8},\sqrt{\frac{3(\sqrt{57}+3)}8}\right),
$$

$$
 (M_+(1),B_-(1))=\frac{v}{4}
 \left(\sqrt{3(\sqrt3-1)},\sqrt{3(\sqrt3+1)}\right).
$$

With one canonical electroweak doublet, $g^2=4W^2/v^2$ and $g_Z^2=g^2+g'^2=4Z^2/v^2$. The radial assignment gives

$$
 g^2=\frac{3(\sqrt{57}-3)}{32}\simeq0.42655,\qquad
 g_Z^2=\frac{3(\sqrt3-1)}4\simeq0.54904 .
$$

The older tree input ratios were 0.42618 and 0.54864. The archived fractional mass differences for W and Z were $+4.3\times10^{-4}$ and $+3.6\times10^{-4}$. The 2026 running-width W comparison gives approximately $+5.1\times10^{-4}$. The running combination $4\pi\hat\alpha/(\hat s^2\hat c^2)=0.55251$ for $\hat\alpha^{-1}=127.951$, $\hat s^2=0.23122$ is in a separate scheme. A source must relate the Lagrangian vacuum to the Fermi scale. Along the broken-to-unbroken ray the radial hypothesis sends both vector masses to zero together.

### Limits of the tower

From *golden* §7 or direct binomial expansion,

$$
 u_+=\sqrt J-J/2+J^{3/2}/8+O(J^{5/2}),\qquad z_+\sim J^{1/4}
 \quad (J\downarrow0).
$$

At large $J$,

$$
 u_+=1-J^{-1}+2J^{-2}-5J^{-3}+O(J^{-4}),\qquad
 z_+=1-\frac1{2J}+\frac7{8J^2}-\frac{33}{16J^3}+O(J^{-4}).
$$

Thus $\mu-M_+\sim\mu/(2j^2)$ and the spacing at fixed $\Delta j$ is $\mu\Delta j/j^3$ to leading order. Since $-u_-=J+u_+$, $B_-\sim\mu j$. The expansions describe the functions of $J$. Treating every allowed $j$ as a physical state adds a tower hypothesis.

| $j$ | 3/2 | 2 | 5/2 | 3 | 7/2 | 4 |
|---|---:|---:|---:|---:|---:|---:|
| $M_+$ in GeV, historical Z anchor | 96.54 | 99.579 | 101.454 | 102.680 | 103.522 | 104.122 |
| $B_-$ in GeV, same anchor | 227.85 | 279.41 | 331.18 | 383.21 | — | — |

The blank entries lie outside the quoted comparison. An endpoint projection to $j\le1$ removes the entire displayed tower. A pole claim would require nonzero current residues.


## 3. Five dated proposals and the empty window

The *golden2* title page is dated 26 May 2026. Its final content revision, `abc1930`, is dated **27 May 2026**. The following list keeps the order of [§§14.8–14.9](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/golden/golden2/quartic_strings_kk.md#L1167-L1189). These proposals already used the mass information then available. The first three use rounded masses from the historical Z normalization even though the same draft also proposes the radial scale.

1. **The 96.54 GeV mode.** The positive root at $j=3/2$ was compared with the diphoton feature near 95.4 GeV. The draft quoted local significances of 1.7 and 2.9 standard deviations and a combined local estimate of 3.1. The archived CMS comparison in [N37](../IDEAS.md#3-closed-routes) distinguishes local and global significance. The mass difference is 1.14 GeV. If $j$ denotes an internal representation, it specifies no four-dimensional spin. Literal half-integer angular momentum cannot decay to a two-photon state of integral angular momentum. A physical comparison requires a neutral component, spin assignment, production rate, photon branching fraction and a treatment of charged partners. The earlier charged-input estimate spanned 96.53–96.61 GeV. Using this interpretation also requires relaxing a finite $j\le1$ selector while retaining the same kernel and scale, and a visible diphoton rate compatible with the experimental bound. The five conditions are preserved in [issue 23](https://github.com/arivero/physres5/issues/23).
2. **The 227.85 GeV companion.** This is $B_-(3/2)$, an absolute value obtained from a negative squared root. A scalar potential or another physical response must produce a positive pole and its residue before a resonance search is defined. The proposed search interval was 200–250 GeV. The $WW$ channel is kinematically possible for a particle with this mass. The on-shell $t\bar t$ threshold lies above the entire interval.
3. **Higher states at 99–107 GeV.** The proposal assumed decreasing overlap with ordinary matter as a power of $(2j+1)^{-1}$. The wavefunctions and currents needed for this estimate have not been derived. The deficit from the accumulation point and the adjacent mass spacing scale differently as shown in §2. An inclusive test must sum the spectral weights with the experimental resolution. For instance, a finite total residue in an unresolved tail requires a summable sequence of weights after including degeneracy.
4. **Gauge couplings.** The values $g^2\simeq0.4265$, $g_Z^2\simeq0.5490$ and $1-g^2/g_Z^2\simeq0.2231$ follow from the assumed $\mu/v$ and the single-doublet tree equations. The last number survives a common rescaling. Testing the first two requires specifying the scheme, charge normalization and weak threshold. Fixing the mass scale with $W$ would consume one of those tests.
5. **Higgs and quartic.** The proposed geometric mean $m_H^2=M_+(1) B_-(1)=\sqrt2\,\mu^2$ follows from Vieta once the scalar assignment is made. It gives about 126.74 GeV at the historic Z anchor. At the radial scale the draft quotes 126.79 GeV, with the exact forms

$$
 m_H=\frac{v\sqrt{3\sqrt2}}4,\qquad
 \lambda_H=\frac{m_H^2}{2v^2}=\frac{3\sqrt2}{32}.
$$

   The value 0.1309 in *golden2* §14.8 uses an inconsistent replacement of the negative magnitude by $v/\sqrt2$. The identification of the geometric mean with the curvature requires a potential and the curvature-to-pole conversion. The [signed-current calculation](../../manuscript/sections/E_signed_currents.tex) tests a different hypothesis using the measured Fermi scale.

**The 107–122 GeV window.** None of the proposed positive roots reaches 107 GeV for the quoted scales. The smallest nonzero negative magnitude lies above 122 GeV. This gap is a prediction about the selected roots. Applying it to every elementary tree-level particle additionally assumes that the list is exhaustive, that the negative magnitudes correspond to masses, and that no other sector contributes a state. Discovery of another particle there would test that enlarged hypothesis. Its absence cannot establish any particular higher mode.

## 4. Physical readings of the label and larger groups

### Internal spin, charges and dimensional reduction

In the first reading of *golden* §§19 and 29, $J$ is the Casimir of a harmonic, a current algebra or a finite internal operator. In the second, a rotating wrapped or polarized brane has a conserved charge. One must take the Legendre transform at fixed charge and calculate its energy. In the third, spin or R-charge labels an operator in a dual theory, and an expanded brane carries that charge in the bulk. The fuzzy-sphere picture in *golden2* adds a matrix representation of dimension $2j+1$. The Myers radius test appears in [N22](../IDEAS.md#3-closed-routes).

A proposed flux extension keeps the spin and integer $N$ independent,

$$
 z^4+(J+a_N N^2)z^2-(J+b_N N^2)=0 .
$$

Measuring two levels at a common flux would test the relative shifts only if the action fixes $a_N,b_N$ and the labels first. The same issue arises for a string oscillator extension. $J$ increases quadratically with $j$, the upper mass saturates and $B_-$ grows linearly with $j$. Neither squared mass defines a linear Regge trajectory in $j$. A separate oscillator number and string tension would add independent information.

The geometric proposal compares a five-dimensional internal carrier of $SU(3)\times U(1)$ with a seven-dimensional carrier of $SU(3)\times SU(2)\times U(1)$. It associates two angular coordinates with $SU(2)/U(1)$. The scalar Laplacian on a round sphere gives $\ell(\ell+1)/R^2$ for integer $\ell$ and needs additional bundle structure for half-integer representations. The dimension bounds alone leave the interpolating vacuum and the effective gauge fields undetermined. The [fibre calculation](../kkFable/notes/2026-06-11-option-b-d5d6d7-ladder.md#fibre-spectrum-and-collapse) shows why the charge label can survive a collapse while the corresponding tower becomes heavy. A candidate electroweak interpolation must send both vector masses to zero on the same ray.

### Counting representations near saturation

Replace $J$ by $C_2(p,q)=(p^2+q^2+pq)/3+p+q$ for nonnegative SU(3) Dynkin labels. The corrected column gives **squared** ratios. Taking their positive square roots gives the mass ratios.

| $(p,q)$ | Dimension | $C_2$ | $(M_+/\mu)^2$ |
|---|---:|---:|---|
| (0,0) | 1 | 0 | 0 |
| (1,0) | 3 | 4/3 | $2/3$ |
| (2,0) | 6 | 10/3 | $(\sqrt{55}-5)/3$ |
| (1,1) | 8 | 3 | $(\sqrt{21}-3)/2$ |
| (3,0) | 10 | 6 | $\sqrt{15}-3$ |
| (2,2) | 27 | 8 | $2\sqrt6-4$ |

Count one copy of each highest weight, retaining conjugate representations separately when distinct. For rank $r$ the positive quadratic leading part of $C_2$ cuts a region of linear scale $\sqrt\Lambda$ in an $r$-dimensional dominant chamber. Thus the number of labels below $\Lambda$ grows as $K\Lambda^{r/2}$. The inverse rule gives $C_2=u^2/(1-u)$. With $\delta=1-M^2/\mu^2$ and $M\uparrow\mu$,

$$
 N(M_+\le M)\sim K\delta^{-r/2},\qquad
 \frac{dN_{\rm smooth}}{dM}\sim\frac{KrM}{\mu^2}\delta^{-1-r/2}.
$$

The second expression differentiates the smooth leading volume. The discrete measure is a sum of delta functions. The absolute exponents for count and density are $(1/2,3/2)$ for SU(2), $(1,2)$ for SU(3), $(2,3)$ for SU(5) and $(4,5)$ for $E_8$. Counting weights with representation dimensions or with current residues changes the question. No exponential string density follows from this finite-rank calculation.

## 5. Open calculations

1. **Derive a stationary point.** Reduce a six-dimensional Einstein–Maxwell system on $M_4\times S^2$ in Einstein frame, or eliminate the angular velocity from a brane action with tension and Wess–Zumino terms. Determine the physical variable represented by $z$, its kinetic coefficient and the zero of the reduced derivative. Apply the polynomial coefficient test only within its basis.
2. **Compute the Higgs correction with the vector ratio fixed.** In *golden* §63 the W input gives 122.371 GeV and the target 125.13 GeV. Direct identification of squared masses requires $+682.9\ \mathrm{GeV}^2$, about 4.56% of the seed. In a common pole prescription the proposed test is

$$
 m_{H,\rm pole}^2=B_-^2(1/2)+\Pi_H(m_H^2)+\Delta_{\rm th}+\Delta_{\rm mix},
 \qquad
 \frac12\left(\frac{\Pi_W}{M_{W,0}^2}-\frac{\Pi_Z}{M_{Z,0}^2}\right)+\Delta_{\rm ct}\simeq0 .
$$

   The second equation constrains the fractional change of $W/Z$ within the experimental tolerance. A projected rank-one shift leaves the positive eigenstate fixed. Higher rank permits rotations at fixed eigenvalue. For a canonical tachyonic coefficient $-B_-^2$, minimization of the quartic potential gives curvature $2B_-^2$. The [weak model](../weak/SUMMARY.md) specifies that distinction.
3. **Account for model choices.** Compare the vector ratio alone with the four-observable proposal. Freeze the function, spin assignments, normalization, branches, scheme and trial window. The [dated comparison](../../manuscript/sections/E_signed_currents.tex) separates the observable sum and split.
4. **Derive the trace weights.** The schematic finite-algebra saddle in *golden2* §15.3 counts four quaternionic components and assigns a quarter of a total trace normalized to $v^2$. This gives

$$
 4u_+(3/4)\mu^2=\frac{v^2}{4},\qquad
 \frac{\mu}{v}=\sqrt{\frac{\sqrt{57}+3}{96}}\simeq0.3315 .
$$

   The Z-based empirical ratio is about 0.4329 and the proposed $\sqrt3/4$ is about 0.4330. Going from the trace estimate to the empirical ratio requires an increase of about 30.6%. The trace normalization is an assumption. Compute the multiplicities and the operator before considering the proposed scalar flow ([1409.2471](https://arxiv.org/abs/1409.2471)) or extended-symmetry coefficient ([1304.0415](https://arxiv.org/abs/1304.0415)).
5. **Determine the higher modes.** Calculate the projection and couplings for $j\ge3/2$ before applying the 96.5–106.6 GeV or 227.8 GeV tests.
6. **Reproduce the two data sets.** The original work describes multiprecision evaluations but supplied no common executable record. Preserve the different input choices, errors and dates in any later reproduction.


## 6. Two authors, one assignment

Both sessions began on 26 May 2026. They were given the classical quartic at unit angular momentum, then asked to replace the squared angular momentum by $j(j+1)$ and compare the levels through $3/2$. The numerical hints 0.7541414352817 and 0.855599677167 led both to the same quotient. The subsequent work addressed the negative branch, the KK interpretation, string and finite-geometry proposals, and the Higgs correction. The common prompts preclude counting the agreement as two independent discoveries.

| | golden (Codex, GPT-5.5) | golden2 (Claude Opus 4.7) |
|---|---|---|
| Input record | 13 logged prompts | 32 logged messages, same sequence |
| Common result | W/Z = 0.8814186, saturation at about 106.58 GeV, $j=3/2$ near 96.5 GeV and non-Regge growth | Same |
| Scale | Fixed by W | Proposed $\mu=v\sqrt3/4$ |
| Negative branch at $j=1/2$ | Bare Higgs seed | $v/2$ |
| Higgs calculation | Loop program preserving the vector ratio | Geometric mean, about 126.8 GeV |
| Proposed test | $2B=3A,\ C=3A$ within the polynomial basis | Five proposals and an empty interval from 107 to 122 GeV |
| Errors counted in the triage | Four | More than twenty, mostly unpatched |

The Codex history contains 19 commits. Its last content change, `5c5a009`, is dated 27 May at 00:02. It has 71 numbered sections and seven TikZ figures, with a final 50-page layout. The Claude history contains 15 commits. Its last content change, `abc1930`, is dated 27 May at 00:29. Its 40-page PDF contains 18 sections, six appendices and five figures. The later September commits `4ae034f` and `187ed32` concern archival material. The [import revision](https://github.com/arivero/physres5/tree/743c8caa9434f3014fc7f58d06d09e92a652eaa9/family/golden) is the common public source for both versions.

## 7. Corrections to the original drafts

The following locations use the original numbering. All masses quoted above are in GeV. In the formulas below $J$ denotes the squared angular momentum after quantization. Where the old text uses $J$ for angular momentum itself, write $L$ so that $J=L^2$.

### Spectrum and comparisons

| Location | Correction |
|---|---|
| golden §§6, 34, 55, 69 | $z_+(3/2)\simeq0.9058$. The printed 0.9062 differs from the value used for the 96.524 GeV entry. The 2026 running-width ratio differs by about $1.5\times10^{-4}$ in relative terms. The earlier $6.5\times10^{-5}$ estimate used different inputs. |
| golden §§48, 68 | The coefficient test is restricted to the three monomials in §1. The logarithmic potential has the same positive minimum. |
| golden references | The [marathon bibliography](../marathon/refs.bib) identifies de Vries's November 2004 post as number 44. |
| golden2 (14.7)–(14.10) | The boxed product was repaired in `faf9e0c`. Two surrounding statements still lose one mass power. At $j=1$ the product is $\mu^2\sqrt2=3\sqrt2\,v^2/16$ under radial normalization. |
| golden2 (14.13), (14.14) | The quoted running ratio becomes 1.0054 using the stated inputs. The scale $\mu$ is below $m_H$. The displayed top estimate with $y_t=0.992$, $m_t=172.7$ and $\mu=106.58$ gives $+38.6$ GeV² or about +0.25%, with a different sign from the printed estimate. |
| golden2 §14.7 and App. D | The printed 99.587, 101.439, 102.669, 103.512 and 104.108 should read 99.579, 101.454, 102.680, 103.522 and 104.122 on the archived Z anchor. Only the first error raises the prediction. |
| golden2 §§14.8–14.9 | Section 3 gives the corrected quartic and the status of the proposed searches. The spacing scales as $j^{-3}$. The 107–122 interval concerns the specified levels. |
| golden2 §14.9 | The length $4/(v\sqrt3)$ is approximately $(106.6\ \mathrm{GeV})^{-1}$ or $1.85\times10^{-3}$ fm. |
| golden2 §13.8 | Bounds evaluated at a scale of at least 1 TeV require recalculation at 106.6 GeV. The cited expression there gives $\Delta T\simeq0.034g_*^2$. |
| golden2 (10.2) | The corrected sum from $s=2$ through integer $j$ is $j^2-1$. Its lower cutoff and physical interpretation still require justification. |

### Algebra and reductions

| Location | Correction |
|---|---|
| golden2 §§2.7–2.8 | The map $u\mapsto u^2/(1-u)$ has fixed points 0 and 1/2. For $z=t/\sqrt{1+t^2}$ one needs $L=t^2/\sqrt{1+t^2}$ on the positive sheet. The substitution (2.9) sends every regular positive point to $L=1$. |
| golden2 (2.10) | The discriminant in $u$ $J(J+4)$ vanishes at 0 and −4. For $J=-4\sin^2\theta$, $u_\pm=2\sin^2\theta\pm i\sin2\theta$ up to branch order. For $J=4\sinh^2\eta$, $u_\pm=1-e^{\mp2\eta}$. |
| golden2 (2.12) and App. A | The resolvent in the convention of (2.12) is $(y-J)(y^2+4J)$. The separate cubic in App. A disagrees. The quartic discriminant is $-16J^3(J+4)^2$. At $J=4$ the two values of $u$ are $-2\pm2\sqrt2$. Their product −4 excludes a square in $\mathbb Q(\sqrt2)$. The positive square root generates a real quartic field, and adjoining $i$ gives the other roots and degree eight, hence $D_4$. At zero the polynomial has a repeated root. |
| golden2 §§5.1–5.3 and App. C | The one-field relation gives $u=J/(1+J)$ as corrected in `faf9e0c`. The round two-sphere Dirac squared eigenvalue is $(j+1/2)^2/R^2$. The internal half-integer label leaves the Lorentz representation undetermined. |
| golden2 §§5.7, 8.8, 11.2, 12, 15.5 and 16.6 | The static radion steps leave the quartic as an assumption. Later appeals to (5.1) must use the corrected one-field equation. In (12.1) integration by parts gives a rank-one kinetic matrix with eigenvalues 2 and 0, and a mass matrix $L^2 I$. Only the symmetric combination propagates, with $M^2=L^2/2=J/2$ in these units. |
| golden2 §7.6 | $M^2(1+M^2)=\ell(\ell+1)$ has the exact positive solution $M^2=\ell$. The pair $(1/2,1)$ would give $1-W^2/Z^2=1/2$. |
| golden2 §8.8 | The stated product condition $M\tilde M=j(j+1)/\alpha'$ cancels the radius for every $R$. Selecting $f=1-x$ needs another condition. |
| golden2 §§16.1–16.2 and App. D | Use §4 for the corrected ratios and exponents. The triage counts 166 highest weights with $C_2\le100$ for SU(3), with each conjugate counted separately. |
| golden2 App. B | Omitting the scalar zero mode gives $\zeta_{S^2}(0)=1/3-1=-2/3$ from the constant heat coefficient. By §2, $(2\ell+1)(\sqrt{u_+}-1)\sim-1/\ell$. Removing the leading constant from the summand leaves a logarithmic contribution $-\tfrac12\ln\ell_{\max}$ with the energy prefactor. A subtraction proportional to $\sqrt J$ does not cancel that term. |
