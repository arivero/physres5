# Electroweak currents on a divisor of the $M^{1,1,1}$ cone

Working note, 29 December 2026. The four-dimensional dynamics below is a proposed effective theory. Its charge and pole tests are conditional. The vacuum of the full compactification is open.

## 1. Starting point in electroweak theory

In the Standard Model a left-handed doublet couples to $g W^a T_a+g_Y B_Y Y$, with $T_a=\sigma_a/2$ and $Q=T_3+Y$. A scalar doublet of hypercharge $1/2$ with neutral expectation $v/\sqrt2$ gives the tree relations
$$
 e^{-2}=g^{-2}+g_Y^{-2},\qquad
 M_W^2=\frac{g^2 v^2}{4},\qquad
 M_Z^2=\frac{(g^2+g_Y^2)v^2}{4},\qquad
 \frac{G_F}{\sqrt2}=\frac{g^2}{8M_W^2}.
$$
The gauge couplings and the symmetry-breaking scale are inputs. The unbroken charge determines the null direction of the neutral mass matrix. The kinetic form determines its normalization. In a theory with additional propagating fields, the last equality must include the full charged-current exchange.

Use the [PDG electroweak review, §§10.2–10.4](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-standard-model.pdf) to distinguish three quantities. Write $\mathcal C=M_W^2/M_Z^2$ for the pole ratio, $p_\ell=(1-g_V^\ell/g_A^\ell)/4$ for the tree charged-lepton asymmetry parameter extracted from the pole residues and $s_g^2=g_Y^2/(g^2+g_Y^2)$ for the kinetic angle. In the minimal tree theory $1-\mathcal C=p_\ell=s_g^2$. The three definitions remain distinct outside it. Here a tree pole is a zero of a transverse inverse propagator with positive current residue. A precision comparison would require the complex pole and residues, a matching scheme and the conversion from running-width line shapes.

The [de Vries–Rivero observation](https://arxiv.org/abs/hep-ph/0606171) concerns the target
$$
 f(j)=\frac{\sqrt{j^2+4j}-j}{2},\qquad
 \mathcal C_*=\frac{f(3/4)}{f(2)} .
$$
Both measured bosons have Lorentz spin one. The two samples of $f$ require physical justification. In the [positive chain](positive_finite_chain.md) a static minimizer decays with step factor $q$, $q+q^{-1}=2+j$, so its boundary stiffness in link units is $1-q=f(j)$. The other root comes from a growing transfer solution. It supplies no additional particle in that positive action.

**First extra assumption.** We take the gauge kinetic form and two wrapped-state charge assignments of a specific Freund–Rubin background as matching data for a defect theory. The known background is $\mathrm{AdS}_4\times M^{1,1,1}$. Its controlled classical limit is large flux. We postulate a four-dimensional particle regime and specify extra matter and a radial action below. Neither flat space with these couplings nor light charged roots of the wrapped states have been derived by this matching prescription. The distinction matters because a bare projective point leaves two neutral generators, and a smooth angular quotient by itself supplies no electroweak mass.

The same charge assignments that leave an electromagnetic current on the five-dimensional link give $K_Y/K_2=21/8$, hence $s_g^2=8/29$, for the inverse squared couplings. The photon has zero total five-form period on the north divisor. The complementary south chart has primitive metric action and a nonzero wrapped-state period. A metric match fixes the shape of the six-dimensional radial interval. We derive the massive pole equations and a relation between its first two photon exchange moments. The common positive chain with these sources misses $\mathcal C_*$ in its fixed-shift decoupling limit. We therefore also consider a smooth filling and an explicit alternative coupling of the fermions to the broken Abelian field. The same current also controls the static charged exchange and the pole-subtracted electromagnetic amplitude. These supply independent checks.

The relative six-form calculation in §12 couples the missing phase to the actual radial response. Section 13 identifies a separate geometric occurrence of both roots of the first de Vries polynomial in a charge-preserving membrane perturbation. Their role there is radial scaling. The relation between that perturbation and a particle spectrum is open.

## 2. One family of spaces

Let $A$ and $V$ be Hermitian spaces of dimensions three and two. The colour convention takes A to be an antitriplet. Use
$$
 B_6=\mathbb P(A)\times\mathbb P(V),\qquad
 {\cal X}=\operatorname{Tot} K_{B_6}
        =\operatorname{Tot}{\cal O}(-3,-2).
$$
Here $\mathbb P$ parametrizes lines. In the ordinary bundle identity for $K_{B_6}$ the constant determinant factors do not affect the topology. Their group action will matter. The circle link $K_7$ of this line bundle is $M^{1,1,1}$, up to circle orientation. For $p\in\mathbb P(V)$ the inverse image of p in ${\cal X}$ is
$$
 D_p=\operatorname{Tot}\big({\cal O}_{\mathbb {CP}^2}(-3)\otimes p^2\big)
        \simeq K_6,\qquad
 \Sigma_p=D_p\cap K_7\simeq S^5/\mathbb Z_3=K_5 .
$$
Thus $K_6$ is a divisor of the resolved cone and $K_5$ is its circle link. The projective line parametrizes the family of six-dimensional geometries. The effective theory uses one radially truncated divisor. In the eleven-dimensional membrane solution the eight-dimensional cone instead includes the holographic radial direction together with the seven-dimensional link.

The circle bundle, its anticanonical section ring and the wrapped five-cycles are established in [Fabbri et al., §§7.1.1–7.1.7](https://arxiv.org/pdf/hep-th/9907219#page=36). In particular the moduli of the weak five-cycle already form a projective line. The issue here is what can carry the phase of a physical weak order parameter and how the vector kinetic forms restrict to this divisor.

Let $a,b$ now denote the positive hyperplane classes of the two factors. The circle Euler class is $\pm(3a+2b)$. On $K_7$, $a=2u,\ b=-3u$ for a primitive class $u$. In the circle homotopy sequence the two sphere generators map onto the integers by $(3,2)$. The link is simply connected, though $H_1(K_5)=\mathbb Z_3$. On $D_p$ an ordinary line of degree k restricts to $k\bmod3$ on $\Sigma_p$. A flat lift across the whole disk cannot carry nontrivial holonomy around its contractible fibre. The effective point isometries of the squashed five-link are $U(3)/\mu_3\simeq PSU(3)\times U(1)$. A matter bundle must supply the centre action. The global quotient requires a group action on that bundle. The number of families is a separate matter question.

### Metric match to a finite Calabi region

In units of the internal Einstein radius L, normalize the seven-metric to $\operatorname{Ric}=6g$. Use Fubini–Study metrics of holomorphic sectional curvature four. The horizontal factors are $3/4,1/2$ and the circle radius is $1/4$ for a primitive angle $\psi$ of period $2\pi$. Write $K=\partial_\psi,\ \xi=4K$ and $\eta(\xi)=1$. Choose the orientation $d\eta=2(J_1+J_2)$, with the horizontal Kähler forms having line periods $3\pi/4,\pi/2$. See [Kim, Kim and Lee, eq. (3)](https://arxiv.org/pdf/1001.2902#page=3) and [the normalized seven-dimensional calculation](https://github.com/arivero/conneskk/blob/cfe1aff983af6d22b5e71cb74c6cc5f0936e1a39/paper/seven_m_theory.tex#L171-L210). We use L for the internal radius, with AdS radius $L/2$.

Use [Calabi's complete metric](https://www.numdam.org/article/ASENS_1979_4_12_2_269_0.pdf#page=17) on the canonical bundle over $\mathbb{CP}^2$. In the areal coordinate of [Krishnan and Kuperstein, eq. (4.4)](https://arxiv.org/pdf/0801.1053#page=14), with circle orientation aligned, it is
$$
 ds_6^2=\frac{dr^2}{U}+r^2g_{\rm FS}
       +\frac{r^2 U}{9}(d\psi+3{\cal A})^2,\qquad
 U(r)=1-\frac{r_b^6}{r^6},\qquad d{\cal A}=2J_{\rm FS}.
$$
At $r_b$ the circle collapses smoothly over the projective zero section. At infinity the link approaches the round lens space. The actual metric induced on $\Sigma_p$ by the seven-link is squashed. Equating the two coefficients at a finite wall $r=R_w$ gives
$$
 R_w^2=3L^2/4,\qquad R_w^2 U(R_w)/9=L^2/16,
 \qquad U(R_w)=3/4,\qquad R_w^6=4r_b^6.                          \tag{1}
$$
This removes a shape parameter if the induced metrics match without a relative warp factor. It is an intrinsic metric match. The gravitational junction equations remain open. The round metric at infinity is distinct from the induced metric at the weak point.

## 3. Gauge normalization and the two charges of a wrapped state

### Isometry and form-field terms

Write a four-dimensional gauge kinetic term as $-K_{ij}F^i_{\mu\nu}F^{j\mu\nu}/4$ in generator units. Let $R=2K=\xi/2$ be the geometric R generator. K without indices is the primitive circle generator, and R without a subscript in the charge equations is distinct from the wall radius. With $\operatorname{tr}t_i^2=1/2$, the mean squared lengths of a colour, weak and R generator on the unit metric are
$$
 I_3=\tfrac34(\tfrac16-\tfrac1{24})+\tfrac9{16}\tfrac1{24}
       =\tfrac{15}{128},\qquad
 I_2=\tfrac12(\tfrac14-\tfrac1{12})+\tfrac4{16}\tfrac1{12}
       =\tfrac5{48},\qquad I_R=\tfrac14 .
$$
For a unit vector in $\mathbb C^m$ the mean squared length of $t z$ is $1/(2m)$, while the mean squared vertical component $(z^\dagger t z)^2$ is $1/[2m(m+1)]$. The two vertical lifts have weights three and two. This yields the displayed factors.

An isometry X also varies the flux. In the dual seven-form description its unit five-form is $\sigma_X=*dX^\flat/2$, with $d\sigma_X=6\iota_X{\rm vol}_7$. The Einstein identity $\delta dX^\flat=12 X^\flat$ gives $\int|\sigma_X|^2=3\int|X|^2$. This reproduces the form-field contribution of [Barnes et al., eqs. (3.8), (3.11)–(3.12) and §7](https://arxiv.org/pdf/hep-th/0507146#page=13). It is important to include this factor before comparing with a harmonic vector. The harmonic five-form is orthogonal to the coexact $\sigma_X$.

In the electric frame for wrapped M5 particles, let $B$ denote primitive Betti charge and $\beta_5$ its five-form. This is the single vector associated with the nontrivial cohomology. Use
$$
 {\cal V}_7=9\pi^4/128,\qquad
 u=\frac{2}{9\pi}(J_1-2J_2),\qquad
 \beta_5=\frac{48}{\pi^2}*u .
$$
Indeed $u$ represents $a/6-2b/9$, is primitive as a Kähler form component and is harmonic. Its norm integral is $\pi^2/48$, so $\int u\wedge\beta_5=1$. The periods on the weak and colour divisors are $-3,2$. With $T_5=(2\pi)^{-5}\ell_p^{-6}$, $N=6L^6{\cal V}_7/(2\pi\ell_p)^6$ the magnitude of the flux and $2\kappa_{11}^2=(2\pi)^8\ell_p^9$, reduction gives
$$
 k=K_R=\frac{L^9{\cal V}_7}{2\kappa_{11}^2},\qquad
 K_B=\frac{L^{-3}\int|\beta_5|^2}{2\kappa_{11}^2 T_5^2},\qquad
 \frac{K_B}{k}=\frac{243}{8N^2}.
$$
Here the coefficient of $\beta_5$ in the potential is $A_B/T_5$. The magnetic M2 description would use the reciprocal coupling with its Dirac factor. Including it as a second independent field would double the vector. The tension convention is [Fabbri et al., eq. (5.27)](https://arxiv.org/pdf/hep-th/9907219#page=20). The flux and kinetic conventions use [Barnes et al., eqs. (5.12)–(5.16)](https://arxiv.org/pdf/hep-th/0507146#page=16) and [§7](https://arxiv.org/pdf/hep-th/0507146#page=23).

### Which point carries the neutral state?

Choose the sign of the brane coupling to give positive R on the two ordinary holomorphic divisors, and the Betti orientation above. At a fixed point of the weak Cartan, the integrated charge involves the **normal derivative** of that generator as well as its restriction to the circle. Let $p=[e_1]$, $T_3=\operatorname{diag}(1,-1)/2$. On this link $T_3=K$ as vector fields. The normal coordinate $w_2/w_1$ rotates with weight $-1$. In the normal plane the coefficient of $dT_3^\flat/2$ is that weight plus $\eta(T_3)=1/4$. Thus in units of the induced volume form
$$
 \left.\sigma_{T_3}\right|_{\Sigma_p}=-\tfrac34,\qquad
 \left.\sigma_R\right|_{\Sigma_p}=\tfrac12 .
$$
At the opposite point the first sign reverses. The volume is $9\pi^3/64$, hence $T_5L^6{\rm Vol}(\Sigma_p)=2N/3$. The brane at the north pole has $T_3=-N/2$ and $R=N/3$. It transforms with the weight of the excluded coordinate. The point itself has the opposite weak weight.

For a colour divisor the volume is $3\pi^3/16$ and the same R coefficient gives $4N/9$. The assignments are
$$
 \begin{array}{c|c|rr}
 &SU(3)\times SU(2)&R&B\\\hline
 A_N&\operatorname{Sym}^N\bar{\mathbf 3}\otimes\mathbf1&4N/9&2\\
 V_N&\mathbf1\otimes\operatorname{Sym}^N\mathbf2&N/3&-3 .
 \end{array}
$$
The weak orbit quantization has degree N, as in [Fabbri et al., §§7.1.5–7.1.7](https://arxiv.org/pdf/hep-th/9907219#page=42). Its lowest weak spin is $N/2$. Only the formal $N=1$ member is a doublet. Reversing the orientation conjugates the charge assignment.

## 4. The surviving electromagnetic current

### Charges, the cover and a closed extension

Use $C=NB$ as an endpoint charge convention and $R_0=R-2C/9$. The inverse kinetic coefficient in this convention is $K_C=N^2 K_B$. We posit states whose N-fold symmetric products have the charges above,
$$
 A=(\bar{\mathbf 3},1)_{(0,2)},\qquad
 V=(1,\mathbf2)_{(1,-3)},\qquad
 S=\det(A^*\oplus V)=(1,\mathbf1)_{(2,-12)}.                       \tag{2}
$$
Subscripts denote the integral charges $(R_0,C)$, with C the rescaled Betti charge and $\mathcal C$ reserved for the mass ratio. S denotes the determinant representation and, when specifying an amplitude, the scalar section in that line. In terms of $R,C$ its charge is $(-2/3,-12)$. It relates the two determinants and will give a mass to the surplus Abelian field. The scalar is additional matter. Antisymmetrizing identical commuting copies of a single vector would give zero.

This is an **endpoint cover**. On the Lie algebra the rescaling of B is innocuous. At the group level the map from the C circle to the B circle is $t_B=t_C^N$. Charges in the original wrapped lattice have C divisible by N. A field of $C=1$ does not descend for $N>1$. A consistent microscopic completion must supply new charged objects or change the allowed lines. Taking $N=1$ in the classical kinetic calculation loses large-flux control. We assume compatibility of the internal and spin identifications and trivial torsion data.

For a Cartan candidate $Q=T_3+\alpha R+\beta C$ require two properties.

1. At the chosen north weak point its five-form coupling can be continued as a closed form through $D_p$ with no net source on the bolt.
2. It acts trivially on the determinant order parameter.

The first property is a condition on the **restricted** field. A smooth closed five-form on the truncated filling has zero period on the wall by Stokes. Conversely zero period is sufficient here, since an exact top form on the wall admits a closed extension by taking the derivative of a cutoff primitive. The three restrictions in this calculation are invariant multiples of the volume. Thus cancellation of their periods cancels them pointwise. This restricted extension leaves the full eleven-dimensional flux equations to be solved. The two conditions give
$$
 -\tfrac12+\tfrac13\alpha-3\beta=0,\qquad
 -\tfrac23\alpha-12\beta=0 .
$$
Equivalently, the first is neutrality of the extremal wrapped state, with its weight divided by N. The solution and the orthogonal neutral generator are
$$
 \boxed{Y=R-C/18=R_0+C/6,\qquad Q=T_3+Y,\qquad
 X=R+16 C/27=R_0+22 C/27.}                                         \tag{3}
$$
The weak Cartan, R and Betti terms on the link have coefficients $-3/4,1/2,1/4$ in the volume units of §3. Only the first two have a metric projection, so **the point action of Q is $3K$**, since $T_3=K$ and $R=2K$ there. Identifying the primitive metric circle by itself with the charge of every endpoint would lose the normal rotation and the Betti contribution.

The same fact follows from the connected group. We take the faithful action on the proposed family to be
$$
 G_C=\frac{SU(3)\times SU(2)\times U(1)_0\times U(1)_C}
 {\langle(\omega_3,-1,1,e^{i\pi/3})\rangle},\qquad
 \omega_3=e^{2\pi i/3}I_3 .
$$
The geometric action on the resolved cone uses the tautological lines $\ell_A^3\otimes\ell_V^2$. Its central C weight is $3(2)+2(-3)=0$, its $R_0$ weight two. Fixing S imposes $t_0^2=t_C^{12}$. The connected kernel has $t_0=t_C^6$ and the standard maximal quotient with integral generator $6Y$. On A and V this says $\det A=\det V$. Fixing the lower V component leaves $V=\operatorname{diag}(\det A,1)$ on the connected stabilizer. On the north link the two tautological factors therefore supply one and two units of fibre rotation. The connected visible group is $(SU(3)\times U(1)_{3Q})/\mathbb Z_3$. The other component after fixing S is represented by $(1,-1,-1,1)$. It acts as fermion parity on the family below. Identifying it with the central $2\pi$ spin rotation is a global choice.

### The charge carrier is a physical assumption

A check on (2) is possible even on the wrapped lattice. A configuration with the charges of $S^N$ has $(B,R)=(-12,-2N/3)$. It is possible to realize those **integrated charges** with a smooth internal cycle. Conjugate the colour complex structure while keeping the weak one. A smooth divisor of bidegree $(3,2)$ in $\overline{\mathbb {CP}}^2\times\mathbb {CP}^1$ has class $-3a+2b$ in the original orientation convention. Such divisors exist by the very ample linear system. Adjunction gives trivial canonical class and weak Lefschetz gives simple connectivity, so the divisor is a K3 surface. Its full circle preimage has $B=-12$. This K3 is a different object from the six-dimensional weak divisor.

For the fluxless wrapped probe, put
$$
 \alpha_5=\eta\wedge(J_1^2-J_1J_2)/2,\qquad
 \beta_R=2\sigma_R=\eta\wedge(J_1+J_2)^2/2 .
$$
The first is closed and $\beta_5=-64\alpha_5/(3\pi^3)$. Their Hodge duals are $J_2-J_1/2,\ J_1+J_2$. Hence the largest absolute value on unit five-planes of $u'\alpha_5+w'\beta_R$ is $\max(|w'-u'/2|,|w'+u'|)$. With the integral prefactor $T_5L^6/2$ write $D=-NB/9$ for the integral of $\alpha_5$ and $R_{\rm WZ}$ for that of $\beta_R$. Optimizing the two signs gives
$$
 \Delta_{\rm tens}\ \ge\
 \frac{2|R_{\rm WZ}-D|+|R_{\rm WZ}+2D|}{3},\qquad
 \Delta_{\rm tens}=\frac{T_5L^6}2{\rm Vol}(\Sigma).
$$
Here $\Delta_{\rm tens}$ is static tension energy in AdS units. The weak cycle saturates the simpler bound $\Delta_{\rm tens}\ge |D|$ from $\alpha_5$. On the K3 preimage direct integration of $\beta_R$ gives $-2N/3$, using $-3(3\pi^3/16)+2(9\pi^3/64)$ for its unscaled integral. Its normal plane is complex for $-J_1+J_2$, the dual of $(4\alpha_5-\beta_R)/3$. This saturates the joint bound at $2N$. Only the first form is closed. The joint minimization fixes the Reeb moment as well as homology.

The K3 preimage is minimal for the unchanged metric by the Kähler minimality of the divisor and the geodesic circle fibres. A generic member breaks the non-Abelian symmetries as a classical configuration. This check gives neither a singlet condensate nor a massless elementary determinant. Its large tension motivates a separate microscopic mechanism for a light scalar. An Abelian boundary polarization in AdS would also require its own interpretation, as discussed in [Benishti, Rodríguez-Gómez and Sparks, §2](https://arxiv.org/pdf/1004.2045#page=12).

### A weak family and a predicted metric

Write $W=A^*\oplus V$ for the internal space in this paragraph. One chiral spinor of its determinant cover is
$$
 \chi=\Lambda^{\rm even}W\otimes S^{-1/2},\qquad S^{1/2}=(1,-6)
     \quad\text{in }(R_0,C).
$$
This is a choice of endpoint matter. Its components follow by exterior degree.

| Left-handed field | Colour exterior degree | $R_0$ | $C$ | $Y$ |
|---|---:|---:|---:|---:|
| $\nu^c$ | 0 | −1 | 6 | 0 |
| $u^c$ | 2 | −1 | 2 | $-2/3$ |
| $Q_L$ | 1 | 0 | 1 | $1/6$ |
| $e^c$ | 0 | 1 | 0 | 1 |
| $L_L$ | 3 | 0 | −3 | $-1/2$ |
| $d^c$ | 2 | 1 | −4 | $1/3$ |

The two charge directions are $R_0=2Y-(B-L)_{\rm matter}$ and $C=6[(B-L)_{\rm matter}-Y]$. We write $B-L$ below only for baryon number minus lepton number, distinct from Betti charge. On a field of colour exterior degree k, $B-L=1-2k/3$. The two mixed non-Abelian sums, the linear sums and the four cubic sums in $R_0,C$ vanish by the table with multiplicities $1,3,6,1,2,3$. There are four left weak doublets counting colour. The ordinary Yukawas with $H\in V$ and $S\nu^c\nu^c$ are invariant. The table gives a chiral template. Neither its localization nor the number of copies follows from this calculation. A separate $SO(32)$ flavour sector must be checked with its own charges, currents and extra states.

In units of k from §3, the generator norms are
$$
 \frac{(K_3,K_2,K_R,K_C)}k=
 (15/32,5/12,1,243/8),\qquad
 \frac{(K_Y,K_X,K_{YX})}k=(35/32,35/3,0).
$$
For example $K_Y/k=1+243/(8\cdot18^2)$, independent of N. The kinetic cross term in the integral $R_0,C$ basis is essential. Treat (3) as orthogonal real coordinates, without imposing unit periods separately on X and Y. With $g=K_2^{-1/2}, g_Y=K_Y^{-1/2}, g_X=K_X^{-1/2}$ and $g_Z^2=g^2+g_Y^2$, the predictions are
$$
 \boxed{\quad s_g^2=\frac8{29},\quad c_g^2=\frac{21}{29},\quad
 \frac{g_X^2}{g_Z^2}=\frac3{116},\qquad
 \frac{e^2}{g_3^2}=\frac9{29} .\quad}                                \tag{4}
$$
For the last equality $e^{-2}=K_2+K_Y$. These ratios concern a single normalized constant gauge mode for each unbroken generator. They require a common match of the kinetic tensors. In particular a separate Maxwell term for Y would be new data. The first number fixes the gauge-coupling angle. Determining the vector pole ratio requires the mass and kinetic operators below.

## 5. How a point acquires the missing phase

The bare orbit of $\Sigma_p$ is a two-sphere. Selecting p alone leaves the weak Cartan and both Abelian directions. A normal deformation alone would give a charged mass and miss a neutral mass. Here is a field with a physical phase which also selects the divisor. We describe the field on the weak family at each radial position. This is a choice of defect dynamics.

Let $s$ be the tautological line in the weak doublet V over $\mathbb P(V)$, with its induced Hermitian metric. Take a bosonic section $\Phi$ of s. Its covariant derivative uses the connection of this line, with no independent gauge field rotating the section. In the conjugate complex structure the lowest sections are
$$
 \Phi_H([w])=P_w H,\qquad P_w=ww^\dagger,\quad |w|=1,\quad H\in V .
$$
In fact the Hermitian duals are the ordinary holomorphic sections of ${\cal O}(1)$. The active action on the section includes the transformation of its argument and sends H to $gH$. Thus the sign of the weak centre is retained. For nonzero H the only zero on $\mathbb P(V)$ is the point $p=H^\perp$. For $H=v e_2$ and $w=(1,z)/\sqrt{1+|z|^2}$ the leading term at the zero is $v\bar z e_1$. The transverse derivative carries the phase. It is nonzero even though the value vanishes. The conjugate complex structure here matters for the sign of the Wess–Zumino charge in §3.

We give an action that selects this family without a harmonic truncation assumption. Normalize the projective measure $d\nu$ to one. In the dual degree-one convention write $L_1=\nabla^{1,0}$, $\bar L_1=\bar\partial$, or their conjugates on s. Use $g_{z\bar z}=(1+|z|^2)^{-2}$ in these norms. Choose
$$
 {\cal E}=b_0\|\bar L_1\Phi\|^2+
 \lambda\int[(|\Phi|^2-v^2)^2+\tfrac12 |L_1\Phi|^4]d\nu,\qquad
 {\cal L}_{\rm kin}=\int |D_\mu\Phi|^2d\nu .                       \tag{5}
$$
Both coefficients are positive. The derivative quartic uses internal derivatives only. For the lowest sections let $t=|\Phi_H|^2=|w^\dagger H|^2,\ u=|L_1\Phi_H|^2=|H|^2-t$. In the degree-one frame of metric $(1+|z|^2)^{-1}$, differentiation gives $L_1^\dagger L_1\Phi_H=\Phi_H$ and $L_1^\dagger(u L_1\Phi_H)=2u\Phi_H$. Thus the variation of the convex quartic functional at $\Phi_H$ equals $2|H|^2\Phi_H$. It has no component orthogonal to the two lowest sections.

For completeness the gap on that complement is three in the chosen units. On the Hopf cover the fixed right weight has magnitude $1/2$. Subtracting its square from the angular sum of squares and using $L_1^\dagger L_1-\bar L_1^\dagger\bar L_1=1$ gives $\bar L_1^\dagger\bar L_1=j(j+1)-3/4$, $j=1/2,3/2,\ldots$. Therefore for $\Phi=\Phi_H+\delta$ orthogonal decomposition and convexity give
$$
 {\cal E}(\Phi)\ge {\cal E}(\Phi_H)+(3b_0-2\lambda v^2)\|\delta\|^2,\qquad
 {\cal E}(\Phi_H)=\tfrac{\lambda}{2}[(|H|^2-v^2)^2+v^4].
$$
The last identity uses uniform $t/|H|^2$ on the unit interval. At $3b_0>2\lambda v^2$ the exact minima are the doublets of norm v. The unshifted density is $3\lambda u^2/2$, maximal at the zero. The kinetic term there is $|D_\mu H|^2/2$. It gives round orbit lengths and the usual doublet factors with $H=v e_2$. Its three broken tangents include a phase of positive kinetic norm. The coefficient $1/2$ of the derivative quartic makes this truncation exact. It is a choice of action. The lowest sections form the spin-half representation of the order parameter. All transverse gauge bosons retain Lorentz spin one.

If desired the family can be realized on the compact link by pulling the line back to $K_7$ and adding a positive stiffness along the connected five-dimensional fibres. Taking that stiffness times the first nonconstant vertical eigenvalue above $2\lambda v^2$ removes all fibre variation by the same convexity argument. The resulting section selects its own $K_5$. The radial model uses the corresponding doublet fields on the divisor, with positive radial gradient energy. No constant mode on the untruncated infinite-volume Calabi space has been assumed normalizable.

## 6. A positive action on the physical radial interval

### Kinetic normalization

We now choose how to test the matching. Use one gauge connection with the angularly invariant radial profiles on $K_6$, gauging the family and its endpoint bundles. Require the internal kinetic tensor for its generators to be the one in §3 times a single normalized radial measure. There is no separate freely propagating copy of the geometric photon. This is a matching assumption for a defect gauge theory. A derivation from eleven dimensions would need to show how the normal generators act on the family, how the other modes decouple and why no independent localized kinetic terms survive. Having two unrelated copies of the gauge fields would change both the pole count and the photon normalization.

For the Calabi metric of (1) use
$$
 y=\frac{r^6-r_b^6}{3r_b^6}\in[0,1],\qquad
 d\mu=\frac{6r^5dr}{R_w^6-r_b^6}=dy,\qquad
 {\cal L}=-\frac{12}{r_b^2}\partial_y\big[p(y)\partial_y\big],
 \quad p(y)=y(1+3y)^{2/3}.                                          \tag{6}
$$
Indeed $g^{rr}=U$ and the circle and radial metric factors cancel in the volume. The dimensional coefficient in (6) follows by transforming $r^{-5}\partial_r(r^5U\partial_r)$ using (1). Use the regular finite-energy solution at the zero section and the variational boundary condition at the wall. The free outer condition is Neumann. The zero profile is the constant 1 of unit norm. Uniform angular sources refer to the current after projection onto the specified internal representations. An angular point source would excite additional modes.

The underlying gauge action has a term $-K_{ab}\int d\mu\, F_{\mu\nu}^aF^{b\,\mu\nu}/4$ and the corresponding positive radial form from $g^{rr}K_{ab}F_{r\mu}^aF_r^{b\,\mu}$ with coefficient $1/2$ in the Euclidean quadratic action. Use (5) with positive radial derivatives for the doublet. For S take the ordinary covariant kinetic term and a positive potential $\lambda_S(|S|^2-v_S^2/2)^2$ in the bulk or on the boundary as specified. In the bulk example constant minima solve the static equations. The wall option uses a singlet confined to the wall. The coefficient $v_S$ is independent of v. The simplest model sets other scalar interactions to zero. A background varying in radius needs its own scalar potential and boundary conditions. We only use general profiles to state bounds.

Use canonical connection components
$$
 A_\gamma=s_g W^3+c_g B_Y,\qquad Z_0=c_g W^3-s_g B_Y,\qquad X_\mu .
$$
Let $w=g_Z^2 v^2/4$ and $d=(70g_X/9)^2 v_S^2$ for the constant scalar case. More generally let w and d be the nonnegative mass forms from the same doublet and singlet directions. The charges $X_H=-13/9,\ X_S=-70/9$ give
$$
 h=\frac{26g_X}{9g_Z}>0,\qquad h^2=\frac{169}{783},\qquad
 \begin{aligned}
 A_\gamma^{(2)}&={\cal L},\\
 A_W&={\cal L}+c_g^2w,\\
 A_N&=\begin{pmatrix}{\cal L}+w&hw\\ hw&{\cal L}+h^2w+d\end{pmatrix}.
 \end{aligned}                                                      \tag{7}
$$
For example, the neutral potential is $w|Z_0+hX_\mu|^2+d|X_\mu|^2$ inside the quadratic form with overall factor $1/2$. The unbroken electroweak limit is $v\to0$ at fixed determinant breaking. This moves the charged and neutral weak potentials together.

### What the current measures

For a current functional j with $j(1)=1$, write $G_j(q)=\langle j,({\cal L}+q)^{-1}j\rangle$ with $q$ Euclidean squared momentum. The wall choice is $j(u)=u(1)$. A spectral expansion gives
$$
 G_j(q)=\frac1q+\sum_{a>0}\frac{r_a}{q+\lambda_a},\qquad
 r_a=|j(\varphi_a)|^2,\quad {\cal L}\varphi_a=\lambda_a\varphi_a,\quad
 \int|\varphi_a|^2d\mu=1 .
$$
The electromagnetic exchange is $e^2G_j$ on the photon tower, with charge factors on the two external legs. Its massless pole has residue $e^2$ for unit charges. Massive neutral modes also contribute to electromagnetic scattering. A sum rule for $G_j$ refers to the modes of the photon direction, or to data with the other exchanges explicitly removed.

At Minkowski squared momentum s solve $(A-s)u=0$ on each channel, including its boundary conditions. For a normalized charged mode $W_i$ the coefficient of $(M_i^2-s)^{-1}$ in left-current exchange is $g^2|j(W_i)|^2/2$ in the $T^\pm$ convention. For a normalized neutral mode $(Z_i,-U_i)$ it is the product of the vertices
$$
 {\cal V}_{if}=g_Z j(Z_i)(T_{3f}-s_g^2 Q_f)-g_X j(U_i)X_f,\qquad
 \int (|Z_i|^2+|U_i|^2)d\mu=1 .                                     \tag{8}
$$
These formulas require the specified, common fermion profile. If the boundary amplitudes are used instead, with inverse quadratic form $\Gamma(s)$ obtained by integrating out the interior, the normalization denominator for a null vector u at $s_i$ is $-u^\dagger\Gamma'(s_i)u$. This is the integrated kinetic norm by differentiation at the stationary interior field. A zero of the determinant with zero vertex on the probe does not supply an observed pole.

For muon and electron doublets with the same normalized profile, and no independent local four-fermion terms, the full tree result is
$$
 \frac{G_F}{\sqrt2}=\frac{g^2}{8}\langle j,A_W^{-1}j\rangle,\qquad
 {\cal F}=M_W^2\langle j,A_W^{-1}j\rangle
     =\frac{4\sqrt2 G_F M_W^2 s_g^2}{e^2}.                          \tag{9}
$$
This distinction between a pole and a static inverse also applies to the positive chain.

### Explicit poles in the homogeneous vacuum

When w and d are positive constants, put $D=d/w$ and
$$
 z_\pm=\frac{1+h^2+D\ \pm\sqrt{(1+h^2+D)^2-4D}}2 .
$$
The full radial squared poles, including the zero profile $\lambda_0=0$, are
$$
 \lambda_a,\qquad \lambda_a+c_g^2 w,\qquad
 \lambda_a+w z_-,\qquad \lambda_a+w z_+ .                          \tag{10}
$$
A neutral eigenvector is $\varphi_a(1,-(1-z_\pm)/h)$ divided by $\sqrt{1+(1-z_\pm)^2/h^2}$. In particular the pole weights in (8) are fixed. The light mass ratio is $\mathcal C=c_g^2/z_-$, with $0<z_-<1$. If a specified ratio is used as input, elimination of the independent singlet scale predicts
$$
 \boxed{\quad
 \frac{M_{Z'}^2}{M_Z^2}=
 \frac{1+h^2/(1-z_-)}{z_-},\qquad z_-=\frac{c_g^2}{\mathcal C} .\quad} \tag{11}
$$
The prime denotes the orthogonal constant-mode neutral pole. A radial excitation could be lighter. For $\mathcal C=\mathcal C_*$ this gives $M_{Z'}/M_Z\simeq2.12$. The choice of $\mathcal C_*$ here consumes an input. Equation (11) and the current residues are the tests.

## 7. A geometric test that does not use either weak mass

The intrinsic metric match also predicts a feature of the unbroken exchange. For the wall functional write
$$
 G(q)=q^{-1}+\Pi_0-q\Pi_1+O(q^2).
$$
There is no independent boundary kinetic term in (6). The zero-mean Green function $f_0$ for the functional $u(1)-\int u\,d\mu$ satisfies ${\cal L} f_0=\delta_1-1$ in the weak sense. It is
$$
 f_0(r)=\frac{r^2-\langle r^2\rangle}{12}.
$$
Indeed $r^{-5}\partial_r(r^5 U\partial_r r^2)=12$, the bolt flux vanishes and the normalized wall flux is unity. Thus $\Pi_0=f_0(R_w)$ and $\Pi_1=\int f_0^2d\mu$. With $t=4^{1/3}$, the two dimensionless moments of $r^2$ are
$\langle r^2\rangle/r_b^2=t-1/4$ and
$\langle r^4\rangle/r_b^4=(4t^2-1)/5$. It follows that
$$
 \boxed{\quad \Pi_0=\frac{r_b^2}{48},\qquad
       \frac{\Pi_1}{\Pi_0^2}=8t-\frac{16}{5}t^2-\frac{21}{5} .\quad}  \tag{12}
$$
This is a low-momentum contact and slope relation with the radius eliminated. Local contact operators, a modified radial kinetic density or a different matching of the two induced metrics can change it. In particular a generic product disk is not the geometry in (1).

The first correction cannot be moved arbitrarily high in mass at fixed $\Pi_0$. Put $\rho_a=r_b^2\lambda_a/12$. Multiplying $-(p\varphi_a')'=\rho_a\varphi_a$ by $2y\varphi_a'$ and using the regular and Neumann endpoints gives
$$
 r_a=1-\frac1{\rho_a}\int_0^1\frac{2y}{1+3y}\,p(y)|\varphi_a'|^2dy,
 \qquad \frac12<r_a<1\quad (a>0).                                 \tag{13}
$$
Thus every positive radial photon mode has an appreciable wall residue. Also $\lambda_1\le\Pi_0/\Pi_1$ by the positive spectral sum.

For constant w, $M_W^2=c_g^2 w$ and (9) gives
$$
 {\cal F}=M_W^2 G(M_W^2),\qquad
 0\le{\cal F}-1\le M_W^2\Pi_0,\qquad
 \frac{M_{\gamma,1}^2}{M_W^2}\le
 \frac{1}{(\Pi_1/\Pi_0^2)({\cal F}-1)}                              \tag{14}
$$
when ${\cal F}>1$. For general nonnegative w use $A_W\ge{\cal L}$ and $A_W\ge M_W^2 I$. Taking the inverse of their convex combination gives ${\cal F}\le 1/u + M_W^2\Pi_0/(1-u)$ for $0<u<1$. Minimizing yields the weaker $\Pi_0\ge(\sqrt{\cal F}-1)^2/M_W^2$ for an excess. The same proof holds for a general common j with its own $\Pi_0$. The specific value (12) and the wall weights (13) use the wall probe.

A further test is the coupling of a radial Higgs excitation that rescales the doublet background at fixed shape, $v(r)\mapsto(1+\delta h/v_{\rm tot})v(r)$, with $v_{\rm tot}^2=\int v(r)^2d\mu$. Assume a canonical fluctuation in this direction and no admixture of the singlet. For the unit light W mode let $m_v^2=\int c_g^2 w |W|^2d\mu$. Then $g_{hWW}=2m_v^2/v_{\rm tot}$. Positivity gives $m_v^2\le M_W^2$, and the constant trial vector gives $M_W^2\le g^2 v_{\rm tot}^2/4$. Therefore with $v_F=(\sqrt2G_F)^{-1/2}$
$$
 \kappa_W=\frac{g_{hWW}v_F}{2M_W^2}\ \le\ {\cal F}^{-1/2}.
$$
Equality holds in the homogeneous doublet model. It is a test of the common order parameter as well as of the current assignment.

## 8. What becomes of the de Vries response?

The circle fibration provides a radial coordinate but does not discretize it. An explicit way to recover the chain is to place Higgs terms on thin concentric shells. For a general radial form $\int P(r)|u'|^2dr$, a static minimizer between shells has constant $P u'$. The exact link coefficient is
$$
 c_{ij}=\left(\int_{r_i}^{r_j}\frac{dr}{P(r)}\right)^{-1}
$$
with radii ordered increasingly. For (6) the integral is proportional to $\int dr/[r^5 U(r)]$, which diverges logarithmically at the bolt. Equal spacings in this integral give equal links, accumulating geometrically near the bolt. A final free interval has a constant static profile. This realizes the [chain hopping](electroweak_chain_sources.md) on any finite collection of these shells. Equal spacing and equal integrated Higgs strengths are additional dynamical inputs. Gauge invariance does not place the shells.

There is a physical restriction even if those inputs are granted. Suppose all the equal weak shells carry the doublet of §5, no scalar on the outer kinetic site, with an arbitrary nonnegative singlet form. Let J denote the $Z_0 Z_0$ shift in units of the common link. The charged shift is $c_g^2 J$. At the same kinetic weights the light neutral squared mass is bounded **above** by the eigenvalue obtained by setting the X component to zero. This statement follows from the Rayleigh quotient before any static approximation.

To specify when the static result gives the pole, put the equal-link coordinate x at zero on the wall and count the shells at $1,\ldots,n$. Use wall kinetic weight one and let $\nu$ be the remaining positive kinetic measure in link units, including any smooth bulk contribution. Write $A=\int d\nu,\ D=\int x\,d\nu$ and let E be the radial derivative plus shell mass energy in these units. For a scalar channel of shift J,
$$
 K[u]=|u(0)|^2+\int|u|^2d\nu
       \le(1+2A)|u(0)|^2+2DE,\qquad
 K[u]\le DE\quad\text{if }u(0)=0 .
$$
This follows from $|u(x)-u(0)|^2\le x E$. The static minimum at $u(0)=1$ is
$$
 F_n(J)=f(J)\frac{1-q^{2n}}{1+q^{2n+1}},\qquad q=1-f(J).
$$
Since $E\ge F_n|u(0)|^2$, the actual first squared pole in link units satisfies
$$
 \frac{F_n}{1+2A+2DF_n}\le z_1\le F_n,\qquad z_2\ge 1/D .
$$
The upper bound uses the static trial field, the second pole uses the codimension-one Dirichlet subspace. The wall weight of the first pole is at least $(1-2D)/(1+2A)$ for small D. The photon has weight $1/(1+A)$. Thus $n\to\infty$, $A,D\to0$ at fixed positive J is a sufficient pole limit. Merely refining a smooth cap of fixed size does not take this limit.

For this theory the consequence is
$$
 \liminf\mathcal C\ \ge\ \frac{f(c_g^2J)}{f(J)}
    >\sqrt{c_g^2}=\sqrt{21/29}>\mathcal C_* .                       \tag{15}
$$
Indeed $f(J)/\sqrt J=\sqrt{1-f(J)}$ is strictly decreasing. A neutral pole entering below the trial mode only increases the ratio. This test assumes that the light poles have current overlap. Directly assigning $J_W=3/4,J_Z=2$ would call for a relative shift $3/8$, incompatible with the charge and doublet construction. The radical therefore distinguishes this fixed-shift limit from smooth radial propagation. The proof uses only the decaying transfer solution.

### Can a different charge lift restore the two samples?

Keep the same two isometry and harmonic currents and their kinetic normalization but relax the particular choice of the determinant. Let $Y=(n/2)R+\lambda C$, with $Y(V)=\sigma/2,\ \sigma=\pm1$, allowing the conjugate weak assignment. Then
$$
 \lambda=(n-3\sigma)/18,\qquad
 Y(A)=(n-\sigma)/3,\qquad
 K_Y/k=\frac{11n^2-18\sigma n+27}{32}.
$$
A colour antitriplet singlet of weak isospin in the assumed $U(3)_Q$ endpoint has charge $1/3$ modulo one. Hence $n-\sigma=1\bmod3$. Opposite colour convention exchanges the two nonzero residue classes. Either way n is integral and $n=\sigma$ is forbidden. That exceptional lift would have given an electrically neutral colour endpoint.

The quadratic numerator is therefore at least 27, attained on the pure Betti branch. Thus $c_g^2\ge81/121$ and every fixed positive doublet shift in the above limit gives
$$
 \liminf \mathcal C>\frac9{11}>\mathcal C_* .
$$
This test uses the charge of an actual endpoint A. The period of $A_N$ alone for $3\mid N$ would not establish it. It also assumes the round orbit metric of one doublet. A higher weak representation changes the charged and neutral shifts already in the action. In particular a canonical extremal spin $N/2$ condensate of hypercharge $N/2$ gives the doublet shift ratio divided by N. Its use would require a dynamical reason to condense that heavy state and a new neutral-current test. For the finite radial bound $\mathcal C\ge c_g^2$ proved below, the target requires $11n^2-18\sigma n+27\le 40\mathcal C_*/[3(1-\mathcal C_*)]$. For the antitriplet convention only $(n,\sigma)=(0,-1),(2,1)$ survive. Their geometric photon windings are respectively $-1$ and 3. We keep the second choice for the following current tests and retain the smooth radial kinetic energy.

## 9. Two physical choices of the light fermion current

### Minimal coupling to the full group

For nonnegative w and d of nonzero support, write the normalized lowest neutral eigenvector as $(Z,-U)$ with eigenvalue $m=M_Z^2$. The energy contains $w|Z-hU|^2+d|U|^2$. Taking absolute values lowers the derivative energy and cannot increase this potential. Positivity on a connected interval and coupling by w then give $Z,U>0$. The scalar combination $\phi=Z-hU$ satisfies
$$
 [\,{\cal L}+(1+h^2)w-m\,]\phi=h\,dU .
$$
The operator on the left has strictly positive bottom by the trial bound $m\le\lambda_{\min}({\cal L}+w)$ and strict monotonicity in w. Its Green function preserves positivity. Hence $\phi>0$. These arguments include nonnegative boundary masses with the corresponding regular traces. For a common nonnegative lepton profile define $t=h\,j(U)/j(Z)$. We obtain
$$
 0<t<1,\qquad \mathcal C\ge c_g^2 .
$$
The second inequality uses concavity of $\lambda_{\min}({\cal L}+a w)$ in a, its value zero at $a=0$ and the neutral trial bound.

The table in §4 gives
$$
 X_f=\tfrac{35}9(B-L)_f-\tfrac{26}9Y_f,\qquad
 X_{\ell_L}=-22/9,\quad X_{e_R}=-1 .
$$
In units $g_Zj(Z)$, (8) gives $g_L=-1/2+s_g^2+22t/26,\ g_R=s_g^2+9t/26$. Therefore
$$
 \boxed{\quad p_\ell=\frac{1-(g_L+g_R)/(g_L-g_R)}4
              =\frac{s_g^2+9t/26}{1-t}>\frac8{29} .\quad}           \tag{16}
$$
For uniform breaking (10) this becomes $p_\ell=1-\mathcal C+(35/26)(\mathcal C/c_g^2-1)$. At the target it is about 0.321. Changing the two positive scalar profiles, or changing the common lepton position, cannot reverse (16). The pole-current test calls for a change in **how matter sees the broken Abelian field** if a weak-scale interpretation is sought.

### A connection that preserves the determinant identification

Where $S\ne0$, its unit phase identifies $\det A$ with $\det V$. Suppose the visible fermions use the connection preserving that identification, the original projective colour connection and the V connection. For $D=d-i\mathcal A,\ S=|S|e^{i\theta}$, set
$$
 b=\operatorname{tr}{\cal A}_V-\operatorname{tr}{\cal A}_A-d\theta,\qquad
 {\cal A}_A^{\rm vis}={\cal A}_A+\tfrac13 b\,I_3,\qquad
 {\cal A}_V^{\rm vis}={\cal A}_V .
$$
This is the unique central shift on A making the phase parallel while holding the two specified transports fixed. In $\chi$ the shift is $-k b/3+b/2=(B-L)b/2$ on colour exterior degree k. The second term comes from the inverse determinant half and must be retained. Use the original connection on the S kinetic term. The new visible coupling in unitary gauge is
$$
 X_f^{\rm vis}=X_f+\tfrac12(B-L)_f X_S=-\tfrac{26}9 Y_f .
$$
The electromagnetic and charged currents are unchanged. The Goldstone derivative in b is required away from unitary gauge. On this patch the rephasing $\psi_f=e^{i(B-L)_f\theta/2}\chi_f$ makes the Majorana term proportional to $|S|\psi_{\nu^c}\psi_{\nu^c}$. Around winding defects this need not be a single-valued change of variables.

This choice is meaningful for external charge bundles pulled back without internal determinant flux. With colour and weak line-twist degrees $a',b'$ over $\mathbb{CP}^2$, an everywhere nonzero S would require $2b'-3a'=0$. The boundary alone only sees the congruence modulo three. An arbitrary gauge-invariant multiple of b would preserve the gauge transformation laws. The requirement of parallel determinant transport is an extra physical prescription, which must be tested.

**A positive realization and its cost.** On the colour projective space let $N_\ell$ count occupation of the tautological line in the colour exterior algebra, a projector with invariant average $k I/3$. Add two massive vectorlike channels on each chiral field f, with the original non-Abelian representations and charges shifted by $\pm q_S$. Local mass terms on the colour-line family are
$$
 \bar F_+[M F_+-y S(1-N_\ell)f]
       +\bar F_-[M F_--y S^*N_\ell f]+{\rm h.c.}
$$
The bars denote independent conjugate representations. The light kernel is the graph of the two indicated maps divided by $\sqrt{1+|yS/M|^2}$. Its shifted fraction is $\omega=|yS|^2/(|M|^2+|yS|^2)$. The full horizontal action moves the colour line and rotates the fibre. Equivariance gives $D_{\rm hor}N_\ell=0$. A fixed-line calculation would omit an orbital contribution and change the colour current. With the invariant average the shift is $\omega(1-2k/3)b$. A weak ladder acts at fixed k, so the complete charged matrix element is unchanged with common up and down mixing within each doublet. The original Yukawas can couple through the unshifted block, with the projected factors included in the physical masses.

In a four-dimensional implementation one can instead use three unshifted copies including f, $3-k$ copies shifted by $q_S$ and k shifted by $-q_S$. Pair all extra fields with conjugates. Use equal mass constraints to identify the two extra unshifted copies with f and the three shifted ones with $yS^{(\ast)} f/M$. The same normalized weights follow without an angular-mode hypothesis. This is a regular realization even at $S=0$. Equal shifted and unshifted norms require $|yS|=|M|$. The metric of $K_6$ alone does not enforce that equality or the higher-dimensional fermion mode gap. With unequal norms the residual baryon-minus-lepton coupling is multiplied by $1-2\omega$.

There is an independent consequence if equal mixing is realized by these resolved channels. The mean $B-L$ charge vanishes while its mean square is $2-(B-L)_f^2$. By completeness the inclusive squared X transition strength to the heavy states, with common gauge and kinematic factors stripped, has quark-to-lepton ratio $17/9$ per incident species. A local current operator giving the same light vertex need not give this inclusive strength.

For the determinant-preserving current the Z vertex is
$$
 g_Z[(j(Z)-h j(U))T_3-(s_g^2 j(Z)-h j(U))Q],\qquad
 p_\ell=1-\frac{c_g^2}{1-t} .                                      \tag{17}
$$
For constant w and d the light pole now has $p_\ell=1-\mathcal C$ because $t=1-z_-$. Thus a distinct coupling of the very same fermion charges changes the direction of the angular correction. It does not change the mass operator (7).

## 10. A dynamical boundary calculation

Keep the common radial kinetic measure (6), the constant doublet mass w and a determinant field confined to $K_5$. Write its positive mass coefficient as $\delta$, so the last term of the neutral form is $\delta |X_\mu(1)|^2$. This is a different distribution of S from (10). The photon and charged poles are unchanged. Put $n=1+h^2$ and rotate to $P=(Z-hU)/\sqrt n,\ T=(h Z+U)/\sqrt n$ in the sign convention of (8). The bulk shifts are $n w,0$. Since the wall field couples to $T-hP$, the exact inverse boundary exchange in these coordinates is
$$
 \Gamma(s)=
 \begin{pmatrix}
  G(nw-s)^{-1}&0\\ 0&G(-s)^{-1}
 \end{pmatrix}
 +\frac{\delta}{n}\begin{pmatrix}h^2&-h\\-h&1\end{pmatrix}.           \tag{18}
$$
This follows either by solving the two fixed-wall variational problems or by the rank-one resolvent identity. At a simple kernel vector $(P_w,T_w)$ its kinetic norm is
$$
 {\cal N}=
 \frac{-G'(nw-s)}{G(nw-s)^2}|P_w|^2+
 \frac{-G'(-s)}{G(-s)^2}|T_w|^2 .
$$
Both terms are nonnegative by the spectral expansion. Transform back to $Z,U$ in (8) and divide the product of the vertices by ${\cal N}$. At a singular point of the fixed-wall problem one uses the continued resolvent. No value of the zero-momentum stiffness has been identified with a mass.

Write $m=M_Z^2$, $b=n\mathcal C/c_g^2-1$ and suppose $m<\lambda_1$ and $0<b\le\mathcal C$, as appropriate to the target before the first excited photon. The unperturbed massless branch gives a pole at zero. A positive rank-one perturbation puts the ground neutral pole below the next unperturbed mass for nonzero wall overlaps. Its equation, the two wall amplitudes and the angle from (17) are
$$
 \begin{aligned}
 1+\delta [h^2G(bm)+G(-m)]/n&=0,\\
 a=-G(-m)/G(bm)&=hT_w/P_w>h^2,\qquad
 t=\frac{a-h^2}{1+a},\\
 p_\ell&=1-\frac{c_g^2(1+a)}n
       \quad\text{for determinant-preserving transport}.
 \end{aligned}                                                      \tag{19}
$$
Here a and b are dimensionless response ratios. The light root is unique in the first interval by strict monotonicity of the resolvent in s. The charge, $G_F$, and the neutral pole may be used for calibration if the cap scale is known separately. Equation (9) is then $G(M_W^2)=4\sqrt2G_Fs_g^2/e^2$, a strictly decreasing equation with exactly one positive solution in the radial model. It predicts $M_W$. Equation (19) determines the determinant stiffness, subject to positivity, and tests the neutral current with no further adjustment.

### A joint mass and current test independent of the radial spectrum

At first sight one might expect enough freedom to choose $G$ to reach the mass ratio. The same positive weights enter the Fermi amplitude. Inserting the spectral sum in (19) gives
$$
 \frac{b-a}{b}
 =\sum_{j>0} r_j m
   \left(\frac1{\lambda_j-m}+\frac a{\lambda_j+bm}\right)
 \ \ge\ \frac{1+a}{\mathcal C}({\cal F}-1).
$$
Each denominator on the left is at most $\lambda_j+\mathcal C m$. In particular
$$
 \boxed{\quad {\cal F}-1<
     \frac{\mathcal C}{b}\left(\frac{\mathcal C}{c_g^2}-1\right).\quad}  \tag{20}
$$
For matter obeying (17), using the observed $p_\ell$ in (19) gives the stronger upper bound $\mathcal C(b-a)/[b(1+a)]$. The weaker bound (20) needs only the common charged wall current and the neutral mass equation. It applies to other positive radial measures if the doublet shift is constant **in the entire kinetic measure** and the singlet and currents are supported on the same boundary. A kinetic term without its corresponding mass term would change the hypothesis.

### A tree comparison and its limits

Use $\alpha(0)^{-1}\simeq137.036$ and $G_F\simeq1.16638\,10^{-5}\,{\rm GeV}^{-2}$ as a direct tree substitution only. The [PDG definitions of the charge and Fermi constant](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-standard-model.pdf#page=15) specify the observables. The [running-width conversion](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-standard-model.pdf#page=10) in the convention $s_\star=\bar M^2-i\bar M\bar\Gamma$ is $\bar M=M/\sqrt{1+(\Gamma/M)^2}$. The [Z listing](https://pdg.lbl.gov/2026/listings/rpp2026-list-z-boson.pdf) therefore corresponds approximately to $\bar M_Z=91.15$ GeV. The [LEP and SLD lepton-universal extraction](https://arxiv.org/abs/hep-ex/0509008) gives $p_\ell\simeq0.23153$. We use these numbers to locate the size and direction of the required matching corrections.

* At $\mathcal C_*$ one needs ${\cal F}\simeq1.28$ by (9). The right side of (20) is about 0.186, allowing ${\cal F}<1.186$. With the screened pole current the stronger test gives about 1.028 as the upper limit on ${\cal F}$. Even without committing to the radial shape this wall-singlet model fails the direct tree substitution.
* With a homogeneous bulk singlet the bound (20) need not hold. Equations (12)–(14) still require $M_{\gamma,1}\lesssim2.86 M_W$ and a squared electromagnetic wall coupling above half that of the photon for the same ${\cal F}$. This concerns the angular singlet tower, which a wall source of the stipulated symmetry excites. Other angular profiles can introduce additional states. An aligned Higgs in the homogeneous model would give $\kappa_W\simeq0.88$.
* If one keeps the literal gravitational normalization $k=M_4^2L^2/2$, (1), (4) and (12) give $\Pi_0=3/[145\,4^{1/3}e^2 M_4^2]$ with $M_4$ the reduced Planck scale. Such an effect is far too small to supply a weak-scale excess. The associated AdS curvature presents a further problem for the assumed flat-space particle regime. Treating the common scale as emergent can avoid the identification with $M_4$, but leaves the radial bounds intact under the common-kinetic assumption.

The numbers are not a new experimental fit. A running coupling substituted into a tree formula would not determine the self-energies, the charged four-fermion matching or the neutral vertex corrections. RG evolution, duality and a low-energy string interpretation remain possible matching mechanisms. None has been used to assign an arbitrary offset to a pole.

## 11. Where a different matter profile can help

The pole measurement and the low-energy parity measurement supply independent information. Subtract the photon from the exchange at zero momentum. On the determinant-preserving branch put
$$
 \begin{gathered}
 G_N=A_N^{-1},\quad u=(1,h)^t,\quad v_X=(0,1)^t,\\
 A=\langle uj,G_Nuj\rangle,\quad B=\langle uj,G_Nv_Xj\rangle,\\
 D_X=\langle v_Xj,G_Nv_Xj\rangle,\quad C_W=\langle j,A_W^{-1}j\rangle .
 \end{gathered}
$$
All functionals are in the same kinetic measure. We assume finite traces at the source. Relative to the charged-current normalization the two coefficients in the parity-violating square are
$$
 \rho_0=\frac{A}{c_g^2 C_W},\qquad
 p_{\rm PV}=s_g^2+h c_g^2\frac{B}{A}.
$$
Indeed the source vector is $g_Z[u(J_3-s_g^2 J_Q)-h c_g^2v_X J_Q]$. In (10) the constant-mode approximation gives $p_{\rm PV}=s_g^2$ even when the light Z angle changes. The second pole matters.

**Point coupling anywhere on the interval.** Solve $G_N v_X j=(Z,X)^t$. Positivity in the sign-flipped system gives $X>0$. Write $P=Z+hX$. Integrating the two equations with the constant test gives $\int wP=0$ and $\int d X=1$, where d is the singlet mass measure. Also
$$
 ({\cal L}+nw)P=h(j-d X).
$$
For $j=\delta_{y_0}$ the positive scalar Green function $f=({\cal L}+nw)^{-1}j$ is maximal at $y_0$. Testing with $(f-f(y_0))_+$ proves it, including a regular endpoint. Hence
$$
 B=h\int [f(y_0)-f(y)] X(y)\,d(dy)\ge0,\qquad
 p_{\rm PV}\ge8/29 .                                                \tag{21}
$$
Here $d(dy)$ denotes integration against the nonnegative singlet mass measure. A delta function exactly at a bolt of divergent evaluation norm would need a resolved core. Equality can include a plateau. Moving a common point probe alone is insufficient.

**A constructive alternative.** Put the determinant mass at a regular inner shell, the doublet mass at the wall and a fraction $t\in(0,1)$ of the common current at the inner shell. The rest of the current stays at the wall. Let the integrated doublet and determinant coefficients be $W,D>0$. At zero momentum the empty outer and inner parts have constant continuation. The two shell values are joined by the exact stiffness $\kappa=(\int_{y_1}^1 r_b^2\,dy/[12p(y)])^{-1}$. The two-cell mass forms are therefore the exact static restriction of (7), with the gradient matrix $\kappa\left(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\right)$. Direct elimination gives
$$
 A=\frac1W+\frac{(1+h^2)t^2}{\kappa},\qquad
 B=-\frac{ht(1-t)}{\kappa},\qquad C_W=\frac1{c_g^2 W}+\frac{t^2}{\kappa}.
$$
Thus a positive distributed current can give $p_{\rm PV}<s_g^2$. This changes the mechanism responsible for (21). The shell fraction needs a dynamical origin, and one must retain the intervening kinetic measure at finite momentum.

**The cost of this escape.** For any common profile, put $U=\langle j,({\cal L}+w)^{-1}j\rangle$. A trial field with zero X component gives $A\ge U$, and ${\cal L}+c_g^2w\ge c_g^2({\cal L}+w)$ gives $U\ge c_g^2 C_W$. Let $v=({\cal L}+w)^{-1}j$ and $d_j=uj-A_N(v,0)^t$. Then
$\langle d_j,G_N d_j\rangle=A-U$ and
$\langle d_j,G_N v_X j\rangle=B$. Cauchy yields $B^2\le(A-U)D_X$. After completing the square $\rho_0(J_3-p_{\rm PV}J_Q)^2$, the remaining pure electric term, in units of $g^2 C_W$ in the exchange kernel, satisfies
$$
 \boxed{\quad
 \eta_Q=\frac{h^2c_g^4}{c_g^2 C_W}
      \left(D_X-\frac{B^2}{A}\right)
   \ge\frac{\rho_0}{\rho_0-1}(p_{\rm PV}-s_g^2)^2 .\quad}              \tag{22}
$$
At $\rho_0=1$ the undivided inequality forces $p_{\rm PV}=s_g^2$. Heavy photon modes add nonnegative exchange to the pure electric term. The assumption of no independent four-current subtraction is required. For illustration, a shift of $0.04$ at $\rho_0=1.001$ costs at least 1.60 times this charged normalization. These two values illustrate the scale of the tradeoff. They are not a common fit to low-energy data.

A physical profile should therefore be tested jointly against charged exchange, both neutral pole vertices, low-energy parity violation and the regular electromagnetic amplitude. Fitting the static chain alone would miss all four tests.

### Joint lower bound with the charged pole

There is a stronger test. The distortion of the Fermi amplitude and the shift of the low-energy angle draw on the same positive quadratic form. Write $\lambda=M_W^2,\ t=s_g^2,\ c=c_g^2,\ v=A_W^{-1}j$, now using v for a response vector. Introduce
$$
 y=\frac{\langle v,{\cal L}v\rangle}{C_W},\qquad 0\le y\le1 .
$$
Testing the inverse of ${\cal L}+w$ with v gives
$$
 U\ge\frac{C_W^2}{\langle v,({\cal L}+w)v\rangle}
     =\frac{c C_W}{1-t y}.
$$
Separating the constant photon profile in $C_W=j(v)$ gives a second inequality,
$$
 C_W\le\sqrt{C_W/\lambda}+\sqrt{\Pi_\gamma y C_W},\qquad
 \Pi_\gamma=\sum_{a>0}\frac{|j(\varphi_a)|^2}{\lambda_a}.
$$
The two terms follow from $A_W\ge\lambda I$ and Cauchy in the gradient norm. The positive part of $1-\mathcal F^{-1/2}$ therefore costs a nonzero photon contact. In particular
$$
 \lambda\Pi_\gamma\ge
    \frac{t\rho_0}{\rho_0-1}\big(\sqrt{\mathcal F}-1\big)_+^2 .
$$
Set $x=\rho_0 t y\le \rho_0-1$. Retaining the stronger U estimate in the proof of (22) gives $\eta_Q\ge\rho_0(p_{\rm PV}-t)^2/(\rho_0-1-x)$. The additional photon contribution in the same normalization is $t\Pi_\gamma/C_W\ge\rho_0 t^2(1-\mathcal F^{-1/2})_+^2/x$. Minimizing the sum over x gives
$$
 \boxed{
 \eta_{\rm total}\ \ge\
 \frac{\rho_0}{\rho_0-1}
 \left[\,|p_{\rm PV}-s_g^2|+s_g^2(1-\mathcal F^{-1/2})_+\,\right]^2 .
 }                                                                  \tag{23}
$$
Terms with zero denominators are interpreted by their undivided inequalities. At $\rho_0=1$ finite contacts require both a vanishing shift and ${\cal F}\le1$. For the illustrative $\rho_0=1.001$, a shift of $0.04$ and ${\cal F}=1.28$ would require a residual pure electric contact above five times the charged normalization. The result uses one profile for both members of the doublet and the neutral currents. Independent current operators, different radial kinetic forms for the generators, or a failure of the determinant prescription require a new calculation.

For the two-shell example the finite-momentum problem is also explicit. Define $G_{ab}(s)=\langle\delta_a,({\cal L}-s)^{-1}\delta_b\rangle$ with positions 1 and 2 as above. The first charged pole solves $1+c_g^2 W G_{22}(s)=0$. Neutral poles which couple to the two sources solve
$$
 \det\left[
 \begin{pmatrix}1/W&0\\0&1/D\end{pmatrix}
 +\begin{pmatrix}
 (1+h^2)G_{22}(s)& hG_{21}(s)\\
 hG_{12}(s)&G_{11}(s)
 \end{pmatrix}\right]=0 .
$$
These are rank-one and rank-two resolvent updates to the differential operator, with continuation at bare poles. A kernel vector $(a,b)$ reconstructs the neutral eigenfunction by applying $({\cal L}-s)^{-1}$ to $a u\delta_2+b v_X\delta_1$ up to sign. Its squared norm is the quadratic form of the **positive** derivative of the displayed matrix, since this matrix acts on the source strengths. Use the actual reconstructed values at both shells in (8). This does not identify a static link with a vector pole.

Even this alternative has a sharp obstruction. Here $\rho_0-1=(1+h^2-c_g^2)t^2/(\kappa c_g^2 C_W)$ with t the inner fraction. The constant trial vector gives $M_W^2\le c_g^2 W$, hence
$$
 \rho_0-1\ \ge\
 \frac{1+h^2-c_g^2}{c_g^2}(1-{\cal F}^{-1})_+ .
$$
At the same direct tree substitution this requires $\rho_0\gtrsim1.15$. The freedom to split the source did reverse the sign in (21). It did not supply a small custodial correction at the required charged strength.

## 12. Can the six-form supply the missing phase?

The preceding action gives the frame a kinetic term as a field on the weak family. The five-form period in §4 suggests a more restrictive source for its phase. Here we replace that part of the action. Keeping it as a second independent phase would change the neutral spectrum. We give the positive quadratic problem explicitly because a longitudinal gauge transformation by itself cannot determine a transverse pole.

### Relative holonomy and the broken current

The family $\Sigma_p$ sweeps $K_7$ once. The integral of the seven-form flux over its five-dimensional fibres gives a curvature on the projective line, with Chern number
$$
 \frac{T_5}{2\pi}\int_{K_7}G_7=N .
$$
This is the degree in the wrapped-state quantization. It is different from the Betti period $-3$. A six-form integrated on $D_p$ with boundary needs a specified boundary trivialization. Locally its phase $\Theta=T_5\int_{D_p} C_6$ shifts by $T_5\int_{\Sigma_p}\Lambda_5$ under $C_6\mapsto C_6+d\Lambda_5$. One may equivalently use a relative pair with a boundary five-form. If an ordinary smooth closed Page curvature extended over the **entire** eight-dimensional disk bundle, Stokes would give zero total flux at its outer boundary. A source, another boundary or a modified flux equation is needed at nonzero N. Section 13 gives an actual localized source.

In a local unit frame $h_p\in p^\perp$, write the order coordinate as $e^{i\Theta}h_p^{\otimes N}$. The frame change $h_p\mapsto e^{i\beta}h_p$ sends $\Theta\mapsto\Theta-N\beta$. The invariant one-form is
$$
 d\Theta+N\gamma,\qquad \gamma=-i h_p^\dagger D h_p.
$$
At north $h_p=e_2$, so $\gamma=g_Z(Z_0+hX_\mu)/2$ in canonical components. A positive horizontal kinetic energy $v_\perp^2\|(1-h_p h_p^\dagger)D h_p\|^2/2$ gives the charged shift $\lambda=M_W^2=g^2 v_\perp^2/4$ when uniform in the radial measure. There is no second angular phase in this term. We keep S at the wall with squared-mass coefficient $d>0$. The dimensionful constants here refer to radial integrals.

### The two radial responses are related

Let $P(y)=12p(y)/r_b^2$ as in (6). In the invariant sector the regular orbit volume form $\omega_5$ is transported at fixed angles off the bolt and has unit integral over each orbit. Then
$$
 {\cal V}_6=\frac{\pi^3 r_b^6}6,\qquad
 {\rm vol}_6={\cal V}_6dy\wedge\omega_5,\qquad
 |\omega_5|^2=1/({\cal V}_6^2 P).
$$
Use the angular component of a compact form in period units
$T_5 C_6=(b+c\,dy)\wedge\omega_5$, with b a spacetime one-form. It is an effective cap channel. A common reduction with the original eleven-dimensional duality constraint, flux compensators and Chern–Simons term has not been established. In particular we do not count a second electric copy of the harmonic vector.

The positive cap action following from the ordinary squared seven-form norm in these units is
$$
 \frac{f_\Theta^2}{2}\int d^4x\int_0^1dy
 \left[|\partial_y b-d_4 c|^2+\frac{|d_4 b|^2}{P}\right],
 \qquad f_\Theta^2=(g_f^2{\cal V}_6)^{-1}.
$$
The gauge parameter $\ell$ acts by $b\mapsto b+d_4\ell,\ c\mapsto c+\partial_y\ell$. At the bolt $b,\ell=O(y)$, because y is proportional to squared proper distance and the bare angular one-form is singular. Fix the gauged wall condition $b(1)=-N\gamma$ on both polarizations, including its transformation law. The longitudinal minimum is $f_\Theta^2|d_4\Theta+N\gamma_L|^2/2$ by integrating $\partial_y b_L-d_4 c$ and applying Cauchy. The transverse coefficient must be computed separately.

At Euclidean squared momentum q the unit transverse continuation satisfies
$$
 -u''+qu/P=0,\qquad u(0)=0,\quad u(1)=1.
$$
The positive boundary response is $F(q)=u'(1)$. Put $z=u'$. Then $-\partial_y(P z')+q z=0$ with $P z'(0)=0,\ P z'(1)=q$. In the unit kinetic measure this gives the exact identity
$$
 \boxed{\quad F(q)=qG(q)=1+\sum_{a>0}\frac{r_a q}{q+\lambda_a} .\quad}  \tag{24}
$$
It uses the same Maxwell Green function measured in the photon channel. The zero-momentum kinetic coefficient of the scalar phase is $f_\Theta^2$, while its transverse response has a slope fixed by (12). The calculation also works for a general unwarped single-radius foliation in its normalized volume coordinate. It can fail for a warp factor or a relative wall kinetic operator that breaks this pairing.

### Poles and residues with the relative phase

Let $w_\parallel=N^2 f_\Theta^2g_Z^2/4$ and $B_\parallel=w_\parallel c_g^2/\lambda$. This last number is the phase stiffness relative to the horizontal inertia, in doublet units. A round local doublet on the cover gives one. An ordinary coherent spin-$N/2$ field with its canonical norm gives N since
$$
 \|D(h_p^{\otimes N})\|^2=N\|(1-h_p h_p^\dagger)D h_p\|^2+
                           N^2|h_p^\dagger D h_p|^2 .
$$
Both are additional choices of low-momentum metric. Flux quantization fixes the period and does not fix that metric. The charged and phase coefficients must be taken to zero together in any symmetry-restoring limit. At fixed cap volume a free form alone keeps $f_\Theta$ nonzero. We address that issue below.

For the bulk Maxwell fields, a uniform horizontal shift and a relative phase at the wall, the inverse responses are
$$
 \begin{aligned}
 \Gamma_W(q)&=1/G(q+\lambda),\\
 \Gamma_N(q)&=\frac q{F(q)}I+
       w_\parallel F(q)\binom{1}{h}(1\ \ h)+d\,e_Xe_X^t .
 \end{aligned}                                                       \tag{25}
$$
In particular the neutral kinetic term would be different for a purely four-dimensional wall vector. The charged poles are $\lambda_a+\lambda$, with residues $g^2r_a/2$, $r_0=1$. With $m=M_Z^2$ below the first zero of $F(-s)$, write $f=F(-m)>0$ and $v=(1,-t/h)^t$ for the neutral wall kernel. Direct substitution gives
$$
 m=w_\parallel f^2(1-t),\qquad \frac d m=\frac{1+h^2/t}{f},\qquad
 \boxed{\,1-p_\ell=B_\parallel\mathcal C f^2\,} .                   \tag{26}
$$
The last equation uses the determinant-preserving current. The first crossing has $0<t<1$. For any finite positive d there are two simple crossings below the first positive zero of $F(-s)$. On this interval $\Gamma_N(-s)$ decreases strictly as a quadratic form, starts positive definite and tends to negative infinity in both directions. Its off-diagonal entry is nonzero throughout. Both crossings have nonzero $Z_0$ component. Between that zero and the next Maxwell Neumann pole there is one more crossing. Immediately above the zero both eigenvalues start positive. At the pole only the component along $(1,h)$ goes to negative infinity. The orthogonal direction has positive singlet energy. Thus there are three massive neutral poles below the first excited radial photon. A null vector orthogonal to $(1,h)$ at a crossing would have to vanish by the first row. This establishes overlap with the weak current but gives no quantitative lower bound on the second residue.

In Euclidean conventions the wall weight is $Z_{00}=1/[v^t\Gamma_N'(-m)v]$. Put $D_m=m^2\sum_{a>0} r_a/(\lambda_a-m)^2$. Since $f+m F'(-m)=1+D_m$,
$$
 Z_{00}=\frac{f^2}{(1+t^2/h^2)(1+D_m)+(1-t)(1-f+D_m)} .              \tag{27}
$$
The lepton vertex squared on $T_3-p_\ell Q$ is $g_Z^2(1-t)^2 Z_{00}$. The extra factor from differentiating the form response is necessary. It is missed by identifying a static stiffness with a pole.

The static neutral inverse has entries $(1/w_\parallel+h^2/d,-h/d,1/d)$ in the order $11,12,22$. Thus the static coefficient of $J_3^2$ in charged units and its share from the light Z pole satisfy
$$
 \begin{aligned}
 p_{\rm PV}&=s_g^2,\qquad
 \rho_0=\frac1{B_\parallel{\cal F}}
       =\frac{\mathcal C f^2}{(1-p_\ell){\cal F}},\\
 \frac{\rho_Z}{\rho_0}
 &=\frac{1-t}{(1+t^2/h^2)(1+D_m)+(1-t)(1-f+D_m)}<1 .
 \end{aligned}                                                       \tag{28}
$$
This is a test of the phase coupling with its full kinetic normalization. It is independent of the quantization proposal for $B_\parallel$.

In fact ${\cal F}=F(\lambda)$. If $\mathcal F>1$, positivity gives
$$
 1-f=\sum_{a>0}\frac{r_a m}{\lambda_a-m}
          \ \ge\ \frac{{\cal F}-1}{\mathcal C}.
$$
With the direct inputs in §10 the resulting $\rho_0$ is at most about 0.32. The required neutral strength cannot be recovered by choosing a different $B_\parallel$. The measured charged strength and the light-pole angle already constrain that choice. For a general charged shift with the same neutral wall problem the weaker $f\le1$ still gives $\rho_0\le\mathcal C/[(1-p_\ell){\cal F}]$. These comparisons concern the stipulated tree matching and the same current. They do not bound radiative corrections in an unknown microscopic completion.

### Which phase inertia would the Calabi metric require?

One can get a stronger diagnostic without a tower calculation. Put $s_c=4^{1/3}$, $x=(1+3y)^{1/3}$, $M=s_c-1/4$ and
$$
 A_j=\sum_{i>0} r_i/\rho_i^{j+1},\qquad \rho_i=r_b^2\lambda_i/12 .
$$
Equations (12)–(13) give $A_0=1/4,\ A_1=(4s_c^2-1)/5-M^2$, and $\rho_1\ge1/\sqrt{2A_1}>4.28$. Applying one inverse to the dimensionless mean-zero solution $x-M$ and integrating the flux gives
$$
 A_2=\int_1^{s_c}\frac{3}{x^3-1}
       \left[\frac{x^4-1}{4}-M\frac{x^3-1}{3}\right]^2dx .
$$
For $v=s_c-x$, the bracket is $-yvD(x)$ with
$D(x)=\tfrac34[1-(s_c+x+1)/((s_c^2+s_c+1)(x^2+x+1))]$ increasing. Put $I=\int_1^{s_c} yv^2dx$ and $\langle f\rangle=\int_1^{s_c} f x^2dx$. Testing the integrated flux with $v^2$ and applying Cauchy, then using monotonicity for the upper estimate, gives
$$
 \frac{(\langle v^3\rangle-\langle v^2\rangle/4)^2}{4I}
       \le A_2\le D(s_c)^2 I .
$$
The remaining integrals are polynomials, giving $0.02723<A_1<0.02724$ and $0.00450<A_2<0.00498$.

For $\tau=r_b^2\lambda/12$, Jensen with the positive weights $r_i/\rho_i$ and $r_i/\rho_i^2$ gives
$$
 \frac{\tau A_0}{1+\tau A_1/A_0}\le {\cal F}-1
 \le \tau A_0-\frac{\tau^2 A_1}{1+\tau A_2/A_1}.
$$
For $z=\tau/\mathcal C<4.28$, write $f=1-zH_*$. Jensen and the geometric-series remainder then give
$$
 A_0+\frac{z A_1}{1-z A_2/A_1}
       \le H_*\le A_0+z A_1+\frac{z^2 A_2}{1-z/4.28}.
$$
At the central tree substitution $\mathcal C=\mathcal C_*,\ p_\ell=0.23153,\ \alpha^{-1}=137.036,\ G_F=1.16638\times10^{-5}\,{\rm GeV}^{-2},\ M_Z=91.154\,{\rm GeV}$, one obtains ${\cal F}=1.28129$ to five decimal places. The first pair of bounds evaluated at the endpoints gives $1.265<\tau<1.287$. The second gives
$4.02<B_\parallel<4.50$ by (26). This excludes an exact integer static matching $B_\parallel=N$ for these central substitutions. It gives no confidence interval or protection against changes in the charged source, threshold corrections or the angular kinetic form. The larger discrepancy in (28) persists even at a noninteger stiffness.

### Restoring the weak symmetry along one ray

There is a positive way to turn off the order parameter while keeping the cap fixed. In place of the rigid identification above use a homogeneous doublet of modulus v, with an auxiliary phase connection a on the wall. Couple its phase to a with unit charge, and the cap phase to a with opposite charge N. With local homogeneous coordinate phase $\lambda_p$ the only invariant angular coordinate is $\Theta+N\lambda_p$. At quadratic order the transverse phase terms are
$$
 \frac12 v^2|\gamma-a|^2+
 \frac12 N^2 f_\Theta^2 F(q)|a|^2 .
$$
Eliminating a gives the coefficient $v^2/[1+v^2/(N^2 f_\Theta^2 F(q))]$ on $|\gamma|^2$. The horizontal coefficient stays $v^2$. The longitudinal equation uses $F(0)=1$ and retains the derivative of the invariant angular coordinate. The extra connection introduces no independent bare Maxwell term. This construction removes the extra scalar phase and has the round doublet limit at small v. All charged and neutral weak mass terms vanish on the same ray. Its zero-momentum phase stiffness is smaller than the horizontal one. It therefore fails to give the large phase stiffness required by the direct test of (26). The rigid form identification and this series of two positive terms specify different boundary dynamics.


## 13. A membrane geometry in which the electric charge can be followed

This section distinguishes the four-dimensional matching model from an eleven-dimensional calculation which can actually be made. We keep the metric and angular charge conventions of §§2–4. The membrane solution has **three** worldvolume coordinates. Its radial coordinate joins them only in the four-dimensional AdS throat. Its indicial exponents cannot be interpreted as measured four-dimensional particle masses.

### Two patches, two photon windings

The [Martelli–Sparks quotient, eq. (6.16)](https://arxiv.org/pdf/0808.0912#page=24) uses weights $(2,2,2,-3,-3)$ on $(A,V)$. In the negative Fayet–Iliopoulos chamber V is nonzero. On the chart $V_2\ne0$ choose a complexified gauge with $V_2=1$. The coordinates are
$$
 z=A V_2^{2/3}\quad\bmod\mu_3,\qquad w=V_1/V_2 .
$$
The remaining cube root acts on the three z coordinates and fixes w. On the other chart, $z_N=w^{2/3}z$ modulo the same quotient and $w_N=1/w$. Cubics of z therefore acquire the weak-line transition $w^2$. Resolving the $\mathbb C^3/\mathbb Z_3$ fibre over a weak point gives ${\cal O}(-3)$ over the colour plane. The transition gives the extra ${\cal O}(-2)$ in the family.

At the south point the direction $V_2$ is nonzero, while the divisor **defined by** $V_2=0$ is at the north point. Under (3), the charges of $(z_1,z_2,z_3,w)$ are $(1/3,1/3,1/3,1)$. The geometric photon is primitive K on the south fibre and $3K$ on the north fibre by the transition. The wrapped-state charges are N and zero respectively. There is no contradiction between a neutral frame at the south point and a neutral wrapped divisor at the north point.

### When the six-dimensional metric comes from the same resolution

The [Cvetič–Gibbons–Lü–Pope metric, §§5.2 and 6.2](https://arxiv.org/pdf/hep-th/0012011v2#page=42) provides a useful check on (1). In the notation with $\operatorname{Ric}(g_i)=8g_i$ on the two base factors let
$$
 ds_8^2=\frac{du^2}{4F_8}+F_8\eta^2+u g_1+(u+t)g_2,\qquad
 D_8=u^2(u+t),\qquad (F_8D_8)'=4D_8 .
$$
Choose $F_8(s)=0$, $s,t>0$. The equation follows by closure of the constant-norm holomorphic volume form. Integration gives $F_8 D_8=u^4-s^4+(4t/3)(u^3-s^3)$. The fixed weak-point divisor has the metric of §2 with $r^2=3u/4,\ r_b^2=3s/4$ and
$$
 U_6=\frac{3(u^4-s^4)+4t(u^3-s^3)}{4u^3(u+t)} .
$$
It approaches the Calabi profile for $t\gg u$. At finite t its induced metric is generally Kähler with nonzero Ricci curvature. Matching $U_6=3/4$ now requires $u^3/s^3=4+3s/t$. Thus the number four in (1) is a controlled limit of an induced-metric comparison. At finite resolution the contact in (12) also depends on the ratio $s/t$. Retaining it is necessary when the weak sphere is comparable to the colour bolt.

### A charge lift in the sourced solution

For $s=0,t>0$ the weak projective line remains and its transverse space has the orbifold singularity above. Place N membranes at its south point. Use the electric ansatz
$$
 ds_{11}^2=H^{-2/3}ds_{1,2}^2+H^{1/3}ds_8^2,\qquad
 G_{4,0}={\rm vol}_{1,2}\wedge dH^{-1}.
$$
Here H is a positive decaying harmonic Green function with a point source. It is unrelated to the order parameter of §5. In the south coordinates $y=|w|^2/(1+|w|^2)$, $\phi=\arg w$, let
$P_8=u^3(u+4t/3)$, $\eta=\eta_0+y\,d\phi/2$, $W_4=J_1^2/2$. The exact homogeneous equation off the source is
$$
 \partial_u(P_8 H_u)+2u^2\partial_y[y(1-y)H_y]=0 .
$$
The point-source separation uses all weak harmonics. In the sign convention for positive wrapped moments, ${\cal G}_7=-*_8 dH=\eta_0\wedge W_4\wedge dS_H\wedge d\phi$, where
$$
 (S_H)_y=-P_8 H_u/2,\qquad
 (S_H)_u=u^2 y(1-y)H_y,\qquad S_H(u,1)=0 .
$$
The flux fixes $S_s=S_H(u,0)=-N/(T_5{\rm Vol}(\Sigma_p))$ at every u in unit-link conventions. For $a=(1-y)[u/(u+ty)]^3$ the five-form
$$
 \sigma_Q=-S_H\eta_0\wedge W_4+
       \frac{S_H}4 W_4\wedge d\phi
       -\frac{S_s}{16}d(a\,\eta_0\wedge J_1\wedge d\phi)
$$
satisfies $d\sigma_Q=\iota_Q{\cal G}_7$. The last term cancels the otherwise singular angular term at the south axis. At north use $\eta_1=\eta_0+d\phi/2$ with both $S_H,a$ vanishing there. At the orbifold bolt away from the pole they vanish as $u^3$, sufficient to cancel the angular denominators on the covering chart. The two fixed-point periods are exactly N and zero. The north filling misses the source. The south filling has an inner charged end.

This constructs a global electric flux lift at the level of real differential forms on the punctured solution. Another combination $R+C/9$ still extends. A specific breaking mechanism remains necessary. The local tangent link at the source is $S^7/\mu_3$ with a fixed circle. An ordinary local harmonic two-form count omitting its singular sector cannot determine the full number of gauge fields.

### A deformation selected by the surviving charge

There is a specific reason to examine a weak quadrupole. On the south chart the dressed determinant $S/V_2^4$ has weights $(-1,1)$ under the two rotations $K=\tfrac13\sum_i\partial_{\arg z_i}$ and $\partial_\phi$. It is neutral under their sum Q. A local four-form with these weights is $d\bar z_1\wedge d\bar z_2\wedge d\bar z_3\wedge dw$. Its real and imaginary parts have the single-mass orientation of [Bena, eqs. (13)–(18)](https://arxiv.org/pdf/hep-th/0004142#page=5). The same Q is the R direction on the [Corrado–Pilch–Warner solution](https://arxiv.org/pdf/hep-th/0107220#page=24) in the normalization of [Gabella et al., eq. (4.39)](https://arxiv.org/pdf/1207.3082#page=35). The central colour quotient preserves the cubic flux tensor. The localized degrees of freedom at the fixed circle and the interpolation into that critical point remain to be established.

For a global representative let $\Omega_4$ be the parallel holomorphic four-form of the resolved transverse space. Its K weight is one. Acting on $\bar\Omega_4$ with the gradient of a fibre-independent scalar of weak magnetic weight two is the lowest such colour-invariant scalar construction neutral under $T_3+2K$. Equivalently a polarized source $S(H_{\rm weak}^\dagger)^{\odot4}$ has $C=0,\ R=-2,\ T_3=2$ for the lower doublet expectation. It supplies the same direction without division by a vanishing field. The independent Abelian combination above acts on this polarization. Condensation would preserve Q and break that continuous symmetry.

Take
$$
 f_2=g(u)\frac{w^2}{(1+|w|^2)^2},\qquad
 (P_8g')'=12 u^2 g,\qquad
 {\cal T}=d\iota_{\nabla^{0,1} f_2}\bar\Omega_4 .
$$
For $g(0)=1$ regular at the bolt the leading tensor at the source has the indicated local four-form polarization. The $(0,4)$ part vanishes by harmonicity. Contracting the $(1,3)$ part with the Kähler form antisymmetrizes the symmetric holomorphic Hessian and gives zero. The seed is closed, primitive and anti-self-dual. This primitivity statement applies to the seed. The completed physical four-form can have nonprimitive self-dual components.

At the outer end, $g\sim u^p$ obeys $p(p+3)=12$. In the natural fibre norm of the canonical line, $|z_{\rm fib}|^2\propto u^3(u+4t/3)$ on this partial resolution, from $d\log|z_{\rm fib}|=2du/F_8$. The two formal indicial slopes with respect to the **squared** fibre norm therefore satisfy
$$
 \boxed{\quad x=p/4,\qquad x^2+\tfrac34x-\tfrac34=0,\qquad
 x_\pm=\frac{-3\pm\sqrt{57}}8 .\quad}                                 \tag{29}
$$
The regular solution has the positive limiting slope. The second exponent describes the other asymptotic branch. The factor four is fixed once the squared canonical-line norm is chosen. Using proper cone radius gives exponents $2p$. This is a geometric occurrence of the first polynomial in the de Vries comparison, selected by charge and the lowest angular weight. The underlying representation was already present in [Fabbri et al., eqs. (3.21)–(3.22) and Table 3](https://arxiv.org/pdf/hep-th/9903036#page=18). Neither an identification of this logarithmic slope with a W mass nor a second equation producing $\sqrt3-1$ follows. The weak harmonic has isospin two.

At first order a transverse flux perturbation satisfies $dF_4=0$ and $d[H^{-1}(F_4-*_8F_4)]=0$. Taking the bracket to be ${\cal T}$ yields a growing ultraviolet source. The physical norm has a lower contribution proportional to $r^{\sqrt{57}-7}$ in the outer cone, with $r\sim\sqrt u$. The corresponding three-dimensional operator has dimension $(\sqrt{57}-1)/2>3$. A source-free small perturbation of the asymptotic vacuum is therefore inadequate on this branch. A local alternative replaces the bracket by $\chi(H){\cal T}$, with $\chi$ one near the source and zero near infinity. Its polarization current is $d\chi\wedge{\cal T}$, exact and supported in the transition region. The [membrane calculation](https://github.com/arivero/conneskk/blob/f9a1a1246ce8af0424f4cfe08ab0b0f44fd39432/results/131_weak_divisors_and_localized_membrane_flux.md) constructs a closed linear flux with that source and finite weighted exterior energy. The source coefficient and the dynamics that could produce the wall are still inputs. Linearization also fails deep in the localized throat.

This separates a charge-preserving deformation of an eleven-dimensional solution from a four-dimensional gauge boson mass calculation. In particular a level of a three-dimensional conformal multiplet is not a pole measured by (8).

### Scalar exponents at every circle charge

The scalar calculation can be completed for all Fourier modes of the same asymptotic cone. Use $q\in\mathbb Z$ for momentum around the primitive circle of §2. The horizontal field then lives in a line of bidegree $(3q,2q)$ up to orientation. On a unit Fubini–Study $\mathbb{CP}^d$, lift a charged scalar of degree $n$ to a harmonic polynomial of bidegree $(k+|n|,k)$ on the sphere, interchanging the degrees for the opposite charge. The sphere eigenvalue is $(2k+|n|)(2k+|n|+2d)$. Subtract the Hopf derivative $n^2$ to obtain $4k(k+d+|n|)+2d|n|$. Horizontal and vertical terms of the seven-link now give

$$
 \lambda=\frac{\Delta_{7,\rm scalar}}4
 =4q^2+6|q|+\frac43 k(k+2+3|q|)
         +2\ell(\ell+1+2|q|),\qquad k,\ell\ge0 .
$$

Indeed the two Fubini–Study factors have inverse metric weights $4/3$ and 2, the primitive vertical contribution is $16q^2$, and the radial exponent in $u$ is half the exponent in proper radius. This gives $p(p+3)=\lambda$. Nonzero $q$ starts at 10. For $q=0$, $(k,\ell)=(0,2)$ gives 12 as in (29). The quadratic for $x=p/m$ is $x^2+3x/m-\lambda/m^2=0$. The fixed convention $m=4$ already fixes the linear coefficient. Even allowing a different positive $m$, equal coefficients in magnitude require $m=\lambda/3$ and $J=9/\lambda$ for $\lambda>0$. Every $3\lambda$ above is integral, whereas $J=2$ would require $\lambda=9/2$. This answers the scalar question in [issue 21](https://github.com/arivero/physres5/issues/21). Tensor operators, radial gauge poles and [the lens construction](../manuscript/sections/F_lens_poles.tex) use different eigenvalue problems.

## 14. Which inputs disappeared?

The isometry and harmonic terms, the determinant charge and the extremal-state selection fix $g_Y/g$ and $g/g_3$ at the assumed matching point. The overall scale of the kinetic coefficients, a doublet order parameter and the mechanism for removing the additional Abelian vector remain necessary. The latter has a measurable cost in the orthogonal pole or its tower. The reduction in independent **Standard Model coupling ratios** must be distinguished from the number of parameters in the enlarged theory.

* With the literal Freund–Rubin normalization, flux and the gravitational scale determine k and the metric scale in (1). The assumed particle regime is then especially problematic. With an independent overall scale, the electric charge fixes k. If the radius is also free, (12) determines it from the photon contact and predicts the slope.
* In the uniform doublet branch, $G_F$ then fixes the charged pole by (9). For a bulk or wall singlet one neutral pole fixes the singlet coefficient when a positive solution exists. No extra $J_W,J_Z$ or charged-to-neutral kinetic ratio has been fitted. The further neutral pole, residues, Higgs coupling or contact tests can fail. The models with a freely adjustable radius have paid for an extra measurement.
* Equations (2), (5) and the radial match (7) are hypotheses. The projection of visible matter in §9 is a second, explicitly distinguished hypothesis. A continuous weight in the last step, independently chosen wall terms or two unrelated gauge copies would reintroduce parameters. The charge argument alone cannot set the coefficients of such terms.

The relative phase calculation in §12 fixes an entire function of momentum from the photon Green function. One still needs a dynamical phase stiffness or its calibration. Once the charged strength, the pole ratio and the lepton angle are given, (26) consumes that freedom and the singlet coefficient. The neutral residue and the static weak strength are independent predictions. A choice of the phase coupling alone cannot repair both.

### An alternative for the extra Abelian field

At the south point the wrapped state has the opposite $T_3$. A pure Betti generator $Y'=C/6$ gives that state hypercharge $-N/2$, with $Q'$ projecting to the primitive $-K$. Taking the conjugate weak endpoint and $S'=\det(A^*\oplus V^*)$ would instead break the R direction. The two-source metric on the original Freund–Rubin background then gives $s_g^2=40/121$. This is a different branch with different charge assignments. A nontrivial flux vacuum is needed before treating a change of background as a gauge-mass mechanism. In particular the Pope–Warner alternative on this link has a definite difficulty. [Pilch and Yoo, eqs. (4.28)–(4.31)](https://arxiv.org/pdf/1305.0295#page=27) find a colour octet with $m^2 L_{\rm AdS}^2=9-3\sqrt{17}<-9/4$. A singlet-only treatment would miss this instability. This is a separate solution and does not invalidate the original Freund–Rubin normalization.

### Relation to the five research programmes

| Project | Input from the existing result and its limit here |
|---|---|
| [PhysRes5](https://github.com/arivero/physres5/blob/52949172940912dd918dea1984be8809b44f817a/notes/electroweak_chain_sources.md) | The photon can select equal hopping with growth assumptions. Equation (15) tests the two actual shifts once the weak charge and kinetic form are given. [Appendix D](https://github.com/arivero/physres5/blob/52949172940912dd918dea1984be8809b44f817a/manuscript/sections/D_theorem_targets.tex#L641-L811) requires the charged and neutral currents in the same action. |
| [ConnesKK](https://github.com/arivero/conneskk/blob/cfe1aff983af6d22b5e71cb74c6cc5f0936e1a39/lemmas/39_branes_hypercharge_and_the_84.md#L11-L50) | The weak M5 cycle and Betti option predate this note. The [circle quotient](https://github.com/arivero/conneskk/blob/cfe1aff983af6d22b5e71cb74c6cc5f0936e1a39/lemmas/32_witten_spaces_hypercharge_quotient.md#L13-L52) loses a generator. Here the weak family, its phase and the harmonic term are all kept. |
| [DualSM](https://github.com/arivero/dualsm/blob/c3f800a8cbea2f3b3896d4faee4086ba53a6d60a/papers/WEAK-BANDS.md#L27-L45) | Identical electric charges admit different weak ladders and kinetic terms. A [charged exotic](https://github.com/arivero/dualsm/blob/c3f800a8cbea2f3b3896d4faee4086ba53a6d60a/papers/COMPOSITE-SUPERCHARGE.md#L119-L150) with a Higgs-dependent mass need not behave like a vectorlike singlet. The separate $SO(32)$ hypothesis cannot determine the weak lift by counting generations. |
| [PhysRes2](https://github.com/arivero/physres2/blob/bddbb10a979b72b9453a7d5f343b90932672a25f/paper_koide.tex#L1323-L1403) | An on-shell angle and the W mass inferred from the same Z input are one comparison. The [weak-current test](https://github.com/arivero/physres2/blob/bddbb10a979b72b9453a7d5f343b90932672a25f/results/chiral-pairs/README.md#L160-L176) motivates a separate residue or low-energy parity measurement. |
| [QCDString](https://github.com/arivero/qcdstring/blob/e44416c6c68c12f1833d8d7184c11d8eb93082a9/ideas/geometric-gluon.md#4-a-wilson-source-with-the-same-charge-and-another-pole) | A common light charge can coexist with different heavy-pole overlaps. Here (1) fixes the induced squashing and (13) gives the radial wall overlaps. [Relative flux](https://github.com/arivero/qcdstring/blob/e44416c6c68c12f1833d8d7184c11d8eb93082a9/outputs/2025-where-the-flux-lives/paper.md#L62-L66) also warns that the link fibre class can unwind in the full seven-manifold. |

The remaining question is which charged fields and which kinetic terms are generated when the divisor and its determinant sector are dynamical. In particular the mixed K3 charge in §4 is heavy in the fluxless probe approximation. A new light channel, a microscopic change of the kinetic tensor, or a controlled matching calculation would have to move the current and pole tests together. The present construction does not explain the measured de Vries coincidence.

### Two physical continuations

The [coupled transverse calculation](https://github.com/arivero/conneskk/blob/13a635eeaeaf8aaffc5c10bd1d05df90e883e3c9/results/132_transverse_currents_on_the_localized_membrane_resolution.md) fixes the orbit and phase coefficients on the sourced membrane geometry. In the conventions of its (17) their ratio $N^2 f_\Theta^2/v_\perp^2=3/2$. The charged kinetic response has a logarithmic correction. Two neutral currents still reach the infrared throat. These are three-dimensional currents.

The [elliptic working note](elliptic-weak-transition.md) constructs a four-dimensional alternative. The divisor with normal bundle $\mathcal O(-3,-2)$ belongs to the colour fibre. A weak seven-brane recombines with a residual brane. Equations (7), (10) and (11) follow the electromagnetic generator, the two open strings and the compact flux. Equations (12)–(15) give the physical tree poles including the massive diagonal vector. This construction changes the gauge reduction and does not inherit the value $8/29$ from §3 here.
