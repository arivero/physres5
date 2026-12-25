# A diagonal electromagnetic current on the finite chain

## Gauge links and two current measurements

Work at tree level with sites $0,1,\ldots,N+1$, $N\geq1$. Each site carries an electroweak gauge algebra with the same charge convention $Q=T^3+Y$. On the electromagnetic direction let $A_i$ be the field in chain coordinates, $h_i A_i$ its connection on a probe of unit charge, and $K_i>0$ its kinetic coefficient. Take diagonal site kinetics. A link field with opposite equal charges on its ends has a covariant derivative whose value on its constant vacuum gives $v_i^2|h_{i+1}A_{i+1}-h_i A_i|^2$, in the convention that the potential is half the displayed mass form. For a replicated weak group the same difference comes from a bifundamental link with vacuum proportional to the identity. Fix a positive constant $c$, set $h_0=h_1$ and $h_{i+1}=h_i/c$ for $1\leq i\leq N$. The choice $v_i h_{i+1}=\mu$ realizes the unit boundary link and all $N$ twisted links of §9 of the [positive chain](positive_finite_chain.md), with $c=\sqrt\gamma$. Conversely comparison of the two coefficients of each link in this family forces these coupling ratios. An overall scale for $h_i$ remains available.

The unique finite-chain photon has profile $p_0=p_1=1, p_{i+1}=c^i$ for $1\le i\le N$, before canonical normalization. Set $D=\sum_i K_ip_i^2$. The coupling to any localized unit charge is $e_N=h_i p_i/\sqrt D=h_0/\sqrt D$. This is the diagonal Ward identity. It realizes universality at every positive $c$. In the connection basis the kinetic coefficient is $K_i/h_i^2$. The distinction matters because a field rescaling can move a hierarchy between the profile, the current and the kinetic term. The underlying site-independent diagonal charge and inverse-coupling sum rule for unit links occur in Craig, Garcia Garcia and Sutherland, [Sec. 2.3](https://arxiv.org/abs/1704.07831).

For a localized external unit current consider its tree transverse exchange through this electromagnetic block in Euclidean momentum $P$, after stripping the tensor projector. At finite $N$, define $S_i=\lim_{P^2\to\infty}P^2G_{ii}(P^2)$, the sum of all vector pole residues, and $R_i=\lim_{P^2\to0}P^2G_{ii}(P^2)$, its photon residue. Diagonalizing the positive mass pencil gives

$$
 S_i=h_i^2/K_i,\qquad R_i=e_N^2,\qquad
 w_i:=R_i/S_i=K_ip_i^2/D,\qquad
 e_N^{-2}=\sum_{i=0}^{N+1} S_i^{-1}.
$$

In the full neutral theory the external source here is the projection onto the photon *direction* at each site. A vectorlike charged singlet may also source a massive neutral direction. Recovering $S_i$ then requires a known neutral-current projection or independent $T^3,Y$ sources. A physical measurement must resolve the tower or supply the local kinetic and current coefficients. Taking the heavy-mode limit before the high-momentum sum removes the required information.

At the two ends of the twisted portion the exact identity is

$$
  \frac{K_1}{K_{N+1}}\frac{w_{N+1}}{w_1}
  =\frac{K_1 S_1}{K_{N+1} S_{N+1}}=\gamma^N .
$$

The left boundary $0$ may replace $1$ upon using $p_0=p_1$ and its own metric. The two current strengths give a second observable at $J=0$ independent of any W/Z pole fit. In the chain metric $K_0=1, K_{i\ge1}=\varepsilon_N$, assume $e_N\ge e_\ast>0$ and that the two endpoint strengths $S_1,S_{N+1}$ grow subexponentially, i.e. their positive logarithms are $o(N)$ in fixed dimensionless units. The sum rule supplies $S_i\ge e_N^2$, so the logarithm of their ratio is $o(N)$. Every **fixed homogeneous twist** compatible with these source bounds has $\gamma=1$. If the homogeneous twist varies with chain length the bound gives $\gamma_N\to1$, and allows $\gamma_N=\exp(a/N)$ with finite nonunit net transfer. If link twists vary spatially, the observable fixes only their product. Alternating reciprocal twists meet the same endpoint test.

For $\gamma=1$, fixing $e_N=e_\ast$ requires $h_0=e_\ast\sqrt{1+(N+1)\varepsilon_N}$. Taking $\varepsilon_N=(N+1)^{-3}$ permits polynomially growing interior $S_i$, and fulfills the free-chain decoupling hierarchy. Any fixed twist can likewise realize the same photon coupling by setting $h_0=e_\ast\sqrt D$ in the explicit link construction. For unequal hopping at least one of the two interior endpoint strengths is exponentially large. A uniform perturbative ceiling $S_i\le S_{\max}$ on *all* sites would imply $N+2\le S_{\max}/e_N^2$, even at equal hopping. The construction provides a classical gauge action and its linear response. A quantum weakly coupled infinite tower requires additional input.

## Continuum check with known kinetic data

Use an interval of proper length $L$ with $M$ cells of spacing $a=L/M$. The connection is $\mathcal A$ and the left boundary carries kinetic coefficient $1/h_0^2$. The bulk has a positive kinetic density $k(y)$ in connection units. Assigning each cell's kinetic term to its right site gives the localized strength $S_i=1/\int_{\mathrm{cell}\ i}k(y)\thinspace dy$. If $k$ has positive finite upper and lower bounds, then $S_i$ is of order $M$ at fixed $L$. The massless diagonal coupling is $e^{-2}=h_0^{-2}+\int_0^L k(y)\thinspace dy$. A bounded density and the brane coefficient thus supply the endpoint hypothesis independently of the hopping spectrum. A spatially varying action generally has nonuniform links.

For a flat bulk take $k=1/g_5^2$ constant and write $\mathcal A_i=h_0 A_i$. A gauge-covariant difference across each link in the transverse mass form has coefficient $k h_0^2/a$, while a bulk mass $m_B$ gives site coefficient $a k h_0^2m_B^2$. The kinetic site coefficient is $a k h_0^2$. Comparison with the chain gives $\gamma=1$, $\mu^2=k h_0^2/a$, $\varepsilon=a k h_0^2$ and $J=a^2m_B^2$. The flat action enforces untwisted transport before the Casimir samples or pole data enter. At fixed smooth parameters the exact free-end transfer formula in §2 of the original chain note gives

$$
 r=\exp[-2\thinspace \mathrm{arsinh}(a m_B/2)],\qquad
 \mu^2 F_M(a^2m_B^2)=\frac{k h_0^2}{a}
 (1-r)\frac{1-r^{2M}}{1+r^{2M+1}}
 \longrightarrow k h_0^2 m_B\tanh(m_B L).
$$

It is the static stiffness of the continuum interval with a free far end. In the dynamical kernel $J-\varepsilon z=a^2(m_B^2-s)$ with $s=\mu^2z$; in particular the Lorentzian response retains dependence on momentum. Fixed $J>0$ needs $m_B=\sqrt J/a$. The exact identity $M^2\varepsilon=\mu^2L^2$ shows that at fixed $\mu>0$ the interval must shrink to decouple all added poles. One classical realization takes $a=\mu^{-1}M^{-3/2}$ and $k=\mu^2a/h_0^2$. It has $\varepsilon=M^{-3}$, $L=\mu^{-1}M^{-1/2}$ and divergent $g_5^2=1/k$, while each bulk mass $\sqrt J/a$ is of order the inverse spacing. This computation separates the equal-hopping source from the high-scale input required to sample its fixed dimensionless $J$ values.

## Charged and neutral source coefficients

Use $SU(2)\times U(1)$ copies with $g_i/g_i'=g/g'$ independent of the site. Both couplings have the common site multiplier $t_i=h_i/h_0$, $t_0=t_1=1$. Independent invariant link scales for the two factors can set $v_{i,L}g_{i+1}=v_{i,Y}g_{i+1}'=\mu$, with representation normalizations absorbed into $v_{i,L},v_{i,Y}$. The site kinetic metric $K_i$ is the same along all four generators. The link block is consequently the same in each gauge direction. Define $c_\theta=g/\sqrt{g^2+g'^2}$, $s_\theta=g'/\sqrt{g^2+g'^2}$. The photon connection coefficient above is $h_i=t_i g s_\theta$. Give interior scalars aligned electrically neutral VEVs. For representation $(T_a,Y_a)$ use VEV magnitude $v_a/(\sqrt2\thinspace t_i)$ on each interior site, none on site zero. Here $v_a$ is a site-independent amplitude. The ladder operators and $T^3=-Y_a$ give the constant diagonal interior shifts

$$
 J_W=\frac{g^2}{2\mu^2}\sum_a v_a^2[T_a(T_a+1)-Y_a^2],
 \qquad J_Z=\frac{g^2+g'^2}{\mu^2}\sum_a v_a^2Y_a^2,\qquad J_A=0.
$$

The neutral current of a site-zero probe couples to the massive neutral direction through $\sqrt{g^2+g'^2}(T^3-s_\theta^2Q)$. Its light-pole overlap multiplies both charges by the same factor. Thus relative neutral-current couplings determine $s_\theta^2$ independently of the shape of the pole function. There are also heavy vector poles at finite $N$. The scalar VEVs and all link scales can share one overall radial parameter at fixed dimensionless ratios, preserving the common vacuum ray at the quadratic level.

In the equal-hopping decoupling limit, impose the additional tree matching of the **current** angle to the pole projective direction, $c_\theta^2=C_\ast:=f(3/4)/f(2)$, as well as $J_W=3/4, J_Z=2$. These are tests of the source. They are stronger than the pole ratio alone and do not equate experimentally defined running and complex-pole angles. The section on the leptonic angle below replaces the angle match by the measured fine-structure constant; the two values of $s_\theta^2$ differ by $2.3\times10^{-4}$. The required scalar contribution is

$$
 \rho_H:=\frac{J_W}{c_\theta^2 J_Z}=
 \frac{\sum_a v_a^2[T_a(T_a+1)-Y_a^2]}{2\sum_a v_a^2Y_a^2}
 = r_\ast:=\frac{3}{8 C_\ast}.
$$

For a single neutral irrep with $Y\ne0$, $2T,2Y\in\mathbb Z$, so $\rho_H$ is rational. Here $8C_\ast=(\sqrt{57}-3)/(\sqrt3-1)$ is irrational. If this ratio were rational $a$, squaring $\sqrt{57}=3-a+a\sqrt3$ forces $a(3-a)=0$, and neither value gives 57. Thus no single scalar irrep, in this source with equal link and kinetic operators for all weak directions, supplies both samples and this current angle. A single neutral doublet illustrates the obstruction directly. It yields $c_\theta^2=J_W/J_Z=3/8$ and the weak-current angle $s_\theta^2=5/8$.

An explicit two-representation solution uses a doublet $(1/2,1/2)$ and a complex quartet $(3/2,3/2)$, choosing their lowest-weight VEVs. Their individual ratios are $1$ and $1/3$. For $w=v_4^2Y_4^2/\sum_a v_a^2Y_a^2$, the neutral mass fraction of the quartet, solve

$$
  \rho_H=1-\frac{2w}{3},\qquad
  w=\frac32(1-r_\ast),\qquad
  \frac{v_4^2}{v_2^2}=\frac{w}{9(1-w)} .
$$

Strict increase and strict concavity of $f$, with $f(0)=0$, give $3/8<C_\ast<1$. Consequently $1/3<3/8<r_\ast<1$ and both VEVs are positive. Choose the overall interior scalar mass scale to set $J_Z=2$, and the charged shift is then $3/4$. These shift values come from Higgs matrix elements. Their coincidence with the Casimirs of the doublet and the adjoint is imposed. The weak angle, VEV share, absolute shift and link normalization are matching inputs. The result gives a gauge-invariant tree-level vector realization and a constraint on its scalar sector. A vacuum-selection principle fixing those parameters, a controlled scalar spectrum, quantum thresholds, and a relation to pole widths remain open.

## Charged-scalar consequence

The stronger inequality $C_\ast>3/4$ is equivalent to $\sqrt{57}>6\sqrt3-3$, and after squaring to $\sqrt3>5/3$. Hence $3/8<r_\ast<1/2$. Every neutral irrep with $0<|Y|\le1$ has

$$
 \frac{T(T+1)-Y^2}{2Y^2}\ge\frac{1}{2|Y|}\ge\frac12
$$

because $T\ge |Y|$. A $Y=0$ VEV contributes a nonnegative amount to $J_W$ and zero to $J_Z$. The required $\rho_H$ therefore needs at least one VEV with $|Y|\ge3/2$. Its irrep contains a component with $|Q|=T+|Y|\ge3$. The replicated weak gauge bosons have electric charges $0,\pm1$, so an elementary scalar component of this charge survives the Higgs mechanism. If $b$ denotes the total share of $J_Z$ from irreps with $|Y|\ge3/2$, positivity gives $r_\ast\ge(1-b)/2$ and $b\ge1-2r_\ast>0$. The exhibited quartet attains the smallest allowed isospin and maximal charge magnitude of three. Its physical mass depends on the scalar potential and is bounded in the section on the charge-three scalar below. Noncanonical scalar metrics, extra neutral gauge mixing, a sector-dependent chain kernel or thresholds that change the imposed tree current matching can alter the conclusion.

## Leptonic angle at site zero

Put the leptons at site zero, with the boundary couplings $g,g'$. In the massive neutral direction every mode couples to a lepton through its value at site zero times $\sqrt{g^2+g'^2}\thinspace(T^3-s_\theta^2Q)$. The ratio of vector to axial couplings therefore gives the same $s_\theta^2$ at every pole of this direction. The massive modes of the photon direction couple to $Q$. Take any chain with link energy $\sum_ip_i(a_i-a_{i-1})^2$, $p_i>0$, $K_0=1$, interior weights $K_i>0$ and shifts $J_{W,i}\ge0$, and set $\delta:=\sum_{i\ge1}K_i$. The twisted links of the first section take this form after $K_i$ and $J_{W,i}$ are multiplied by the squared photon profile. Let $F_W(z)$ be the stiffness seen from site zero with interior shifts $J_{W,i}-K_iz$. Three tree-level inputs fix the angle:

- the photon mode is constant along the chain, so $e^2=g^2s_\theta^2/(1+\delta)$;
- W exchange at zero momentum gives $G_F/\sqrt2=g^2/(8\mu^2F_W(0))$;
- the light pole gives $M_W^2=\mu^2z_W$ with $z_W=F_W(z_W)$.

Together

$$
 s_\theta^2M_W^2=\frac{\pi\alpha}{\sqrt2\thinspace G_F}\thinspace(1+d),\qquad 1+d=(1+\delta)\frac{z_W}{F_W(0)}.
$$

**Proposition.** If $J_{W,i}\ge K_iz_W$ at every interior site, then $0\le d\le\delta$.

*Proof.* With $a_0=1$, $F_W(z)$ is the minimum over $a$ of the link energy plus $\sum_i(J_{W,i}-K_iz)a_i^2$. It is a minimum of affine functions of $z$ that do not increase, hence concave and nonincreasing. Then $F_W(0)\ge F_W(z_W)=z_W$ gives $d\le\delta$. The minimizer at $z_W$ satisfies $0\le a_i\le1$, since the coefficients are nonnegative. Used as a trial vector at $z=0$ it gives $F_W(0)\le z_W+z_W\sum_iK_ia_i^2\le(1+\delta)z_W$, which is $d\ge0$. A doublet at site zero adds the same constant to $F_W(0)$ and $F_W(z_W)$, and the proof is unchanged.

The uniform shifts of this construction satisfy the hypothesis, since $J_W=3/4$ exceeds $\varepsilon z_W$. Without the hypothesis the lower bound can fail. Twelve interior sites with $K_i=0.3$ and a single shift $0.01$ on the first of them give $d=-0.012$: the mode then grows beyond that site. The upper bound holds without it.

*Earlier work.* Georgi derived the relation and its positive sign for general electroweak chains to first order in the inverse interior couplings ([hep-ph/0408067](https://arxiv.org/abs/hep-ph/0408067), Sec. 6). For Higgsless chains with fermions on one site the positive sign is due to Chivukula et al. ([hep-ph/0408262](https://arxiv.org/abs/hep-ph/0408262), Eq. 3.15). The two-sided bound for arbitrary interior weights and shifts is derived here. Further results on the sign of $S$, among them a bulk Higgs field with any profile, are listed in the [literature](electroweak_chain_literature.md), section 1.

In the equal-hopping limit $\delta=N\varepsilon\to0$ and $d\to0$. The product $s_\theta^2M_W^2$ keeps its Standard Model value. At tree level the vector sector departs from the Standard Model in the ratio of the two masses, a shift of the oblique parameter $T$ at $S=U=0$. The scalar sector departs separately, as the last section shows. With $\kappa_W^2\le0.288$ the logarithms of the Higgs boson up to $1$ TeV would add $S\simeq0.08$ and $T\simeq-0.23$. This is about $-125$ MeV in the W mass and $+0.0009$ in the angle, far more than the effects of $16.8$ MeV and $0.0001$ that the prediction is about. Under the hypothesis of the Proposition a finite tower raises the angle.

**Prediction.** With Standard Model loops the same relation holds between the effective leptonic angle and the W mass, relative to their Standard Model values. The W mass of the de Vries ratio then gives

$$
 \sin^2\theta^{\ell}_{\rm eff}=0.23143\pm0.00006,
$$

where the Standard Model gives $0.23153\pm0.00006$ from the same inputs. The PDG 2026 listing is $0.23148(12)$ and the LEP and SLD combination $0.23153(16)$; the prediction lies within $0.6$ standard deviations of both, and the Standard Model value within $0.4$. The present data do not separate the two.

*Update of the reference value.* The fit formula for the W mass omits the mixed term of order $\alpha^2\alpha_s$, computed in 2026 as $+3.14$ MeV ([Dubovyk et al.](https://arxiv.org/abs/2603.06571), Eq. 20). It raises the Standard Model value to $80.3582$ GeV and lowers the separation from the de Vries value from $16.8$ to $13.7$ MeV. The equivalent $T$ becomes $0.031$. The registered numbers keep the earlier reference.

**Tower term.** The listing gives $d\lt1.3\times10^{-3}$ at 95% confidence. At this limit the first heavy photon lies at $1.7$ TeV for $N=6$ and at $0.6$ TeV for $N=60$. The squared interior gauge coupling is then $g^2/\varepsilon\simeq2\times10^3$ at $N=6$ and grows with $N$. Requiring $g^2/\varepsilon\le16\pi^2$ for $N\ge6$ forces $\delta\ge0.016$ and raises the angle by at least $0.0036$, thirty times the experimental error. The quartet asks for more. Tree unitarity of its scattering into the gauge bosons of one site bounds the squared coupling of that site by $2.9$ ([Hally, Logan and Pilkington](https://arxiv.org/abs/1202.5073), Eq. 18), hence $\varepsilon\ge0.15$. For $N=1$ this gives $d\ge0.09$ and an angle of at least $0.253$, and longer chains give more. **With leptons at site zero, the doublet and quartet chain is either strongly coupled at its interior sites or excluded by the Z-pole angle.** Weakly coupled interior sites need leptons spread over several sites, as in the ideal delocalization of Chivukula et al. ([hep-ph/0504114](https://arxiv.org/abs/hep-ph/0504114)). Chains with $N\ge6$ keep the W mass within $2.4$ MeV of the infinite-chain value; $N=5$ lowers it by $12.7$ MeV.

**The angle match.** Setting $c_\theta^2=C_\ast$ exactly requires $d=(-1.04\pm0.30)\times10^{-3}$ with Standard Model loops, $3.5$ standard deviations outside the range of the Proposition. At $d=0$ and the de Vries W mass, the measured $\alpha$ and Standard Model loops give $s_\theta^2=0.22333$, against $1-C_\ast=0.22310$. The scalar contribution moves from $\rho_H=0.48269$ to $0.48283$ and the VEV ratio $v_4^2/v_2^2$ from $0.38485$ to $0.38437$. Both values of $\rho_H$ lie between $3/8$ and $1/2$, and both require a VEV with $\vert Y\vert\ge3/2$, for which the quartet is the smallest choice.

## What the relation saves

Count the free inputs of the vector sector at tree level, with leptons at site zero and the tower decoupled. The observables are $\alpha$, $G_F$, $M_Z$, $M_W$ and the lepton angle $s_\theta^2$. Three relations matter:

- (A) $s_\theta^2M_W^2=\pi\alpha/(\sqrt2\thinspace G_F)$, from W exchange;
- (B) $M_W^2=c_\theta^2M_Z^2$, the custodial relation;
- (C) $M_W^2=C_\ast M_Z^2$, the de Vries relation.

| source | relations | free inputs |
|:--|:--|:--|
| Standard Model | A, B | three |
| chain, shifts free | A | four |
| chain, $J_W=3/4$ and $J_Z=2$ | A, C | three |
| A, B and C together | A, B, C | two |

The third row also uses the link condition $v_Lg=v_Yg'$ of the source model. The two Casimir values exchange B for C. The doublet and quartet chain has as many free inputs as the Standard Model, and saves no parameter even if a vacuum principle fixes its shifts and its link condition. The count is made at tree level. Without B no symmetry protects the mass ratio, and its loop corrections need a further renormalized input. One parameter is saved when A, B and C hold together. Then

$$
 \frac{g'^2}{g^2}=\frac1{C_\ast}-1=0.28717,\qquad G_FM_Z^2=\frac{\pi\alpha}{\sqrt2\thinspace C_\ast(1-C_\ast)}
$$

at tree level.

**Proposition (doublets break B).** Take any positive chain of this type whose VEVs all belong to weak doublets, or to other multiplets with $T(T+1)=3Y^2$. Then $M_W^2\ge c_\theta^2M_Z^2$, with equality if and only if $J_{Z,i}=\lambda K_i$ at every site, site zero included.

*Proof.* These multiplets give $J_{W,i}=c_\theta^2J_{Z,i}$. Let $z(t)$ be the light eigenvalue with shifts $tJ_{Z,i}$. It is the minimum over $a$, normalized by $\sum_iK_ia_i^2=1$, of the link energy plus $t\sum_iJ_{Z,i}a_i^2$. A minimum of functions affine in $t$ is concave, and $z(0)=0$, so $z(c_\theta^2)\ge c_\theta^2z(1)$. Equality makes $z$ linear on $[0,1]$. The affine function of the minimizer at $t=c_\theta^2$ then coincides with $z$ on this interval and vanishes at $t=0$. Its link energy is zero, the minimizer is constant along the chain, and the eigenvalue equation at $t=1$ reads $J_{Z,i}=z(1)K_i$. Conversely, for such shifts the constant mode is the lightest one for both bosons.

A chain with doublets on interior sites and none on site zero therefore violates B strictly.

**Infinite chain.** From $J=x^2/(1-x)$ with $x=x_+(J)$ follows $d\ln x_+/d\ln J=(1-x)/(2-x)$, which decreases from $1/2$ to $0$. For doublets the ratio $M_W^2/(c_\theta^2M_Z^2)$ then increases from $1/c_\theta$ at small $J_Z$ to $1/c_\theta^2$ at large $J_Z$. In the limit of small $J_Z$, taken after $N\to\infty$, the square-root onset of $x_+$ violates B by the factor $1/c_\theta$. For a general vacuum B holds exactly when

$$
 \rho_H=\frac{c_\theta^2\thinspace(1-x_Z)}{1-c_\theta^2x_Z},\qquad x_Z=x_+(J_Z).
$$

This is smaller than $c_\theta^2$ for every $J_Z\gt0$. At $J_Z=2$ and $c_\theta^2=C_\ast$ it is the value $r_\ast=3/(8C_\ast)$ found above. In this chain B results from a compensation: the concavity of $x_+$ raises $M_W$, and a vacuum that violates custodial symmetry lowers $M_W$. The compensation tunes one VEV ratio, and no symmetry of the chain protects it.

**No-go for a decoupled interior.** Send the interior kinetic weights to zero, with arbitrary positive link scales for the two gauge factors and arbitrary interior VEVs. The interior fields then have no kinetic term. In the variables $gW$ and $g'B$ their energy contains no gauge coupling. A boundary configuration with $gW^3=g'B$ extends to the interior at no cost, which is the photon. Eliminating the interior gives

$$
 M_W^2=g^2\thinspace\Sigma_W,\qquad M_Z^2=(g^2+g'^2)\thinspace\Sigma_Z,\qquad \frac{M_W^2}{M_Z^2}=c_\theta^2\thinspace\frac{\Sigma_W}{\Sigma_Z},
$$

where $\Sigma_W$ and $\Sigma_Z$ depend on the interior VEVs and on neither gauge coupling. For uniform link scales $v_L,v_Y$ and site terms $m_W^2|W|^2$, $m_0^2(W^3-B)^2$ on the infinite chain,

$$
 \frac{\Sigma_W}{\Sigma_Z}=\left(1+\frac{v_L^2}{v_Y^2}\right)\frac{x_+(m_W^2/v_L^2)}{x_+(m_0^2/v_N^2)},\qquad \frac1{v_N^2}=\frac1{v_L^2}+\frac1{v_Y^2}.
$$

Two consequences follow. If B holds, $\Sigma_W=\Sigma_Z$, and the interior with its function $x_+$ and its Casimir values drops out of the tree-level vector sector. The mass ratio of the chain above rests on the condition $v_Lg=v_Yg'$, which ties a ratio of interior link scales to the couplings of site zero.

**Rationality.** With A, B and C together, C states that $\tan^2\theta=1/C_\ast-1$ for the couplings at site zero. This number is irrational, since $8C_\ast$ is. Embedding in a simple group, equal sums over sites, current-algebra levels and induced kinetic terms with a common cutoff all give a rational $\tan^2\theta$ at leading order. None of them is an exact tree-level origin of C.

**Where a saving can come from.** The couplings $g$ and $g'$ belong to site zero. Relations A, B and C together fix $g'/g$, so a decoupled interior cannot supply them. Two sources are left: a structure at site zero that fixes $g'/g$, or gauge kinetic terms generated in the interior, where $1/g^2$ and $1/g'^2$ become sums over sites or integrals over an internal space. In both cases a custodial symmetry of the interior has to protect B. That role of a custodial symmetry is known from interval models ([Csáki, Hubisz and Meade](https://arxiv.org/abs/hep-ph/0510275), Sec. 3.3, after Agashe, Delgado, May and Sundrum); the proposition and the closed forms of this section are derived here for the positive chain.

Relation C holds between pole masses. The $\overline{\rm MS}$ angle of the Standard Model has its minimum, $0.231$, near the W mass; the running couplings therefore reach $1-C_\ast=0.2231$ at no scale. The difference of the two numbers comes from the top-quark loop. A relation that is exact for pole masses has to involve the top Yukawa coupling.

**In the Standard Model with its loops** relation C would fix one more input. Solved for the top mass it gives $m_t=175.4\pm0.8$ GeV, against the direct measurement $172.60\pm0.27$ GeV. This is the comparison of the two W masses in another variable, with the same $3.5$ standard deviations. The direct value is a mass in the sense of the simulation programs. An uncertainty of $0.5$ GeV for its reading as a pole mass lowers the tension to $3.0$ standard deviations. A source that realizes A, B and C at tree level has to add a correction equivalent to $T=0.038\pm0.011$ at $S=U=0$, or in general $T-0.65\thinspace S+0.8\thinspace U=0.038$.

The factorized form of the no-go and the rationality argument were suggested by a model reviewer (Claude Fable 5.2) and checked here.

## Mass of the charge-three scalar

Let one interior site carry the doublet $H$ and the quartet $\Phi$. The general renormalizable potential is

$$
 V=m_H^2|H|^2+m_\Phi^2|\Phi|^2+\lambda_1|H|^4+\lambda_2|\Phi|^4+\lambda_2'(\Phi^\dagger T\Phi)^2+\lambda_3|H|^2|\Phi|^2+\lambda_4(H^\dagger\tau H)\cdot(\Phi^\dagger T\Phi)+\lambda_5\left[(HHH)\Phi^\ast+{\rm h.c.}\right],
$$

with $\tau$ and $T$ the generators in the two representations and $\lambda_5$ real after a phase rotation. The tadpole conditions remove $m_H^2$ and $m_\Phi^2$. The charge-three component is alone in its charge sector and has

$$
 m^2_{+++}=-\frac92\lambda_2'v_4^2-\frac34\lambda_4v_2^2-\frac{\lambda_5v_2^3}{2v_4}.
$$

The values $J_W=3/4$, $J_Z=2$ and the measured $g$ and $\mu$ give $v_2=192.7$ GeV and $v_4=119.5$ GeV at every interior site. The mass is a combination of quartic couplings times these scales, so tree-level unitarity bounds it. Requiring every eigenvalue of the scalar scattering matrix to stay below $8\pi$ gives $m_{+++}\le757$ GeV. Adding local stability of the vacuum lowers the ceiling to $575$ GeV, and a quartic form bounded from below to $574$ GeV. With $\vert\lambda_2'\vert,\vert\lambda_4\vert,\vert\lambda_5\vert\le1$ the mass is at most $349$ GeV.

These bounds use the couplings of one site. A hopping term between neighbouring quartets acts equally on all components in the aligned vacuum. After the tadpole conditions it vanishes on the site-uniform mode, and the lightest charge-three state stays below the ceiling.

The state has no renormalizable coupling to site-zero leptons. It is produced in pairs through its electric charge and decays to $W^+W^+W^+$ through the doubly charged component and the quartet VEV.

*Searches.* A scalar of charge three that is stable on the scale of a detector is excluded below $820$ GeV ([arXiv:2003.11494](https://arxiv.org/abs/2003.11494), a recast of an ATLAS search). This limit lies above the ceiling. In this model the decay is prompt: the published width for three W bosons ([arXiv:2312.13356](https://arxiv.org/abs/2312.13356), Eq. 4.5) grows with the square of the quartet VEV, here $119.5$ GeV. For the doubly charged component of a quartet decaying to two W bosons the same paper finds $260$ GeV (Table 8). A literature search of 22 December 2026 found no published exclusion of the pair-produced charge-three scalar with prompt decay to three W bosons. The range up to $574$ GeV is open to a search in six W bosons.

## Higgs coupling to the W pair

In the decoupling limit the light $M_W^2$ is the static stiffness of a chain of springs, each proportional to the square of one canonical scalar VEV $\varphi_k$. The stiffness is homogeneous of degree one in these squares. Field $k$ thus carries a share $s_k$ of $M_W^2$ with $\sum_ks_k=1$, and its radial mode couples to the W pair with

$$
 \kappa_k=\frac v2\frac{\partial\ln M_W^2}{\partial\varphi_k}=\frac{v}{\varphi_k}\thinspace s_k
$$

in units of the Standard Model Higgs coupling, $v=246.2$ GeV. Write the contribution of field $k$ as $s_kv^2=C_k\varphi_k^2A_k$. The group factor is $C=2[T(T+1)-Y^2]$ for a site field, which is $1$ for the doublet and $3$ for the quartet. It is $C=4T_L(T_L+1)/3$ for a weak link in $(T_L,T_L)$, which is $1$ for a bifundamental link. $A_k$ is the squared W amplitude at the field: $a_i^2$ at site $i$ and $(a_{i-1}-a_i)^2$ at link $i$, with $a_0=1$. By the Cauchy–Schwarz inequality a normalized combination of radial modes satisfies

$$
 \kappa_W^2\le\sum_k\kappa_k^2=\sum_ks_k\thinspace C_kA_k .
$$

The largest squared coupling is the mean of $C_kA_k$ over the shares of $M_W^2$. The static amplitude decreases along the chain, so $A_k$ is one at site zero and smaller elsewhere. **A chain of doublets and bifundamental links with no scalar at site zero has $\kappa_W\lt1$ at any length.**

**The doublet and quartet chain.** The static amplitude falls by the factor $r=1-f(3/4)=0.431$ per site. The sum over the infinite chain is

$$
 \sum_k\kappa_k^2=\frac{(1-r)^3+r^4(v_2^2+9v_4^2)/v^2}{1-r^4}=0.288,\qquad \kappa_W\le0.537 .
$$

The PDG 2026 average of the measured Higgs coupling to vector bosons is $1.023\pm0.026$. **At tree level the Higgs data therefore exclude the doublet and quartet chain with canonical scalars, bifundamental weak links and no scalar at site zero, if the 125 GeV boson is one of its scalars.**

*Other interior multiplets.* Let $\langle C\rangle$ be the mean of $C$ over the interior fields, weighted by their contributions to $J_W$. With bifundamental links on the infinite chain, at fixed $J_W$,

$$
 \sum_k\kappa_k^2=\frac{(1-r)^3+\frac{3r^4}{4(1-r)}\langle C\rangle}{1-r^4}=0.191+0.0473\thinspace\langle C\rangle .
$$

The value of $\rho_H$ limits $\langle C\rangle$ to $12.1$ for isospins up to $5/2$. Any such content has $\kappa_W\le0.873$, which is $5.8$ standard deviations below the average.

**Ways out.** The formula for $\kappa_W^2$ shows three.

1. **A field at site zero,** where $A=1$. A doublet with the share $s_0$ of the squared mass gives $\kappa_W^2\le s_0+(1-s_0)\thinspace0.288$. A coupling above $0.971$, two standard deviations below the average, needs $s_0\ge0.92$. The doublet has the Standard Model mass ratio. With $J_W=3/4$ and $J_Z=2$ kept on the interior sites, the W mass then lies at most $1.8$ MeV above the Standard Model value, against $16.8$ MeV for the de Vries ratio. Restoring the ratio needs other interior shifts, and their identification with the two Casimir values is lost. A septet $(3,2)$ at site zero also has the Standard Model mass ratio, and $C=16$. It needs $s_0\ge0.042$ and leaves the W mass $0.5$ MeV below the de Vries value. A doublet at site zero is the only field here with a renormalizable Yukawa coupling to site-zero fermions.
2. **Fields with a larger group factor.** Weak links in $(3/2,3/2)$ have $C=5$. The doublet and quartet chain then allows $\kappa_W\le1.025$ at the same $J_W$, $J_Z$ and mass ratio. Interior multiplets of isospin three raise the bound to $1.015$. A coupling above $0.971$ then needs, besides the isospin-three field, a multiplet with $\vert Y\vert\ge5/2$ to give the required $\rho_H$, and with it a component of charge five or more.
3. **A noncanonical metric on the space of VEVs.** If all VEVs scale together with one field $h$ as $1+h/F$, the coupling is $v/F$. Canonical fields give $F^2=\sum_k\varphi_k^2$, which grows with the chain length. The data require $F\simeq v$.

In every case a potential that makes the 125 GeV state the required combination is open.

*Earlier work.* For scalars at one site the coupling $(v/\varphi_k)s_k$ with the factor $C=2[T(T+1)-Y^2]$ is standard ([Kanemura, Kikuchi and Yagyu](https://arxiv.org/abs/1301.7303), Eq. 7). A model with two links and the sum over its scalars is in [Abe, Chen and He](https://arxiv.org/abs/1207.4103), Eqs. 2.35–2.36. Reduced couplings on an interval appear in [Csáki et al.](https://arxiv.org/abs/hep-ph/0305237) and in the [gaugephobic Higgs](https://arxiv.org/abs/hep-ph/0611358). Two special cases of the weighted mean and of the bound $\kappa_W\lt1$ are known. For three links the coupling $a=a_h(1-z^2)+c_hz^2$, with the shares of the links as weights, is in [Accomando et al.](https://arxiv.org/abs/1208.0268), Eq. 23. For doublets and bifundamental links with custodial symmetry and one heavy $W'$ the squared couplings add up to less than the Standard Model value ([Abe et al.](https://arxiv.org/abs/1507.01185), Eq. II.18). For $N+1$ equal links the sum is $1/(N+1)^2$, by the growth of W scattering without scalars ([Foadi et al.](https://arxiv.org/abs/hep-ph/0312324), Eq. 3.9). The mean and the bound for chains of any length with scalars of any isospin are derived here. The search found no earlier version for them and may have missed one ([literature](electroweak_chain_literature.md), section 5). The sum rule for W scattering of Gunion, Haber and Wudka confirms the value: the neutral scalars give $0.2885$, the doubly charged ones $0.2026$, and the difference equals the gauge side, $0.0859$.

The numbers registered for the W mass and the angle use Standard Model loops and hence $\kappa_W\simeq1$. They test the de Vries ratio in a completion that supplies this coupling. They are computed in `calculations/site_zero_angle.py`, `calculations/charge_three_scalar.py` and `calculations/chain_higgs_coupling.py`.
