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
The left boundary $0$ may replace $1$ upon using $p_0=p_1$ and its own metric. The two current strengths give a second observable at $J=0$ independent of any W/Z pole fit. In the chain metric $K_0=1, K_{i\ge1}=\varepsilon_N$, assume $e_N\ge e_*>0$ and that the two endpoint strengths $S_1,S_{N+1}$ grow subexponentially, i.e. their positive logarithms are $o(N)$ in fixed dimensionless units. The sum rule supplies $S_i\ge e_N^2$, so the logarithm of their ratio is $o(N)$. Every **fixed homogeneous twist** compatible with these source bounds has $\gamma=1$. If the homogeneous twist varies with chain length the bound gives $\gamma_N\to1$, and allows $\gamma_N=\exp(a/N)$ with finite nonunit net transfer. If link twists vary spatially, the observable fixes only their product. Alternating reciprocal twists meet the same endpoint test.

For $\gamma=1$, fixing $e_N=e_*$ requires $h_0=e_*\sqrt{1+(N+1)\varepsilon_N}$. Taking $\varepsilon_N=(N+1)^{-3}$ permits polynomially growing interior $S_i$, and fulfills the free-chain decoupling hierarchy. Any fixed twist can likewise realize the same photon coupling by setting $h_0=e_*\sqrt D$ in the explicit link construction. For unequal hopping at least one of the two interior endpoint strengths is exponentially large. A uniform perturbative ceiling $S_i\le S_{\max}$ on *all* sites would imply $N+2\le S_{\max}/e_N^2$, even at equal hopping. The construction provides a classical gauge action and its linear response. A quantum weakly coupled infinite tower requires additional input.

## Continuum check with known kinetic data

Use an interval of proper length $L$ with $M$ cells of spacing $a=L/M$. The connection is $\mathcal A$ and the left boundary carries kinetic coefficient $1/h_0^2$. The bulk has a positive kinetic density $k(y)$ in connection units. Assigning each cell's kinetic term to its right site gives the localized strength $S_i=1/\int_{\mathrm{cell}\ i}k(y)\,dy$. If $k$ has positive finite upper and lower bounds, then $S_i$ is of order $M$ at fixed $L$. The massless diagonal coupling is $e^{-2}=h_0^{-2}+\int_0^L k(y)\,dy$. A bounded density and the brane coefficient thus supply the endpoint hypothesis independently of the hopping spectrum. A spatially varying action generally has nonuniform links.

For a flat bulk take $k=1/g_5^2$ constant and write $\mathcal A_i=h_0 A_i$. A gauge-covariant difference across each link in the transverse mass form has coefficient $k h_0^2/a$, while a bulk mass $m_B$ gives site coefficient $a k h_0^2m_B^2$. The kinetic site coefficient is $a k h_0^2$. Comparison with the chain gives $\gamma=1$, $\mu^2=k h_0^2/a$, $\varepsilon=a k h_0^2$ and $J=a^2m_B^2$. The flat action enforces untwisted transport before the Casimir samples or pole data enter. At fixed smooth parameters the exact free-end transfer formula in §2 of the original chain note gives
$$
 r=\exp[-2\,\mathrm{arsinh}(a m_B/2)],\qquad
 \mu^2 F_M(a^2m_B^2)=\frac{k h_0^2}{a}
 (1-r)\frac{1-r^{2M}}{1+r^{2M+1}}
 \longrightarrow k h_0^2 m_B\tanh(m_B L).
$$
It is the static stiffness of the continuum interval with a free far end. In the dynamical kernel $J-\varepsilon z=a^2(m_B^2-s)$ with $s=\mu^2z$; in particular the Lorentzian response retains dependence on momentum. Fixed $J>0$ needs $m_B=\sqrt J/a$. The exact identity $M^2\varepsilon=\mu^2L^2$ shows that at fixed $\mu>0$ the interval must shrink to decouple all added poles. One classical realization takes $a=\mu^{-1}M^{-3/2}$ and $k=\mu^2a/h_0^2$. It has $\varepsilon=M^{-3}$, $L=\mu^{-1}M^{-1/2}$ and divergent $g_5^2=1/k$, while each bulk mass $\sqrt J/a$ is of order the inverse spacing. This computation separates the equal-hopping source from the high-scale input required to sample its fixed dimensionless $J$ values.

## Charged and neutral source coefficients

Use $SU(2)\times U(1)$ copies with $g_i/g'_i=g/g'$ independent of the site. Both couplings have the common site multiplier $t_i=h_i/h_0$, $t_0=t_1=1$. Independent invariant link scales for the two factors can set $v_{i,L}g_{i+1}=v_{i,Y}g'_{i+1}=\mu$, with representation normalizations absorbed into $v_{i,L},v_{i,Y}$. The site kinetic metric $K_i$ is the same along all four generators. The link block is consequently the same in each gauge direction. Define $c_\theta=g/\sqrt{g^2+g'^2}$, $s_\theta=g'/\sqrt{g^2+g'^2}$. The photon connection coefficient above is $h_i=t_i g s_\theta$. Give interior scalars aligned electrically neutral VEVs. For representation $(T_a,Y_a)$ use VEV magnitude $v_a/(\sqrt2\,t_i)$ on each interior site, none on site zero. Here $v_a$ is a site-independent amplitude. The ladder operators and $T^3=-Y_a$ give the constant diagonal interior shifts
$$
 J_W=\frac{g^2}{2\mu^2}\sum_a v_a^2[T_a(T_a+1)-Y_a^2],
 \qquad J_Z=\frac{g^2+g'^2}{\mu^2}\sum_a v_a^2Y_a^2,\qquad J_A=0.
$$
The neutral current of a site-zero probe couples to the massive neutral direction through $\sqrt{g^2+g'^2}(T^3-s_\theta^2Q)$. Its light-pole overlap multiplies both charges by the same factor. Thus relative neutral-current couplings determine $s_\theta^2$ independently of the shape of the pole function. There are also heavy vector poles at finite $N$. The scalar VEVs and all link scales can share one overall radial parameter at fixed dimensionless ratios, preserving the common vacuum ray at the quadratic level.

In the equal-hopping decoupling limit, impose the additional tree matching of the **current** angle to the pole projective direction, $c_\theta^2=C_*:=f(3/4)/f(2)$, as well as $J_W=3/4, J_Z=2$. These are tests of the source. They are stronger than the pole ratio alone and do not equate experimentally defined running and complex-pole angles. The required scalar contribution is
$$
 \rho_H:=\frac{J_W}{c_\theta^2 J_Z}=
 \frac{\sum_a v_a^2[T_a(T_a+1)-Y_a^2]}{2\sum_a v_a^2Y_a^2}
 = r_*:=\frac{3}{8 C_*}.
$$
For a single neutral irrep with $Y\ne0$, $2T,2Y\in\mathbb Z$, so $\rho_H$ is rational. Here $8C_*=(\sqrt{57}-3)/(\sqrt3-1)$ is irrational. If this ratio were rational $a$, squaring $\sqrt{57}=3-a+a\sqrt3$ forces $a(3-a)=0$, and neither value gives 57. Thus no single scalar irrep, in this source with equal link and kinetic operators for all weak directions, supplies both samples and this current angle. A single neutral doublet illustrates the obstruction directly. It yields $c_\theta^2=J_W/J_Z=3/8$ and the weak-current angle $s_\theta^2=5/8$.

An explicit two-representation solution uses a doublet $(1/2,1/2)$ and a complex quartet $(3/2,3/2)$, choosing their lowest-weight VEVs. Their individual ratios are $1$ and $1/3$. For $w=v_4^2Y_4^2/\sum_a v_a^2Y_a^2$, the neutral mass fraction of the quartet, solve
$$
  \rho_H=1-\frac{2w}{3},\qquad
  w=\frac32(1-r_*),\qquad
  \frac{v_4^2}{v_2^2}=\frac{w}{9(1-w)} .
$$
Strict increase and strict concavity of $f$, with $f(0)=0$, give $3/8<C_*<1$. Consequently $1/3<3/8<r_*<1$ and both VEVs are positive. Choose the overall interior scalar mass scale to set $J_Z=2$, and the charged shift is then $3/4$. These shift values come from Higgs matrix elements. Their coincidence with the Casimirs of the doublet and the adjoint is imposed. The weak angle, VEV share, absolute shift and link normalization are matching inputs. The result gives a gauge-invariant tree-level vector realization and a constraint on its scalar sector. A vacuum-selection principle fixing those parameters, a controlled scalar spectrum, quantum thresholds, and a relation to pole widths remain open.

## Charged-scalar consequence

The stronger inequality $C_*>3/4$ is equivalent to $\sqrt{57}>6\sqrt3-3$, and after squaring to $\sqrt3>5/3$. Hence $3/8<r_*<1/2$. Every neutral irrep with $0<|Y|\le1$ has
$$
 \frac{T(T+1)-Y^2}{2Y^2}\ge\frac{1}{2|Y|}\ge\frac12
$$
because $T\ge |Y|$. A $Y=0$ VEV contributes a nonnegative amount to $J_W$ and zero to $J_Z$. The required $\rho_H$ therefore needs at least one VEV with $|Y|\ge3/2$. Its irrep contains a component with $|Q|=T+|Y|\ge3$. The replicated weak gauge bosons have electric charges $0,\pm1$, so an elementary scalar component of this charge survives the Higgs mechanism. If $b$ denotes the total share of $J_Z$ from irreps with $|Y|\ge3/2$, positivity gives $r_*\ge(1-b)/2$ and $b\ge1-2r_*>0$. The exhibited quartet attains the smallest allowed isospin and maximal charge magnitude of three. Its physical mass depends on the scalar potential. Noncanonical scalar metrics, extra neutral gauge mixing, a sector-dependent chain kernel or thresholds that change the imposed tree current matching can alter the conclusion.
