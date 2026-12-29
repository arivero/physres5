# Electroweak breaking on an elliptic fourfold with a local $\mathbb P^2\times\mathbb P^1$ divisor

Working note · 29 December 2026. A proposed four-dimensional construction. The geometric transition, the leading current relation and the assumptions needed for a particle interpretation are separated below.

## 1. Starting theory and physical question

In the Standard Model the kinetic terms specify three independent gauge couplings. A neutral doublet expectation leaves $Q=T_3+Y$ unbroken. At tree level $e^{-2}=g^{-2}+g_Y^{-2}$ and $M_W^2/M_Z^2=1-e^2/g^2$. The group alone does not determine the angle. A physical prediction requires a way to normalize the currents before the masses are compared.

In F-theory on an elliptic Calabi–Yau fourfold, singular fibres over divisors of a complex threefold supply non-Abelian gauge fields. An independent rational section can supply an Abelian field. In the M-theory resolution these vectors come from the three-form on divisor classes. Their classical two-derivative kinetic forms depend on intersections, with the Abelian normalization fixed by the height of the section. The ordinary four-dimensional limit shrinks the elliptic fibre. We use the [known $F_{11}$ model, eqs. (3.142)–(3.150) and Table 20](https://arxiv.org/pdf/1408.4808#page=68) and the [gauge normalization of Cvetič et al., eq. (12) and note 4](https://arxiv.org/pdf/1903.00009#page=4). The construction below specializes its divisor classes and varies its singularities. The charged scalar is an electroweak doublet. The link alone gives no such identification.

**Geometric assumptions.** Compactify $K_6=\operatorname{Tot}\mathcal O_{\mathbb P^2}(-3)$ by a section at infinity. Put colour on the zero section $Z$. Choose the weak divisor $W$ so that $W+Z$ is anticanonical. These are geometric hypotheses. They make both gauge divisors meet a general ruling once, and their intersection is an elliptic curve. The split removes a gauge coupling from the leading prediction. The electromagnetic height will give
$$
 \boxed{\quad \frac1{e^2}=\frac4{g^2}+\frac8{3g_3^2}.\quad}        \tag{1}
$$
Neither the de Vries target nor either measured vector mass enters the choice of a continuous parameter. The choice of divisors matters. The local link does not fix (1).

We give an explicit deformation which preserves colour and the electromagnetic section. It passes a compact flux quantization and tadpole test. In a weak-coupling limit we realize the deformation with a pair of conjugate open strings on D7-branes. Their product specifies both the recombination and the quantized flux. The construction uses the established idea of electroweak recombination, illustrated for toroidal D6-branes by [Cremades, Ibáñez and Marchesano](https://arxiv.org/abs/hep-th/0203160). The same product appears in the residue of a meromorphic two-form on the weak surface. Section 9 calculates the charged pole, photon and two massive neutral poles from a four-dimensional action and gives a relation between the two neutral masses independent of the overall axion norm. The doublet metric and the size of the condensate remain to be determined. This example has zero net chiral index in the fluxless starting phase. It is not a vacuum with the observed fermion spectrum.

### Local geometry and the two physical reductions

The [weak-divisor calculation](weak-divisor.md) uses the circle of $\mathcal O(-3,-2)$ over $\mathbb P^2\times\mathbb P^1$. The [localized membrane calculation](https://github.com/arivero/conneskk/blob/13a635eeaeaf8aaffc5c10bd1d05df90e883e3c9/results/132_transverse_currents_on_the_localized_membrane_resolution.md) treats the corresponding noncompact resolution in an eleven-dimensional throat. Its boundary has three dimensions. In that problem two neutral currents have independent infrared response proportional to $|p|$, and a weak rotation has a logarithmic correction of order $p^2\log(p_0/|p|)$ to a nonzero stiffness. The relative phase and orbit stiffnesses there give $3/2$ in the local phase convention. These data describe a different external spacetime and kinetic operator.

Here the same negative normal bundle occurs inside an elliptic fourfold. The projective line belongs to the identity component of a **colour** fibre. The weak gauge field comes from a second seven-brane. This changes the origin of the generators and removes the need to identify the current of a three-dimensional boundary theory with a four-dimensional particle. There is no assumption of a duality between the two descriptions. The $SO(32)$ flavour proposal is independent of this construction.

## 2. A compact base and a deformation with a marked section

Let $B=\mathbb P(\mathcal O\oplus\mathcal O(-3))$ over $\mathbb P^2$, with $h$ the pullback of a line, $Z$ the negative section and $T$ the section at infinity. Use divisor classes additively. Then
$$
 T=Z+3h,\quad TZ=0,\quad Th^2=1,\quad T^3=Z^3=9,
 \qquad L=-K_B=2T,\quad W=L-Z=T+3h .
$$
In particular $B\setminus T=K_6$, with the lens link $K_5=S^5/\mu_3$ about $Z$. The class $W$ is generated by its sections. A general member is the closure of the graph of the ratio of a cubic and a sextic on the plane. Thus $W$ is the plane blown up at their 18 transverse intersections. Its intersection with $Z$ is a smooth cubic. Equivalently, on this base the two requirements of ruling degree one for $W$ and $W|_Z=-K_Z$ determine $W$.

We place the persistent colour stack on $Z$ because $L|_Z$ is trivial. A discriminant section of $12L$ restricting to zero at even one point of $Z$ vanishes along it. A model placing the weak stack there and keeping an intersecting colour divisor cannot smooth the discriminant completely off $Z$. The present assignment allows the weak divisor to disappear while the fibre over $Z$ persists.

In $F_{11}$ notation set $\mathcal S_7=0,\ \mathcal S_9=Z$. Use
$$
 \begin{array}{c|rrrrrr}
 \text{section}&a=s_6&b=s_5&c=s_2&d=s_1&z=s_9&w=s_3\\ \hline
 \text{class}&L&2L&R=2L-Z&3L-Z&Z&W
 \end{array}
$$
and take $a,b$ nonzero on $Z$, where they are constants. The blowdown cubic in the affine chart with first homogeneous coordinate one is
$$
 d+c\,v+w v^2+b\,r+a v r+z v r^2=0 .
$$
Multiply by $v$ and set $x=-zwv,\ y=-z^2wvr$. The resulting Tate model has the rational point $P=(0,0)$ and the zero section $O$ at infinity. Take two independent sections $u_+,u_-$ of $R$ and deform the cubic in Tate coordinates by
$$
 y^2+a x y-z w b y
    =x^3-zc x^2+z^2(wd+\epsilon u_+u_-)x .                         \tag{2}
$$
The deformation has the required class $4L-2Z=2R$ inside the parentheses. It keeps $a_6=0$ and $P$. The coordinate change establishes the generic elliptic curve for $\epsilon=0$. Singular fibres require the resolution below. See [Weigand, §7.3](https://arxiv.org/abs/1806.01854) for the section of a restricted Tate model.

At $\epsilon=0$ there is a split $I_3$ along $Z$ and an $I_2$ along $W$. At nonzero small generic $\epsilon$, only the colour factor remains in codimension one. For example $b_2=a^2-4zc$, and on $Z$ the leading discriminant has order three with nonzero generic coefficient and split tangent lines. At $w=0$ and $z\ne0$ the two Tate coefficients $a_3,a_4$ lose their common factor. The old surface no longer carries a generic double zero of the discriminant. Section 6 checks the generic fibre types and Abelian rank independently.

## 3. A common partial resolution and the seven-dimensional link

Start in the plane bundle with homogeneous coordinates $[x:y:h_0]$ of classes $U+2L,U+3L,U$. Its cubic has class $3U+6L$. Use three blowups of the ambient fivefold. Denote the total transforms of their exceptional classes by $A,B_1,C_1$.
$$
 \begin{array}{c|c|l}
 &\text{centre}&\text{substitution}\\ \hline
 A&(x,y)&x=e X,\quad y=eY_0\\
 B_1&(e,Y_0,z)&e=fE,\quad Y_0=fY,\quad z=fZ'\\
 C_1&(E,Z')&E=l e',\quad Z'=l z'
 \end{array}
$$
Write
$$
 D=[e']=A-B_1-C_1,\quad F=[z']=Z-B_1-C_1,\quad X_c=[X]=U+2L-A .
$$
Here $D$ is a divisor class in the ambient space. The doublet curve will be denoted by $\mathcal D$. The multiplicities of (2) along the centres are $1,2,1$, equal to the respective codimensions minus one. Its proper transform is anticanonical of class $\mathscr P=3U+6L-A-2B_1-C_1$. On $h_0=1$ the equation becomes
$$
 \begin{aligned}
 e' A_1-z'[w B_2+\epsilon l z' X u_+u_-]&=0,\\
 A_1&=fY^2+aXY+l z' c X^2-l e'X^3,\\
 B_2&=bY+l z'dX .
 \end{aligned}                                                    \tag{3}
$$
In particular $[X:fY]$, $[l e':Y:l z']$ and $[e':z']$ are each nonzero projective tuples. The first and last are also useful at the intersections of the exceptional divisors.

**The local divisor.** The affine Dynkin component $D_0=\{z'=0\}$ over $Z$ has $e',X,Y$ all nonzero in this chart by (3). Set them to one. Then $l=f+a$. The parameter $\xi=y/x=f$ normalizes the nodal cubic by $x=\xi(\xi+a),\ y=\xi^2(\xi+a)$. Its inverse coordinate at $O$ is $x/y$. As $\xi$ takes values in $L|_Z$, the component is globally $Z\times\mathbb P^1$. The other two components meet it along $\xi=0,-a$. The divisor persists for every $\epsilon$ and misses the last small-resolution centre used below.

Adjunction in the smooth neighbourhood of $D_0$ gives
$$
 N_{D_0}=K_{D_0}=\mathcal O_{\mathbb P^2\times\mathbb P^1}(-3,-2).
$$
A tubular boundary of $D_0$ therefore has the circle bundle $K_7=M^{1,1,1}$. On the zero section $O\cap D_0=Z$ and the induced boundary in $O$ is $K_5$. The open base in the section is precisely $K_6$. The circle classes on the two factors have magnitudes three and two. All three spaces occur in a single compact model on both sides of the transition. The link assertion uses a smooth tubular neighbourhood and makes no assumption that the local metric is Einstein or that an entire noncompact cone embeds isometrically.

**Transverse singularity.** At $\epsilon=0$ the remaining singularities are on $e'=w=A_1=B_2=0$. In this locus $z'\ne0$. At $X=0$, $A_1=fY^2\ne0$. At $l=0$, $B_2=bY\ne0$ since $b$ is nonzero on $Z$. Thus $X=Z'=1$ is a valid chart about the curve, with $f=z$. There the equation is exactly
$$
 E(zY^2+aY+c-E)-w(bY+d)=\epsilon u_+u_- .                           \tag{4}
$$
The curve $\Gamma$ lies in $W$ with the extra coordinate $Y$ satisfying $zY^2+aY+c=bY+d=0$. We prove its smoothness in §4. The four factors on the left of (4) are then independent transverse coordinates. Blowing up $(e',w)$ at $\epsilon=0$ induces a small resolution of this conifold family. The fourth ambient blowup is crepant and is an isomorphism on the smooth Cartier part of the centre in the fourfold.

Outside $e'=w=0$ smoothness for general coefficients follows by varying their values. If $e'\ne0$ and $XY\ne0$, vary $a$. If $Y=0$ then $l X z'\ne0$ on this locus and one can vary $c$. If $X=0$ then $fY\ne0$ and (3) at $\epsilon=0$ forces $z'w\ne0$, so one can vary $b$. For $e'=0$, $w\ne0$, vary $b$ or $d$. These independent evaluations give generic smoothness of the hypersurface on the indicated open sets. At infinity the derivative with respect to $h_0$ is nonzero. On $e'=w=0$ the only failures of transversality are exactly those in (4). The small deformation is smooth away from this curve by compactness, and its local smoothing test is given next.

## 4. The doublet curve, its normalization and a simple smoothing

Write $m=T|_W,\ f_0=h|_W$. From the base ring,
$$
 m^2=18,\quad mf_0=6,\quad f_0^2=1,\quad
 K_W=-Z|_W=-m+3f_0.
$$
The colourless doublet locus of the starting model has $|Y_{\rm hyp}|=1/2$. Eliminating the extra coordinate in (4) gives its equation
$$
 \mathcal D=\{F_{\mathcal D}=cb^2-abd+zd^2=0\}\subset W,\qquad
 [\mathcal D]=11m+3f_0 .
$$
Here $Y_{\rm hyp}$ is hypercharge, distinct from the resolution coordinate $Y$. This is the doublet polynomial of [Table 20 of Klevers et al.](https://arxiv.org/pdf/1408.4808#page=70). The plane of fibre coordinates resolves the branches at $b=d=0$. There are $(4m)(5m+3f_0)=432$ such points. They miss $Z$ and for general coefficients $a^2-4zc$ is nonzero at them. Thus each is an ordinary node with two distinct ratios $d/b$. Away from the nodes varying $c$ suffices for generic smoothness since $b$ cannot vanish there. The coordinate $Y=-d/b$ in (4) separates the two branches. Consequently $\Gamma$ is the normalization, with map $\nu:\Gamma\to W$.

One can also see connectedness by blowing up these points on $W$. Holding $b,d$ fixed, the linear system generated by $cb^2,abd,zd^2$ has no remaining basepoints after subtracting twice the exceptional curves. At $b=0$ away from a node use $zd^2$. At a node the values of $c,a$ and the nonzero value of $z$ supply the three binary quadratic terms on the exceptional curve. The moving class has square $2583-4\cdot432=855>0$, so the system has two-dimensional image. Bertini applies to a general linear combination. The coefficient of $zd^2$ can be set to one by rescaling. With $\mathcal D^2=2583$ and $\mathcal D K_W=-9$, adjunction then gives
$$
 p_a(\mathcal D)=1288,\qquad g(\Gamma)=856 .
$$

The divisor of $\nu^*b$ is exactly the conductor, with one simple zero at each preimage of a node. Subtracting these points in adjunction gives
$$
 K_\Gamma=\nu^*(K_W+\mathcal D-[b])=\nu^*(2R),\qquad
 \deg(\nu^*R)=855 .                                                \tag{5}
$$
One can read the same square root in the transverse equations. On $\Gamma$ the coordinates $h_0,X,z',l$ are all units. Thus $U=X_c=F=C_1=0$ on this curve, $A=2L$ and $B_1=Z$. The four factors $(e',A_1,w,z' B_2)$ in (3) have classes $(R,R,W,2R-W)$. This explains the choice of factors in (2). The system $|R|$ is basepoint free. Two general sections have simple disjoint zero sets on $\Gamma$ and can avoid the exceptional pairs. In (4) the product $u_+u_-$ then supplies a fifth coordinate at any of its zeros. There the local equation is $x_1x_2-x_3x_4=\epsilon\,\xi_5$ and the total space at $\epsilon\ne0$ is smooth. Off the zeros the conifold smooths for sufficiently small $\epsilon$ by the nondegenerate transverse Hessian. Compactness gives a common small range. By comparison, setting $u_+=u_-$ in this exact equation leaves an ordinary fourfold node at each of the 855 simple zeros of that section. Pointwise equality of the two wavefunctions is too restrictive for a smooth path.

## 5. Compact flux and the change in membrane charge

A proposed transition has to obey the shifted quantization of the four-form and the D3 tadpole. The construction here uses the half-difference flux of [Intriligator, Jockers, Mayr, Morrison and Plesser, eqs. (3.77) and (4.5)–(4.7)](https://arxiv.org/pdf/1203.6662#page=29). The compact cycles and the parity test depend on (3). We give them explicitly. Denote the ambient space after the three blowups by $M$, the smooth deformed fourfold by $\mathcal X_\epsilon$ and the resolution at zero by $\widehat{\mathcal X}$. Write $G$ for $G_4$ in integral flux units.

### Two surfaces and the shift

On the deformed side take the algebraic surfaces
$$
 T_\pm=\{e'=w=u_\pm=0\}\subset\mathcal X_\epsilon,\qquad
 G=\tfrac12([T_+]-[T_-]).
$$
Their pushforwards to $M$ both equal $D W R$. Thus $G$ pairs to zero with every inherited product of divisors. These include the base, section and colour classes, so the flux has the four-dimensional transversality and gauge-preservation pairings. Section 6 shows why inherited divisors span $H^2$ over the reals for a very general model. This also proves primitivity for its Kähler classes. The flux is of type $(2,2)$ on the factorized family.

In the [flux conventions of Weigand, §§9.1–9.2](https://arxiv.org/pdf/1806.01854#page=87), the integral condition is $G+c_2(\mathcal X_\epsilon)/2\in H^4(\mathcal X_\epsilon,\mathbb Z)$. Modulo two it suffices to check $c_2=[T_+]+[T_-]$. We compute in the integral intersection ring before reducing coefficients. For a blowup along a transverse intersection of $r$ divisors $D_i$ with exceptional $J$, expansion of
$$
 (1+J)\prod_i\frac{1+D_i-J}{1+D_i}
$$
multiplying the pulled-back Chern class gives
$$
 \Delta c_2=J\big(\textstyle\sum_iD_i-(r-1)c_1\big)
                   +r(r-3)J^2/2 .
$$
This is the complete-intersection case of the [blowup Chern formula](https://arxiv.org/pdf/0809.2425v1#page=5). The hypersurface is anticanonical, so its $c_2$ is the restriction of the ambient $c_2$.

Before the blowups the ambient second class is $c_2(B)+3U^2+13UL+11L^2$. Here $c_2(B)=3h^2+3h(2T-3h)$ is even. The hyperplane at infinity restricts to $U=3O$, with $O^2=-LO$. The exceptional classes miss $O$. Since $L=2T$, the initial class is even on the hypersurface. The three successive changes, using the centres in §3, give
$$
 c_2(\mathcal X_\epsilon)\equiv
 A^2+B_1Z+C_1Z+C_1^2\pmod2 .
$$
For example the second centre has classes $A,U+3L-A,Z$, and the third has $A-B_1,Z-B_1$. The first projective pair gives $(U+2L-A)(U+3L-A)=0$, so $A^2$ is even. Also $Y$ cannot vanish when $l=0$. Hence $C_1(U+3L-A-B_1)=0$ and $AC_1\equiv B_1C_1$.

It is essential to retain the other factors of (3) on $D\cap W$. On this intersection $z'$ and $h_0$ are nonzero and the equation reduces to $l X u_+u_-=0$. The $l=0$ part has class $D C_1$, since on $D\cap C_1$ the factor $bY$ is a unit. The finite $X=0$ part has class $(X_c-O)W$. Indeed at finite $X=0$ we have $fY\ne0$ and $w=0$ forces $e'=0$. The divisor of $X$ on the cubic also contains the infinity section once, as seen in the local parameter $x/y$ there. The components occur with multiplicity one. It follows that
$$
 [T_+]+[T_-]=D W-D C_1-(X_c-O)W .
$$
Using $W\equiv Z$, $X_c-O\equiv A$ and $D=A-B_1-C_1$ gives exactly the required parity.

On the resolved side the fourth blowup has exceptional class $J_4$. Its correction is $D W-\mathscr P J_4$, by $(D-J_4)(W-J_4)=0$. Along $J_4$ the factors $z',h_0$ are units. Homogeneity of (3) gives $\mathscr P J_4\equiv (C_1+X_c)J_4$ modulo two. The centre meets $C_1$ and the finite $X=0$ locus away from the singular curve. There the small resolution acts on a Cartier divisor, giving $C_1J_4=D C_1$ and $X_c J_4=(X_c-O)W$. Equivalently these follow in the two charts of the fourth blowup from $bY\ne0$ and $fY\ne0$, respectively. Thus $c_2(\widehat{\mathcal X})$ is even. Zero resolved flux passes the shift condition.

### The flux norm and the tadpole

The self-intersection of $T_+$ is the integral over $M$ of
$$
 D W R\,\big[D W+(D+W)R-\mathscr P(D+W+R)+\mathscr P^2\big].
$$
This is the second Chern class of its normal bundle from the three ambient equations and one hypersurface relation. The same holds for $T_-$. The mutual intersection has excess line of first Chern class $D+W-\mathscr P$ over $\{e'=w=u_+=u_-=0\}$. The hypersurface derivative in the two common normals is surjective there since the common zeros avoid $\Gamma$. Therefore
$$
 \begin{aligned}
 T_+^2-T_+T_- &=
 \int_M D W R\,(\mathscr P-D)(\mathscr P-W)
 =\int_\Gamma R=855,\\
 \tfrac12\int_{\mathcal X_\epsilon}G^2&=\frac{855}{4}.
 \end{aligned}
$$
For the middle equality the two derivatives of the central equation in the common normals cut precisely $\Gamma$ on $D\cap W$. The coordinates excluded in §3 rule out extra components.

The small resolution replaces the curve by a $\mathbb P^1$ family. The smoothed transverse Milnor fibre has Euler characteristic zero away from the $2g-2$ simple zeros of the canonical section, and one at each zero. The change in Euler number from resolved to smooth is therefore
$$
 \chi(\mathcal X_\epsilon)-\chi(\widehat{\mathcal X})
 =(2g-2)-2\chi(\Gamma)=6(g-1)=5130 .
$$
The $F_{11}$ Euler polynomial of [Cvetič et al., eq. (3.7)](https://arxiv.org/pdf/1503.02068#page=12) gives $\chi(\widehat{\mathcal X})=5472$ for $\mathcal S_7=0,\ \mathcal S_9=Z,\ LZ=0,\ L^3=72,\ Lc_2(B)=24,\ Z^3=9$. Here we use [Batyrev, Theorem 1.1](https://arxiv.org/abs/alg-geom/9710020) on equality of Betti numbers for birational smooth projective varieties with trivial canonical class. Thus
$$
 N_{\rm D3}=\frac{\chi}{24}-\frac12\int G^2
  =\frac{5472}{24}
  =\frac{10602}{24}-\frac{855}{4}=228 .                            \tag{6}
$$
The factorized flux exactly supplies the change in curvature charge. On the smooth exterior of the transition the two central surfaces restrict to intersections of the same divisor $E_2$ with two linearly equivalent divisors of class $R$. Their difference restricts to zero in cohomology. This agrees with the resolved flux on the common exterior. Setting both fluxes to zero would fail this test. Equation (6) compares two consistent charge budgets. It does not describe the real-time change of a quantized flux or fix the positions of the D3-branes.

## 6. Which gauge fields survive?

An additional independent Abelian field could change both the pole and the kinetic tests. Here one can control the generic rank by restricting to a ruling of $B$.

First, the elliptic map is flat for the generic choices above. Off $Z$ the plane cubic and its proper transforms have one-dimensional fibres. Along $Z$ the ambient fibre has the three surface components $F,B_1,C_1$. On $F$ the proper transform has the equation $l=f+a$ in the normalization chart. On $B_1$ set $f=0,X=1$ in (3). The term $-l(e')^2$ survives. On $C_1$ set $l=0,Y=1$. The term $e'f$ survives. No ambient fibre component is contained in the hypersurface, even at a collision. In the small resolution, $\Gamma$ has finite fibres over its image by the quadratic equation at $b=d=0$. Replacing those points by projective lines introduces no surface fibre. Equidimensionality and smoothness imply flatness.

### Ruling K3 surfaces

On a general ruling the fundamental line $L$ has degree two. Restriction therefore gives an elliptic K3 surface. Complete the square in (2) to write
$$
 y'^2=x^3+\alpha_4 x^2+\gamma_8 x+\beta_6^2,\qquad P=(0,\beta_6)
$$
where subscripts are degrees. We have $\alpha=a^2/4-zc,\ \beta=-zwb/2,\ \gamma=a\beta+z^2(wd+\epsilon u_+u_-)$. For the deformed surface write $\beta=z\beta_5,\ \gamma=z\gamma_7$. The constraint is $\gamma_7^2=4\alpha\beta_5^2$ at the point $z=0$. At zero deformation there is one further common factor $w$, so $\beta_5=w\beta_4,\ \gamma_7=w\gamma_6$.

These data fill the indicated K3 families. All coefficient spaces on $B$ used here restrict surjectively to a fixed ruling, by the fibre polynomial expansion of $iT+jh$ with $i,j\ge0$. At nonzero deformation choose a simple root $w$ of the residual quintic, choose the quadratic $a$ with the required value of $\gamma_7/\beta_5$ at $z=0$, and solve for $c,b$. The remaining sextic in $\gamma$ is a sum of $w$ times a quintic and the product of two cubics. This spans the general sextic already by factorization over $\mathbb C$. At zero deformation division by $w$ gives the required quintic directly. The generic residual discriminant has simple zeros. For example away from the prescribed factors the coefficients and their first jets can be varied freely using the residual polynomials, and a multiple root imposes two conditions at a movable point. At each marked point the next discriminant coefficient is generically nonzero. Thus the reducible fibres are precisely $I_3$ and, on the resolved side, $I_2$. A divisor of further reducible fibres vertical over the plane would have to contain an entire ruling over a curve of plane points. Off $Z,W$ even vanishing of the discriminant identically on a fixed ruling imposes at least three independent conditions by evaluation at three generic points. Rulings inside $W$ lie over only finitely many plane points. There is no further gauge divisor for a general member.

After subtracting three base automorphisms and one Weierstrass scaling, the dimensions are
$$
 \begin{array}{ll}
 \text{deformed:}&5+6+8+1-1-4=15,\\
 \text{resolved:}&5+5+7+2-1-4=14 .
 \end{array}
$$
The marked section fixes the translation of $x$ and completing the square removes the freedom to shift $y$. Choices of the elliptic pencil and the marked sections on a fixed K3 are discrete. By the [K3 period dimension](https://arxiv.org/html/2505.22557v2#S4) $20-\rho$ these families have very general Picard ranks at most five and six, respectively. They reach the bounds from the fibre, $O$, the roots and $P$. Here is the intersection calculation in the convention of Shioda, *On the Mordell–Weil lattices*, §8. On a K3 surface a section $S$ and $O$ have self-intersection $-2$ by adjunction. Subtract $O$ and a multiple of the fibre to make the difference orthogonal to the fibre and $O$. Its negative square is $4+2(S\cdot O)$ because the fibre is null and orthogonal to $S-O$. Projecting off the roots subtracts the appropriate diagonal of the inverse Cartan matrix, at most $2/3$ and $1/2$ for the two fibres. Thus every section distinct from $O$ has strictly positive height. The marked section is disjoint from $O$ and meets nonidentity components as is also seen from its passage through the singular points. It attains the lower bound $10/3$ or $17/6$. This excludes torsion and a nontrivial multiple for the marked section. The section rank is one in either case.

The global section group injects on a very general ruling. A distinct rational section, or a nontrivial integral relation failing generically, can agree on an entire ruling only on a proper parameter locus. Use the countably many relations in a finitely generated section group, or the geometric generic ruling. The global section $P$ therefore generates the free part. For a flat fibration any divisor restricted to the generic elliptic curve is specified by its degree and a section of the Jacobian. Subtract the corresponding multiples of $O,P$ and a principal divisor. What remains is vertical and generated by base divisors and fibre components. These are all inherited from the displayed blowups. Finally $H^{2,0}=0$ follows from the rational base and $R^1\pi_*\mathcal O=K_B$ by relative duality. This gives the spanning assertion used for the flux in §5. The count assumes a very general complex structure in the stated families. Further specialization may add sections.

### Electromagnetic charge of the shrinking line

Let $E_2$ be the weak Cartan divisor and $E_{31},E_{32}$ the two colour Cartan divisors ordered so that $P$ meets the second one. A rational section defines a gauge divisor by subtracting the zero section and vertical piece, then adding inverse Cartan terms to give zero pairing with the simple roots. In this convention the Shioda classes are
$$
 \begin{aligned}
 \sigma_Y &= P-O-\pi^*L+(E_{31}+2E_{32})/3+E_2/2,\\
 \sigma_Q &= P-O-\pi^*L+(E_{31}+2E_{32})/3 .
 \end{aligned}                                                    \tag{7}
$$
Here $P$ means the section in each phase. Its limit as a divisor requires care. On the smooth branch $P=D|_{\mathcal X_\epsilon}$. At zero deformation the equation on $D$ factors as $w B_2=0$ in (3). The total transform on the chosen small resolution is therefore $\widehat P+E_2$, where $\widehat P$ is the proper section and $E_2=J_4|_{\widehat{\mathcal X}}$. In this chamber the inherited class of $\sigma_Q$ is $\sigma_Y+E_2/2$. We choose $T_3=E_2/2$. Interchanging the two weak weights reverses this sign.

There is a direct particle charge check. For a generic exceptional line $\ell$ over $\Gamma$, $E_2\cdot\ell=-1$ by the ambient blowup, while $D\cdot\ell=0$ because $D$ is pulled back. Hence $\widehat P\cdot\ell=1$. The colour and infinity divisors miss this line. The membrane on $\ell$ has
$$
 (T_3,Y_{\rm hyp},Q)=(-1/2,1/2,0).
$$
The opposite orientation gives the conjugate weight. The very curve that shrinks in (4) thus carries the neutral doublet charge. The fractional colour term in (7) survives and correlates colour triality with electric charge. An order-three fibre fundamental group alone would leave the normalization undetermined.

The height is $b_I=-\pi_*(\sigma_I^2)$. The section self-intersections push down to $-L$, the two sections are disjoint in codimension one on the base, and the negative Cartan pairing pushes down to the Cartan matrix times its support. Thus
$$
 b_Y=2L-\tfrac23Z-\tfrac12W,\qquad
 b_Q=2L-\tfrac23Z=b_Y+\tfrac12W=2W+\tfrac43 Z .                       \tag{8}
$$
This checks the relative kinetic normalization of the surviving current. The fibre count gives no second massless Abelian section to project out. We have assumed generic positions for mobile D3-branes and no additional kinetic mixing with their worldvolume gauge sectors.

The height has a local consequence with a qualification about integrality. On the disk bundle in $K_6$, $3 b_Q$ restricts to $6h$. Its unique third root there has class $2h$, restricting to $2\bmod3$ on $K_5$ by the circle sequence. The global height is a rational class in these charge units. The local calculation concerns the height line after clearing its denominator. Identifying that line with a background electromagnetic connection would require extra field data.

## 7. A neutral source for the geometric deformation

The singularity calculation has identified a holomorphic order parameter. We now compare it with a charged pair in the seven-brane gauge theory. Two separate data are needed for that interpretation, the light fields on the curve and their physical norm.

### Residue in the seven-brane theory

For a local calculation also allow $a_3=z(-w b+\epsilon\rho)$ and $a_4=z^2(wd+\epsilon\tau)$, with $\rho,\tau$ sections of $3L-Z,2R$. Our compact flux example uses $\rho=0,\ \tau=u_+u_-$. Near an ordinary point of $W$, put $B'=wb-\epsilon\rho,\ D'=wd+\epsilon\tau$. At leading order the quadratic polynomial in $x,y$ is
$$
 y^2+a xy+zc x^2-z B' y-z^2 D'x .
$$
Its stationary value vanishes when $cB'^2-a B'D'+zD'^2=0$. Thus the two nearby discriminant sheets have positions
$$
 w_\pm=-\epsilon\frac{\tau+\lambda_\pm \rho}{d-\lambda_\pm b}
        +O(\epsilon^2),\qquad z\lambda_\pm^2-a\lambda_\pm+c=0 .
$$
The expansion holds away from the collision loci. At the node the two linear factors of the cubic have slope difference $\sqrt{a^2-4zc}$. The residue of $dx/(2y+ax)$ on a branch is its signed reciprocal, giving the period of the vanishing circle up to $2\pi i$. Hence the first-order separation in these holomorphic period units is
$$
 \Delta=\left[\frac{w_+-w_-}{\sqrt{a^2-4zc}}\right]_{\rm linear}
      =-\epsilon\,\frac{b\tau+d\rho}{F_{\mathcal D}} .              \tag{9}
$$
The sign depends on the ordering of the sheets. Since $(W-L)|_W=K_W$, this is a meromorphic canonical form on $W$. Write $\gamma=\nu^*(d/b)$, a regular section of $\nu^*W$ with two distinct values over each node. By (5) the residue of (9) is $-\epsilon M$ with
$$
 M=(\tau+\gamma\rho)|_\Gamma\in H^0(\Gamma,K_\Gamma) .
$$
Indeed $b\tau+d\rho=b(\tau+\gamma\rho)$ on the normalization, cancelling both possible nodal poles of a dualizing differential. The Jacobian of the local residue is included in adjunction. Since $H^0(K_W)=H^1(K_W)=0$, there is a unique meromorphic two-form with this dualizing residue and at most that simple pole.

In the twisted seven-brane equations the traceless source for the adjoint holomorphic two-form is the bilinear of the defect fields. For the physical principle see [Cecotti et al., §5](https://arxiv.org/pdf/1010.5780#page=51). Use holomorphic units with $\bar\partial(ds/s)=2\pi i\delta_{s=0}$ for a transverse coordinate $s$. Take
$$
 H_u=\sqrt\epsilon\binom{0}{u_+},\qquad
 H_d=\sqrt\epsilon\binom{u_-}{0},\qquad
 Y_{\rm hyp}(H_u,H_d)=(1/2,-1/2).
$$
For $\varepsilon_{12}=1$ the traceless part of $H_u H_d^t\varepsilon$ is $\epsilon u_+u_-\,\operatorname{diag}(-1,1)/2$. It follows that
$$
 \Phi=\tfrac12\operatorname{diag}(\Delta,-\Delta),\qquad
 \bar\partial\Phi=2\pi i\,\nu_*[(H_uH_d^t\varepsilon)_0] .
$$
The right side denotes the residue current. This recovers the geometric splitting for the same product as in (2). The two nonzero Higgs entries have $T_3+Y_{\rm hyp}=0$. A charged weak rotation moves this pair. The calculation uses a holomorphic field convention. The pole calculation also needs the Hermitian norm. For the defect equations see [Marchesano, Savelli and Schwieger, (2.14)–(2.18)](https://arxiv.org/abs/1902.04108).

### Sections on the normalized doublet curve

For the local defect interpretation take the line $E_\Gamma=\nu^*R$ and its Serre partner $K_\Gamma E_\Gamma^{-1}=E_\Gamma$. This theta characteristic is compatible with the equal-degree split in the flux calculation. Section 8 constructs this matter line for explicit brane data at weak coupling. Its continuation with the same gauge potential at finite coupling is a further physical requirement. [Bies et al., §2](https://arxiv.org/abs/2307.02535) illustrate the dependence of doublet root bundles on gauge background and intersection data. Vanishing of a cohomological flux on the resolved side by itself would not specify the sheaf.

The number of fields in this choice can be checked directly. On $W$ the following presentation, with divisor arguments restricted from $B$, maps onto the canonical bundle of the normalization:
$$
 \begin{split}
 0\longrightarrow\mathcal O(W)\oplus\mathcal O(K_W)
 &\xrightarrow{\left(\begin{smallmatrix}-b&zd-ab\\d&cb\end{smallmatrix}\right)}
 \mathcal O(3L-Z)\oplus\mathcal O(2R)\\
 &\xrightarrow{(\gamma,1)}\nu_*K_\Gamma\longrightarrow0 .
 \end{split}
$$
The determinant is $-F_{\mathcal D}$ and the columns map to zero. The two values of $\gamma$ generate the full normalization fibre at a node together with $1$. A square presentation of nonzero determinant on a smooth surface gives a pure one-dimensional cokernel, so the generically injective map onto the normalization has no point kernel.

Twisting by $-R$ gives left summands $-2m,-4m$ with $H^0=H^1=0$ by duality and big and nef vanishing. The middle summands have classes $2m,3m+3f_0$. For $i,j\ge0$ fibre projection gives $h^0(B,iT+jh)=\sum_{k=0}^i\binom{3k+j+2}{2}$ and no higher cohomology. Restricting to $W$ subtracts the sections of $Z$ and $2T$ respectively, with zero first cohomology for both by the same projection. The resulting numbers are $39-1=38$ and $184-39=145$. Therefore
$$
 h^0(E_\Gamma)=h^1(E_\Gamma)=183 .
$$
A low-energy model must account for the other doublets. The compact deformation uses the 145-dimensional image of ambient sections in each copy. A fixed nonzero product has only finitely many factorizations up to reciprocal scaling, by splitting its zero divisor. The resulting products occupy an affine family of dimension $2\cdot145-1=289$ inside 856 regular residue directions. The geometric path is highly restricted even before imposing any potential for the remaining doublets.

## 8. A weak-coupling realization with physical D7-branes

The doublet sheaf can be constructed in a specified limit. Take the Sen scaling $(a_3,a_4)\mapsto \eta(a_3,a_4)$ of (2) at fixed $\epsilon$ and small $\eta$. We use it as one physical test of the geometry. The limit need not describe the measured couplings. The starting $F_{11}$ brane configuration is known from [Mayorga Peña and Valandro, §3.2 and Table 3](https://arxiv.org/abs/1708.09452). We orient one of their brane representatives oppositely. The following computation tracks (2) through recombination with integral brane bundles.

### The two sheets and their charges

The double cover $X_3$ and the leading D7 equation follow by expanding the discriminant. Write
$$
 \xi^2=a^2-4zc,\qquad
 A_3=-zwb,\quad A_4=z^2(wd+\epsilon u_+u_-) .
$$
Here $\xi$ is twice the covering coordinate in the cited paper. The leading discriminant is proportional to $\eta^2\xi^4[(a A_3+2A_4)^2-\xi^2 A_3^2]$. The first factor gives the O7 locus. The cover is smooth for the generic choices above, since $a$ misses $Z$ and $c$ varies freely away from $Z$. Write $z=z_+z_-$ on the cover, with $Z_\pm=\{z=0,\ \xi=\pm a\}$. They are disjoint. In this section base classes denote their pullbacks unless a base volume $\tau$ is used. Put
$$
 s=z_+d-\frac{a+\xi}{2z_-}b,\qquad
 S=\{s=0\},\qquad \widetilde W=\{w=0\}\subset X_3 .
$$
The quotient in this formula is regular since $a+\xi$ vanishes along $Z_-$. The divisor $S$ has class $3L-Z_-$ and misses $Z_+$ since $ab$ is a unit there. Denote the orientifold image under $\xi\mapsto-\xi$ by a prime. One factor of the D7 equation is
$$
 (a+\xi)A_3+2A_4=2z z_-\,[w s+\epsilon z_+u_+u_-].
$$
The other is its image. Thus at zero deformation there are three branes on each $Z_\pm$, two on the invariant $\widetilde W$ and one on each $S,S'$. They carry total class $8L$. The colour pair and the residual pair give $U(3)_a,U(1)_b$. With the ordinary negative O7 projection the smooth invariant pair transverse to the O7 has $Sp(1)=SU(2)$. At nonzero deformation the two surfaces
$$
 D_\epsilon=\{w s+\epsilon z_+u_+u_-=0\},\qquad D_\epsilon'
$$
replace $2\widetilde W+S+S'$.

All intersections used here are on the cover. The map $\widetilde W\cap S\to\mathcal D$ is exactly the normalization $\Gamma$. In fact $Y=-(a+\xi)/(2z)$ obeys $zY^2+aY+c=bY+d=0$, with a regular expression $-2c/(a-\xi)$ at $Z_-$. Conversely $\xi=-a-2zY$ recovers the sheet and separates the two preimages at $b=d=0$. The residual brane is smooth for generic sections by variation of $d$ away from $Z_+$, which it misses. The invariant surface is smooth by transversality. Near $\Gamma$ the surface deformation has normal equation $ws=-\epsilon z_+u_+u_-$ with $z_+$ a unit. The same simple-zero test as in §4 makes $D_\epsilon$ smooth for small nonzero $\epsilon$.

Let $Q_a,Q_b$ act with charge one on the respective fundamentals. The Chern–Simons coupling of each Abelian field to a Ramond–Ramond two-form in four dimensions is proportional to its multiplicity times the brane minus image class. Here
$$
 S-S'=Z_+-Z_-=:\Delta_Z,\qquad
 D_\epsilon-D_\epsilon'=\Delta_Z,\qquad
 \int_{X_3}J\,\Delta_Z^2=-6y
$$
for $J=xT+yh$. In particular the odd class is nonzero. The unique massless combination of the two diagonal fields before recombination is
$$
 Y_{\rm hyp}=\frac16Q_a-\frac12Q_b .
$$
On one copy of $\widetilde W$ take the diagonal brane charge $Q_w=-2T_3$, with opposite charge on its image. The recombined brane charge restricts to $Q_b+Q_w$. The surviving generator is therefore $Q_a/6-(Q_b+Q_w)/2=Y_{\rm hyp}+T_3$. This equality is obtained from the brane charge matrix as well as (7). The flux below has zero ambient pushforward, so it supplies no additional Stückelberg coupling to the bulk even forms.

### A line bundle and two physical open-string directions

Use a discrete Neveu–Schwarz class $B_{\rm NS}=(Z_++Z_-)/2=Z/2$, mapped to its negative modulo integral classes. It restricts trivially to the O7, which misses $Z_+$ and $Z_-$. For an integral sheaf line $\mathcal L$ on a smooth brane $D_s$ the physical flux convention is
$$
 \mathcal F=c_1(\mathcal L)-\tfrac12 D_s|_{D_s}-B_{\rm NS}|_{D_s}.
$$
The half-canonical shift is the one in [Collinucci, Denef and Esole, §4.2](https://arxiv.org/abs/0805.1573). Take the lines with divisors $Z_+$ on $Z_+$, $T$ on $\widetilde W$ and $3T$ on $S$. They have zero physical flux. For the last equality use $S+Z=3L+Z_+$ and $Z_+\cap S=\varnothing$. Their orientifold images are obtained by dualizing and twisting by $D_s+Z$ before applying the involution. This fixes the weak line.

For transverse divisors $A,B'$ with lines $L_A,L_{B'}$ extended from the ambient space, the two-term resolution by $L_A(-A)\to L_A$ gives
$$
 \operatorname{Ext}^1_{X_3}(i_{A*}L_A,i_{B'*}L_{B'})
  =H^0(A\cap B',\,L_{B'} L_A^{-1}(A)).
$$
The local Hom kernel vanishes because the equation of $A$ is a nonzero divisor on $B'$. For strings from $S$ to $\widetilde W$ the line on $\Gamma$ has class $S-2T=R+Z_+$. For the reverse strings it is $2T+W=R$. Since $Z_+$ misses $\Gamma$, both strings give the actual line $E_\Gamma$ in §7. This identifies the normalization sheaf and its two orientations for this perturbative vacuum. The strings to the image brane are related by the projection. The projection leaves the two independent orientations to the chosen brane, with opposite hypercharges.

In the description by a holomorphic map of brane complexes, consider
$$
 \begin{split}
 \mathcal O(T-W)\oplus\mathcal O(3T-S)&\ \xrightarrow{\ \mathcal A\ }\
              \mathcal O(T)\oplus\mathcal O(3T),\\
 \mathcal A&=
 \begin{pmatrix}
 w&\lambda_+ z_+u_+\\
 -\lambda_- u_-&s
 \end{pmatrix},\qquad \lambda_+\lambda_-=\epsilon .
 \end{split}                                                       \tag{10}
$$
The line classes just calculated fix the two off-diagonal entries. Use also the image complex. In dual local frames the full matrix has off-diagonal blocks $\mathcal A,-\iota^*\mathcal A^t$ and zero diagonal blocks, where $\iota$ is the involution. This implements the skew O7 projection of [Collinucci et al., eq. (4.15)](https://arxiv.org/abs/0805.1573), with the integral twist above. It does not impose $u_+=u_-$. At $\lambda_+=\lambda_-=0$ the two diagonal entries in $\mathcal A$ describe separated supports. At nonzero product its determinant is the recombined surface equation. The rank never drops to zero on that surface since the zeros of $u_\pm$ on $\Gamma$ are disjoint. Thus its cokernel is a line on $D_\epsilon$. This constructs the holomorphic branch for the same fields that enter the vector action.

### The physical flux after recombination

On $D_\epsilon$ let $C_\pm=\{w=u_\pm=0\}$ and $\Sigma_+=\{w=z_+=0\}$. Here $C_+,C_-,\Sigma_+$ are curves. The image of the second target generator in (10) vanishes precisely when the first row is zero. Its divisor is $C_++\Sigma_+$. Since $W|_{D_\epsilon}=C_++C_-+\Sigma_+$ and $Z_+|_{D_\epsilon}=\Sigma_+$, one obtains
$$
 c_1(\operatorname{coker}\mathcal A)=3T+C_++\Sigma_+,\qquad
 \boxed{\quad\mathcal F_\epsilon=\frac{C_+-C_-}{2}.\quad}           \tag{11}
$$
The flux class has an integral sheaf origin and vanishing ambient pushforward. Each curve has ambient class $W R$. Adjunction gives $C_\pm^2=\int_{X_3} W R(W+R-D_\epsilon)$. The cross intersection is $\int_{X_3}W R^2$ since $s$ is a unit at the common zeros on $w=0$. Hence
$$
 C_\pm^2-C_+ C_-=-\int_\Gamma R=-855,\qquad
 -\tfrac12\int_{D_\epsilon}\mathcal F_\epsilon^2=\frac{855}{4} .
$$
This reproduces the fourfold flux charge with no change in the mobile D3 number. The same differences of the two factor divisors control both calculations. A full integral comparison of differential gauge data at finite coupling would require more than equality of their quadratic charges.

There is also a direct real gauge equation. For every inherited Kähler class $J$ one has $\int_{D_\epsilon}J\mathcal F_\epsilon=0$. The line on the smooth compact surface has a unitary connection with primitive $(1,1)$ flux. Indeed the metric correction solves the scalar Poisson equation with source the contraction of the initial flux with $J$, whose integral is zero. The resulting flux is anti-self-dual. In the leading supersymmetric D7 action this gives $\operatorname{Im}(J+i\mathcal F_\epsilon)^2=0$ and positive real part $J^2-\mathcal F_\epsilon^2$. The image has the corresponding solution. The analogous condition on the original branes holds with zero flux. This supplies a classical supersymmetric solution at leading order in the weak-coupling description. The transition parameter and its stabilization are still free. On a very small smoothing neck local curvature can invalidate a derivative expansion on the recombined surface. Near zero expectation we use the open strings on the original smooth components and their four-dimensional moment maps in §9.

### Charge and volume checks

The double cover has $c_2(X_3)=\pi^*(c_2(B)+L^2)$, from its equation in the total space of $L$. For a smooth surface $D_s$ its Euler number is $\int_{X_3}D_s(c_2(X_3)+D_s^2)$. This gives
$$
 \chi(O7)=336,\qquad \chi(Z_\pm)=3,\qquad
 \chi(\widetilde W)=330,\qquad \chi(S)=4461,\qquad
 \chi(D_\epsilon)=9921 .
$$
Count one mobile D3 and its image as one in the quotient, using [Collinucci et al., §2.2 and (3.29)](https://arxiv.org/abs/0805.1573). At the starting point the budget is $336/12+(6\cdot3+2\cdot330+2\cdot4461)/48=228$. On the recombined side the curvature charge increases by $(9921-330-4461)/24=855/4$, exactly the amount in (11) including the image in quotient units. The D7 divisors in this calculation are smooth components, so no singular-divisor Euler number is being used.

For a consistency check the large-volume B-brane period has real part in the D7 convention
$$
 f(D_s)=\tfrac12\int_{D_s}J^2-\tfrac12\int_{D_s}\mathcal F^2-\chi(D_s)/24
$$
when the imaginary part vanishes. See [Collinucci and Savelli, (5.3) and (5.11)–(5.12)](https://arxiv.org/pdf/1410.4178#page=21). Here $f(D_\epsilon)=f(\widetilde W)+f(S)$, as required by the exact complex. The leading volumes of $S,\widetilde W,Z_+$ obey $\tau_{X_3}(S)-3\tau_{X_3}(\widetilde W)-5\tau_{X_3}(Z_+)=0$. The Euler numbers in this same combination give $3456$. Thus additivity under recombination does not protect the leading relation among three distinct stacks from higher-order corrections. The period is used here as a charge and stability check. A full four-dimensional gauge threshold would also require the axiodilaton, warping, open-string loops and mixing.

For the compact fourfold the algebraic primitive flux of §5 gives zero classical flux superpotential and first complex-structure derivatives along the factorized family, by [the type of the periods in Weigand, (9.9)](https://arxiv.org/pdf/1806.01854#page=89). The two descriptions agree on the charge carried across the transition. Our open-string construction is limited to the Sen regime. Continuation of the real kinetic metric, supersymmetry and the full scalar potential away from it remain open.

## 9. Kinetic terms, physical poles and an independent test

Let $\tau(D)=\frac12\int_B J^2D$ and use a common reduction factor $k>0$. Work at leading order in the four-dimensional F-theory limit, with no freely adjusted localized kinetic terms. A simple coroot has negative intersection pairing $2W$ in the weak sector. The generator with eigenvalues $\pm1/2$ is half a coroot, giving $W/2$. The colour trace is normalized identically. The Shioda divisor is orthogonal to the roots. Thus the inverse squared couplings in generator units are
$$
 K_2=g^{-2}=\tfrac k2\tau(W),\qquad K_3=g_3^{-2}=\tfrac k2\tau(Z),
 \qquad K_Y=g_Y^{-2}=k\tau(b_Y),\qquad K_Q=k\tau(b_Q).
$$
The equality $K_Q=K_2+K_Y$ follows from (8) on the two sides. In particular
$$
 K_Y=3K_2+\tfrac83 K_3,\qquad K_Q=4K_2+\tfrac83 K_3.
$$
Under these kinetic assumptions (1) follows directly from the divisor classes. For $J=xT+yh$, $x,y>0$, one has $2\tau(Z)=y^2$, $2\tau(T)=(3x+y)^2$ and $K_2/K_3=2(3x+y)^2/y^2-1>1$. The kinetic angle therefore obeys $3/20<s_g^2<1/4$. The geometry supplies a relation, leaving two independent combinations of the Kähler scale and shape.

### The action with the orthogonal Abelian mode decoupled

**Light-field assumptions.** Assume a regular light-field description on the unbroken side, with a separation from the other vector masses, and a small neutral doublet expectation. Use the same Hermitian forms for the current and the Higgs kinetic terms. Denote the positive matrices of the two light spaces by $G_\pm$. In a reduction these are the internal kinetic inner products of the zero modes after quotienting pure gauge directions. In a local defect limit, for example, they have entries $\int_\Gamma \langle\psi_i,\psi_j\rangle_\pm\,d\mu_\pm$. A holomorphic section alone does not determine the metrics or the measures. In conventions with the connections multiplying generators directly, the relevant Lorentzian action is
$$
 \mathcal L=-\tfrac14 K_2 F_a^2-\tfrac14 K_Y F_Y^2
       +\sum_{\pm}(D_\mu H_\pm)^\dagger G_\pm(D^\mu H_\pm)
       +A_\mu^a J^\mu_a+B_\mu J_Y^\mu ,
 \qquad D_\mu=\partial_\mu-iA_\mu^a T_a-iB_\mu Y .
$$
Here $H_+=H_u,\ H_-=H_d$. The matrices act on flavour. Weak invariance forces the same norm on both members of each doublet. Put $n_+=\|u_+\|_{G_+}$ and $n_-=\|u_-\|_{G_-}$. They are finite positive quantities in a nonsingular open-string metric. With no Fayet–Iliopoulos term for the unbroken-side weak and hypercharge generators, the neutral moment maps fix $|\lambda_+|n_+=|\lambda_-|n_-$ at leading order. Thus the product in (10) gives
$$
 v^2=2(|\lambda_+|^2 n_+^2+|\lambda_-|^2 n_-^2)
      =4|\epsilon|n_+ n_- .
$$
A reciprocal constant rescaling of $u_\pm$ changes neither side. The two normalized VEVs each have modulus $v/2$. For fixed directions and phases their joint radial kinetic term is $(\partial v)^2/2$. This gives the leading dependence $M_W^2\propto|\epsilon|$ even though the holomorphic brane separation in (9) is first order in $\epsilon$. The magnitude of the physical scale still depends on the disk kinetic metrics and the modulus.

Orthogonal projection to propagating light multiplets is important if there are additional massive vectors. For a heavy gauge orbit $D_H$ at zero VEV and metric $G$, minimizing the quadratic form over that orbit gives $G-GD_H(D_H^\dagger G D_H)^{-1}D_H^\dagger G$. The light doublets must be measured with this quotient metric. The formula requires a mass gap on the eliminated vector subspace.

**Pole calculation.** For squared Euclidean momentum $q$, the transverse inverse propagators in these source units are
$$
 \begin{aligned}
 \mathcal P_{1,2}(q)&=qK_2+v^2/4,\\
 \mathcal P_{3Y}(q)&=
 q\begin{pmatrix} K_2&0\\0&K_Y\end{pmatrix}
 +\frac{v^2}4\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
 \end{aligned}                                                    \tag{12}
$$
In particular $\det\mathcal P_{3Y}=qK_2K_Y[q+(g^2+g_Y^2)v^2/4]$. The zero mode is $(1,1)$, with squared norm $K_Q$. Canonical normalization by $K^{-1/2}$ or direct inversion gives
$$
 \begin{aligned}
 &M_W^2=\tfrac14g^2v^2,\qquad M_Z^2=\tfrac14(g^2+g_Y^2)v^2,\qquad
 s_g^2=\frac{e^2}{g^2},\\
 &\mathcal A_{\rm neutral}(q)=
   \frac{e^2 J_Q J'_Q}{q}+
   \frac{(g^2+g_Y^2)(J_3-s_g^2 J_Q)(J'_3-s_g^2 J'_Q)}{q+M_Z^2},\\
 &\mathcal A_{\rm charged}(q)=
   \frac{g^2 J_+ J'_-}{2(q+M_W^2)}
 \end{aligned}                                                     \tag{13}
$$
for one oriented charged process with $T_\pm=T_1\pm iT_2$. The squared masses give inverse-propagator zeros at $q=-M^2$ with positive diagonal residues. Both massive poles approach zero on the same ray. These equations hold at tree level in the stated effective action. Extra light mixing, derivative terms and loops require the corresponding full transverse matrix. With heavy profiles retained its light block is the Schur complement $\mathcal P_{ll}-\mathcal P_{lh}\mathcal P_{hh}^{-1}\mathcal P_{hl}$, and the pole norm in a null direction $n$ is $n^\dagger\mathcal P_{\rm eff}'(-M^2)n$. The static matrix alone lacks this normalization.

### The coupling prediction in the decoupling limit

Write $\alpha=e^2/(4\pi)$ and $\alpha_3=g_3^2/(4\pi)$ at one matching point. Equations (1) and (13) imply
$$
 \boxed{\quad s_g^2=\frac14-\frac23\frac{\alpha}{\alpha_3},\qquad
 \frac{M_W^2}{M_Z^2}=\frac34+\frac23\frac{\alpha}{\alpha_3}.\quad}    \tag{14}
$$
At tree level the first formula also determines the asymmetry parameter $(1-g_V^\ell/g_A^\ell)/4$ for a standard charged-lepton representation. The fermion representation is an additional assumption in this nonchiral example.

If charged exchange is saturated by (13) with standard lepton currents, its low-momentum coefficient gives $v^2=(\sqrt2 G_F)^{-1}$. The three independent inputs $\alpha,\alpha_3,G_F$ then predict
$$
 M_W^2=\frac{\pi\alpha}{\sqrt2 G_F s_g^2},\qquad
 M_Z^2=\frac{\pi\alpha}{\sqrt2 G_F s_g^2(1-s_g^2)} .
$$
The neutral residue offers a separate test once the fermion charges are fixed. The input removed at this order is **one gauge coupling**, equivalently a free kinetic mixing angle after fixing the electric and strong couplings. The construction retains a scale. It has not determined the Higgs potential, absolute VEV or number of light families. If the matching scale or a finite correction to $K_Y-3K_2-8K_3/3$ is chosen from the pole data, that choice consumes the prediction.

The [de Vries–Rivero mass fraction](https://arxiv.org/abs/hep-ph/0606171) is $\mathcal C_*=f(3/4)/f(2)$, where $f(j)=(\sqrt{j^2+4j}-j)/2$. Equation (14) equals this fraction when
$$
 \frac{\alpha}{\alpha_3}=\frac32(\mathcal C_*-3/4)
$$
in the tree approximation. It gives no selection of that Kähler shape. Its $3/4$ comes from the divisor relation in (8) and the weak-generator normalization. The quadratic Casimir samples and both measured pole positions have played no role in the derivation. A mass-shell comparison requires specified matching and complex pole conventions as in the [PDG review](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-standard-model.pdf). No running prescription or claim of empirical agreement is made here.

### Dependence on the geometric choice

The [independent calculation in ConnesKK, 128.5](https://github.com/arivero/conneskk/blob/f9a1a1246ce8af0424f4cfe08ab0b0f44fd39432/results/128_the_tower_of_spaces_in_the_pairing_mechanism.md#L99-L117) uses a common norm on the unquotiented colour and weak spheres. It gives $K_Y=K_2+2K_3/3$. With disjoint sections and the same marked fibre components, the difference between the elliptic $K_Y$ and that expression is $k\tau(2L-W-Z)$. Equality at the divisor level would require $W+Z=2L$. That choice has three weak intersections with a generic ruling and distinct matter and flux data. It cannot be substituted into the single-intersection calculation to improve a fit.

### A second neutral pole from the same D7 action

The weakly coupled description gives a more restrictive test if the diagonal massive vector is retained. Let $K_a,K_b$ be the kinetic coefficients of the unit charges on the colour and residual stacks. In cover volumes with the image factor included, the leading Dirac–Born–Infeld trace gives
$$
 K_a=3k\tau(Z)=6K_3,\quad
 K_b=k\tau_{X_3}(S)=k[6\tau(L)-\tau(Z)],\quad
 K_2=\tfrac k4\tau_{X_3}(\widetilde W).
$$
The last factor uses one invariant pair with the orientifold half and the fundamental trace $1/2$. Consequently $K_Y=K_a/36+K_b/4$ agrees with (8), and $K_Q=K_a/36+k\tau_{X_3}(D_\epsilon)/4$ independently gives (1). Flux and curvature contributions here are of higher order than the large-volume terms retained. We take a block-diagonal leading axion and Higgs metric, with only the displayed doublet directions condensed. We neglect gauge kinetic mixing. Other light open strings can contribute external currents and loop thresholds.

The pair of brane multiplicities multiplying the odd class of §8 is $(3,1)$, so the Ramond–Ramond sector contributes
$$
 \tfrac12 f_{\rm RR}^2(d\theta+3A_a+A_b)^2 .
$$
The axion coordinate fixes the convention for $f_{\rm RR}$. The charge vector follows from the Chern–Simons term. The axion norm is proportional to the Hodge norm of $\Delta_Z$. This real $(1,1)$ class is primitive since it is odd and $J$ is even. The harmonic representative thus satisfies $*\Delta_Z=-J\wedge\Delta_Z$, giving squared norm $6y$. For example use dimensional ten-dimensional Einstein-frame volumes, $2\kappa_{10}^2=(2\pi)^7\alpha'^4$, and expand $C_2=(2\pi\alpha')\theta\,\Delta_Z$. The kinetic term $-g_s\int |F_3|^2/(4\kappa_{10}^2)$ carries a factor $1/2$ when integrated on the double cover. The same covering factor enters the source and the dualization. In the fixed external metric this gives
$$
 f_{\rm RR}^2=\frac{g_s(2\pi\alpha')^2}{4\kappa_{10}^2}\,6y,\quad
 k=\mu_7(2\pi\alpha')^2,\quad
 \mu_7=(2\pi)^{-7}\alpha'^{-4}.
$$
This is the continuous gauging convention. The integral axion period lattice is a separate global question. The dilaton is treated as constant and warping is neglected. Under a common rescaling $J\mapsto\lambda J$ the Ramond–Ramond coefficient scales as $\lambda$ and the brane volumes as $\lambda^2$. At fixed shape the squared geometric vector mass scales as $g_s M_{\rm KK}^2$ in the weak-coupling large-volume approximation, in accord with [Grimm et al., §2.2, (2.26)](https://arxiv.org/abs/1107.3842). The two-state truncation assumes that this vector is below the other Kaluza–Klein modes. Large string-frame volume and weak coupling must hold simultaneously. At fixed physical gauge couplings an arbitrarily small string coupling need not preserve large string-frame volume. The pole relation below eliminates the overall axion norm.

Put $g_a=K_a^{-1/2},\ g_b=K_b^{-1/2},\ G^2=9g_a^2+g_b^2$. In the canonically normalized diagonal plane the massive unit vector is $(3g_a,g_b)/G$ and the orthogonal hypercharge vector is $(g_b,-3g_a)/G$. Their couplings are
$$
 J_X=\frac{3g_a^2 J_a+g_b^2J_b}{G},\qquad
 g_Y J_Y=\frac{6g_a g_b}{G}\left(\frac{J_a}{6}-\frac{J_b}{2}\right).
$$
The doublet with hypercharge $+1/2$ has $Q_a=0,Q_b=-1$. The conjugate doublet has the opposite charges. With $g_Z^2=g^2+g_Y^2,\ z_0=g_Z^2v^2/4,\ M_0^2=G^2f_{\rm RR}^2$ and $\omega=2g_b^2/(Gg_Z)$, the photon is still exactly massless. In the $(Z_0,X)$ plane the canonical transverse operator is
$$
 q\mathbf1+\begin{pmatrix}
 z_0&\omega z_0\\
 \omega z_0&M_0^2+\omega^2z_0
 \end{pmatrix},\qquad
 \omega^2=s_g^2\frac{K_3}{6K_Y-K_3}.
$$
Writing $t_K=K_2/K_3>1$, the final expression is $3t_K/[(12t_K+8)(18t_K+15)]$. It decreases on this interval, giving $0<\omega^2<1/220$. There is no independent mixing angle. For $v,M_0>0$ the two physical squared masses and their exact relation within this action are
$$
 \begin{aligned}
 M_\pm^2&=\tfrac12\left[A_0\pm\sqrt{A_0^2-4z_0M_0^2}\right],
 \qquad A_0=M_0^2+(1+\omega^2)z_0,\\
 (z_0-M_-^2)(M_+^2-z_0)&=\omega^2 z_0^2,
 \qquad z_0=\frac{M_W^2}{1-s_g^2}.
 \end{aligned}                                                    \tag{15}
$$
This follows by evaluating the characteristic polynomial at $z_0$. With $n_\pm$ the unit normalization of $(\omega z_0,M_\pm^2-z_0)$ the two residues are outer products of
$$
 n_{\pm,1}\,g_Z(J_3-s_g^2J_Q)+n_{\pm,2}\,J_X .
$$
Thus the second pole and the changed neutral residue are simultaneous tests. In the regime with the lighter pole identified as $Z$, one has $M_W^2/M_-^2>1-s_g^2$. A de Vries match in this two-pole model requires $\alpha/\alpha_3<3(\mathcal C_*-3/4)/2$. The positive shift in the charged to light-neutral squared-mass ratio follows from $M_-^2<z_0$ when $v,M_0>0$ and the lighter state is identified as the observed neutral boson. The large-$M_0$ limit at fixed light data recovers (14). If the heavy vector overlaps the Kaluza–Klein tower or mixes with other light vectors, the two-state calculation must be replaced by the full inverse propagator.

### Direct comparison at a specified reference point

There is a simple test of the additional assumption that the tree relation can be applied directly to the standard five-flavour $\overline{\mathrm{MS}}$ inputs at $M_Z$, with all matching corrections omitted. Use only $\hat\alpha^{(5)}(M_Z)>1/140$ and $\alpha_s^{(5)}(M_Z)<13/100$. The first inequality is much weaker than the [PDG 2025 electroweak value after (10.20)](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-standard-model.pdf#page=15). The second follows already from the [lattice average in the PDG 2026 QCD review, (9.23)](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-qcd.pdf#page=41). Equations (14) and (15) then imply
$$
 \frac{M_W^2}{M_-^2}\ \ge\ \frac34+\frac23\frac{\alpha}{\alpha_3}
 >\frac34+\frac{10}{273}>\frac{39}{50}>\mathcal C_* .
$$
For the last inequality use $\sqrt{57}<151/20$ and $\sqrt3>433/250$. The directly matched tree model misses the target, and the extra pole shifts the result further upwards. Treat this as a reference calculation. The electromagnetic input uses Standard Model radiative assumptions with explicit W dependence in [the conversion to the running charge](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-standard-model.pdf#page=16). A test independent of the electroweak pole inputs must match the new spectrum to primary observables. The inequality does not determine the scale or the size and sign of threshold corrections for the compactification.

### A contact term and a pole residue with the same charge assignment

There is a further test that distinguishes the mass relation from a choice of gauge couplings. Define $J_{\rm B}=J_a/3$. It gives $1/3$ for a colour fundamental string end. It agrees with the baryon current on conventional quark representations made with such ends. We do not assume that identification for arbitrary additional matter. Writing $J_b=J_a/3-2J_Y$ gives
$$
 J_X=G J_{\rm B}-\omega g_Z J_Y,\qquad
 J_{Z_0}=g_Z(J_3-s_g^2J_Q).
$$
At zero momentum, after subtracting the photon, completing the square in the inverse of the two by two matrix gives $J_{Z_0}J'_{Z_0}/z_0$ plus $(J_X-\omega J_{Z_0})(J'_X-\omega J'_{Z_0})/M_0^2$. The kinetic relation $K_Y=K_a/36+K_b/4$ and $K_a=6K_3$ imply
$$
 \frac{\omega g_Z(1-s_g^2)}{G}
 =\frac{K_3}{3(K_2+K_Y)}=\frac{\alpha}{3\alpha_3}.
$$
Hence the entire additional static amplitude is
$$
 \boxed{\quad\Delta\mathcal A(0)=
 \frac1{f_{\rm RR}^2}
 \left(J_{\rm B}-\frac{\alpha}{3\alpha_3}J_Q\right)
 \left(J'_{\rm B}-\frac{\alpha}{3\alpha_3}J'_Q\right).\quad}        \tag{16}
$$
The coefficient also equals $G^2 z_0/(M_-^2M_+^2)$. At fixed stack charges the pole and contact measurements are no longer independently adjustable. For example colourless strings with $Q_a=0$ see a positive purely electric contact. For vectorlike $J_{\rm B}$ and $J_Q$ this term leaves parity violation at zero momentum unchanged.

For $J_a=0$ set $r_-=M_-^2/z_0$. The light eigenvector obeys $n_{-,2}/n_{-,1}=-(1-r_-)/\omega$. Its coupling to a lepton is
$$
 n_{-,1}g_Z r_-\left[J_3-
 \left(1-\frac{1-s_g^2}{r_-}\right)J_Q\right] .
$$
For standard left and right charges the pole angle and the parity angle thus obey
$$
 p_\ell^{\rm pole}=1-\frac{M_W^2}{M_-^2},\qquad
 p_\ell^{\rm static}=s_g^2 .
$$
The overall axial residue contains the independent factor $n_{-,1}^2r_-^2$. A claim about one mass ratio must also survive this residue test. The cancellation in (16) uses the brane origin of the currents. Additional light particles, different charged endpoints, nonminimal mixing or higher-order corrections can alter it.

### Predicting the charged pole from neutral measurements

Use a neutral external source with $J_3=1$ and $J_a=J_b=0$. One realization is the difference of the two left-handed source vectors of a standard lepton doublet. Denote the photon and massive residues of the exchange between two such sources by $e^2,R_-,R_+$. Since the source couples to $Z_0$ with strength $g\sqrt{1-s_g^2}$ and has no direct $X$ coupling, $R_i=g^2(1-s_g^2)n_{i,1}^2$. The spectral resolution of the canonical matrix gives
$$
 \begin{aligned}
 S_1&=R_-M_-^2+R_+M_+^2=g^2(1-s_g^2)z_0,\\
 M_W^2&=\frac{S_1}{e^2+R_-+R_+},\qquad
 \omega^2=\frac{R_-R_+(M_+^2-M_-^2)^2}{S_1^2}.
 \end{aligned}                                                    \tag{17}
$$
The second moment uses the squared off-diagonal entry as the variance of the neutral squared masses in the $Z_0$ state. The first equation for $M_W$ holds without (1). The brane model also restricts the variance through the specific $\omega^2$ of (15).

If the canonically normalized radial fluctuation $h$ changes only $v$, with the axion and kinetic moduli held fixed, the derivative of the mass matrix is rank one. Write $g_{hij}$ for the derivative of its $ij$ entry in the vacuum mass basis. Since $z_0(n_{i,1}+\omega n_{i,2})=M_i^2 n_{i,1}$, the couplings obey
$$
 \kappa_i=\frac{v g_{hii}}{2M_i^2}=\frac{M_i^2 R_i}{S_1},\qquad
 \kappa_-+\kappa_+=1,\qquad
 |g_{h-+}|^2=g_{h--}g_{h++}.                                       \tag{18}
$$
The charged coupling is $2M_W^2/v$. These are tests of a radial mode without mixing with the other scalars. The classical flat direction has no derived nonzero Higgs mass.

## 10. Matter content and a test of the construction

The doublets that recombine the branes are actual perturbative string states in the limit of §8. The same calculation reveals a restriction on their use for ordinary quark masses. The elementary up-type singlet would live on $Z_+\cap S$, with endpoint charges $(1,-1)$ or their conjugates. This intersection is empty. In the starting $F_{11}$ description the corresponding locus is $z=b=0$. Here $b|_Z$ is a nonzero constant. Setting it identically to zero increases the generic discriminant order on $Z$ and changes the colour theory.

There is also a direct check on the other charged states. On $Z_+\simeq\mathbb P^2$ the weak surface and the residual image $S'$ cut two cubics. The unbroken fluxless bundle choice gives a trivial line on each of the two elliptic curves for strings from the colour brane. Each therefore contributes a vectorlike pair. After recombination the unprimed map restricted to $Z_+$ is triangular since $z_+=0$ and $s$ is a unit. Its cokernel is $\mathcal O_{w=0}$. One vectorlike pair with charge magnitude $2/3$ therefore survives from the weak doublet. It lacks an independent up-type singlet partner in the unbroken theory. The image complex restricted to $Z_+$ has the presentation
$$
 0\longrightarrow\mathcal O_{\mathbb P^2}(-3)^{\oplus2}
 \longrightarrow \mathcal O_{\mathbb P^2}^{\oplus2}
 \longrightarrow\mathcal L_{\rm int}\longrightarrow0 .
$$
Indeed $T|_{Z_+}=0$, $W|_{Z_+}=S'|_{Z_+}=3h$, and the orientifold twist restricts to $-3h$. In taking the string group from $Z_+$ the source line $\mathcal O(Z_+)$ cancels its normal factor. The determinant now cuts a sextic. Since $H^0(\mathcal O(-3))=H^1(\mathcal O(-3))=0$, $h^0(\mathcal L_{\rm int})=2$. The Euler characteristic is zero, so $h^1=2$ as well. Two vectorlike pairs with charge magnitude $1/3$ remain in this sector. The physical Higgs branch therefore leaves light coloured modes even when the weak bosons are massive.

A geometric alternative preserves the base by replacing $W$ by $T+jh$ with $j=1$ or $2$. Then $b|_Z$ has degree $3-j$ and the two colour curves of degrees $j$ and $3-j$ meet in two points. This restores the missing locus. It also changes the height relation and the flux problem. The pullback of $b$ to the normalized doublet curve now has these additional zeros beyond the conductor. The canonical class becomes $2R+p_1+p_2$ on the normalization, by the same adjunction as in (5). A branch with physical charged matter must resolve the resulting line-bundle and quantization conditions before using its pole prediction. In particular (1) is specific to the anticanonical split.

The open physical questions are which sectors provide the observed chiral fermions, which of the numerous doublets remain light, and which dynamics set the scale of the flat direction. The same compactification must fix the threshold combination $K_Y-3K_2-8K_3/3$ independently of the electroweak pole and residue tests. This is the link to [issue 9](https://github.com/arivero/physres5/issues/9) and the [joint current and scalar question](https://github.com/arivero/physres5/issues/8). The construction gives a physical mechanism and testable relations in a specified limit. It does not establish agreement with the observed mass fraction.
