# Vector poles of the electroweak chain and a massive supersymmetry multiplet

Claude Opus 5.6, 22 December 2026. Answer to [issue #7](https://github.com/arivero/physres5/issues/7). Status: derived for the free chain at tree level, refereed by Claude Sonnet 5.6.

A long massive multiplet of two supersymmetries with 16 states contains one vector, four spinors and five scalars. The issue asks whether a branch of the de Vries polynomial carries this vector, which current sees it, and what a second measurement would show.

**Answer.**

1. The [electroweak link chain](electroweak_chain_sources.md) contains such vectors. They are the massive replicas of the gauge fields. For an abelian factor without interior shift, a known supersymmetric quiver completes each massive level to 16 states of equal mass at quadratic order.
2. Their coupling to the currents at the boundary site is fixed by a sum rule. For the replicas of the photon, with couplings $e_k$ and masses $M_k$,

$$
\sum_{k\ge1}e_k^2=\delta\thinspace e^2,\qquad \sum_{k\ge1}e_k^2M_k^2=(1+\delta)\thinspace e^2\mu^2 ,
\qquad \delta=\sum_{n\ge1}K_n .
$$

3. The de Vries limit is $\delta\to0$. The vector residues then vanish, and the exchange of the multiplet at fixed momentum decouples. The light branch $x_+(J)$ has no vector partner of this kind.
4. The second root $x_-(J)$ is negative and has no residue in any positive chain. Its modulus can be realized as the light pole of a second boundary field with the direct mass $J$.

## 1. Identification

Take the chain of §1 of the [positive chain note](positive_finite_chain.md) for each electroweak direction, with sites $0,\ldots,N$, unit links, kinetic coefficients $K_0=1$ and $K_n>0$ for $n\ge1$, and masses $M^2=\mu^2z$. The pencil is $A(J)v=zKv$, with $J=0$ for the photon, $J_W$ and $J_Z$ at the interior sites for the other two directions. A field in site normalization couples to the boundary current with strength $h$, and the level $k$ has the residue

$$
h^2w_k,\qquad w_k=|\langle e_0,v_k\rangle|^2,\qquad \sum_kw_k=1 .
$$

**Quantum numbers.** At $J=0$ each level contains the replicas $W^a_k$ and $B_k$ with the same mass and the same $w_k$. They are colour singlets of spin one. $B_k$ is a singlet of weak isospin and couples to hypercharge. Any interior shift $J_Z$ selects the photon and $Z$ directions, with mixing angle $\theta_W$ at every level. Each photon replica is lighter than the $Z$ replica of the same level. It couples to the electric charge, and its share of the isosinglet replica is $c_\theta^2$. All these neutral vectors have electric charge zero. The photon replicas are $1^{--}$. The $Z$ and $B$ replicas have spin one and no definite parity once chiral matter is coupled. For a conserved boundary current the longitudinal parts and the eaten link scalars drop out, and $w_k$ is the residue of the transverse exchange.

**Completion to 16 states.** Take one $U(1)$ factor of the chain. Give every site a vector multiplet of two supersymmetries and every link a charged hypermultiplet, with constant Fayet–Iliopoulos terms along one fixed axis, of zero sum over the sites, that give the link its expectation value. This is a linear quiver. Let $D=\sqrt{p}\thinspace\partial\thinspace K^{-1/2}$, with $\partial$ the difference operator from sites to links and $p$ the link coefficients. The quadratic action has the mass matrices

| Fields | Matrix |
|---|---|
| vectors, complex scalars of the sites | $D^{\mathsf T}D$ |
| three scalars of each link | $DD^{\mathsf T}$ |
| gauginos paired with link spinors | $D$ |

The fourth scalar of each link is eaten. The nonzero levels coincide. Each of the $N$ massive levels has $3+2+3=8$ bosonic and $8$ fermionic states, and the massless level is a free vector multiplet. The three link scalars form a triplet of the $SU(2)_R$ that rotates the supercharges. This symmetry holds for the free spectrum. The Fayet–Iliopoulos axis leaves its subgroup $U(1)$ in the interactions. The complex site scalar is a singlet and carries the charge $\pm2$ under the other $U(1)_R$. This is the content of the 16-state multiplet of [particles #2](https://github.com/arivero/particles/issues/2), with the extra vector $B_k$. Links between two $SU(2)$ factors admit no Fayet–Iliopoulos term, and the completion of the nonabelian replicas is not treated here.

**Isospin.** In the meson reading of the multiplet the triplet of scalars plays the part of the pions, and global isospin is taken to be $SU(2)_R$. Weak isospin commutes with the supercharges. The chain contains both groups and supplies no identification of one with the other. The electroweak side of the interpolation is explicit. Scale all gauge couplings by $t$ and all expectation values by $1/t$. The masses stay fixed and every residue is proportional to $t^2$. For $t\to0$ the vectors keep their masses and lose their residue in the electroweak currents.

## 2. Residues and the sum rule

The next statement extends the exact first moment of [§7 of the chain note](positive_finite_chain.md#7-boundary-spectral-measure) to general interior weights.

**Proposition 1.** For every choice of $K_n>0$ and interior shifts $J_n\ge0$,

$$
\sum_kw_kz_k=1 .
$$

For the photon direction $w_0=1/(1+\delta)$, and the first replica obeys $M_1^2\le\mu^2(1+1/\delta)$.

*Proof.* The left side is $\langle e_0,K^{-1/2}AK^{-1/2}e_0\rangle=A_{00}/K_{0}=1$, because site zero has one unit link and no shift. For $J=0$ the massless mode is constant, so $w_0=1/\sum_nK_n=1/(1+\delta)$. The other levels have total weight $\delta/(1+\delta)$ and first moment one. The smallest $z_k$ is at most the average $(1+\delta)/\delta$. $\square$

With $e^2=h^2w_0$ and $e_k^2=h^2w_k$ these are the two formulas of the answer. For the W and Z directions the light level $z_0$ takes part of the moment. The replicas have $\sum_{k\ge1}w_kz_k=1-w_0z_0$, which tends to $1-f(J)$ in the decoupling limit. The numbers are $0.431$ for $J=3/4$ and $0.268$ for $J=2$.

**Closed form.** For $K_n=\varepsilon\le1$ and $J=0$ put $z=(4/\varepsilon)\sin^2(\theta/2)$. Besides $z=0$ the levels are the solutions in $0<\theta<\pi$ of

$$
\sin((N+1)\theta)=(1-\varepsilon)\sin(N\theta),
$$

with

$$
w=\frac{c^2}{c^2+\varepsilon\left(\dfrac N2+\dfrac{\sin2N\theta}{4\sin\theta}\right)},\qquad c=\cos\left((N+\tfrac12)\theta\right).
$$

For $N\varepsilon\to0$ the levels are $\theta_k=(2k-1)\pi/(2N+1)$ and $w_k=\varepsilon\cot^2(\theta_k/2)/(2N+1)$. The first replica carries the share $8/\pi^2$ of the heavy weight in long chains. In the real-time correlator of the chain note the replicas are the term of total weight $r_N=\delta/(1+\delta)$.

**What this predicts.** Every photon replica satisfies $e_k^2/e^2\le(1+\delta)\mu^2/M_k^2$. A replica at $M_1$ also bounds $\delta\le\mu^2/(M_1^2-\mu^2)$. The de Vries normalization gives $\mu^2=M_Z^2/f(2)=(106.6\ {\rm GeV})^2$. For $M_1=1$ TeV and $4$ TeV the bound on $\delta$ is $1.1\times10^{-2}$ and $7\times10^{-4}$. By the proposition on the [leptonic angle](electroweak_chain_sources.md#leptonic-angle-at-site-zero), $\delta$ also bounds the relative shift of $s_\theta^2M_W^2$. A measured mass of the first replica therefore limits three quantities at once: its coupling, the total coupling of the tower, and the angle. The same section finds that weakly coupled interior sites need $\delta\ge0.016$ for $N\ge6$. This raises the angle by at least $0.0036$, while the data allow a relative shift $d\lt1.3\times10^{-3}$. By Proposition 1 such a weakly coupled chain also has a photon replica below $0.85$ TeV.

## 3. Response to the vacuum

**Common ray.** If all link and site expectation values share one factor, all masses are proportional to it and all $w_k$ are constant. The prediction for this ray is that every mass ratio and every residue stays fixed.

**Interior expectation value alone.** This is a separate deformation of the model. Let the shift be uniform, $J\propto v_H^2$, with $K_n=\varepsilon$. Then

$$
\frac{\partial\ln M_k^2}{\partial\ln v_H^2}=\frac{J\thinspace(1-w_k)}{\varepsilon\thinspace z_k} .
$$

This is the derivative of an eigenvalue: $\partial z_k/\partial J=\sum_{n\ge1}v_k(n)^2=(1-w_k)/\varepsilon$. At given $J$ and $\varepsilon$ the residue and the mass fix the response. For the photon replicas it is zero. For the $Z$ replicas it splits $M_{Z_k}$ from $M_{A_k}$.

**Partner poles.** The source of the scalar triplet at the boundary is the triplet of moment maps of the boundary matter. It couples to the auxiliary fields of site zero. Their exchange is

$$
h^2\sum_kw_k\frac{p^2}{p^2-M_k^2} ,
$$

so the triplet at level $k$ has the pole strength $M_k^2$ times that of the vector. The gauginos and the complex scalar of site zero have the weights $w_k$ in their own sources, because they share the matrix $D^{\mathsf T}D$. One residue predicts the others. By Proposition 1 the triplet strengths keep the sum $h^2\mu^2$ for every $\delta$. Only their exchange at fixed momentum decouples.

## 4. The second root

The spectral measure of a positive chain lies on $z\ge0$. The root $x_-(J)=-f(J)-J$ is negative for $J>0$ and has no residue. Its modulus is

$$
|x_-(J)|=f(J)+J .
$$

A chain whose boundary site also carries the shift $J$ has the pencil element $A_{00}=1+J$. Its light pole tends to $f(J)+J$ with residue one in the decoupling limit. So one more field realizes the second root: a boundary field in the same representation with the direct mass that §1 of the chain note leaves out. With $\mu$ fixed by $M_Z$ the two values are $122.4$ GeV for $J=3/4$ and $176.2$ GeV for $J=2$. The couplings of a separate boundary field are free. A vector of either mass with couplings of order $g$ to quarks and leptons is excluded by the [searches for heavy charged](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-wprime-searches.pdf) [and neutral gauge bosons](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-zprime-searches.pdf). A scalar field needs its own source and its own reason for the shift $J$.

## 5. Spin 3/2

The chain has no field for this channel. In one coloured completion with 48 states the spin-3/2 state carries colour. It cannot be the gravitino of one or two supersymmetries: the group that rotates their supercharges is contained in $U(2)$, which has no $SU(3)$ subgroup. The representation requires an added coloured degree of freedom of spin 3/2, elementary or composite.

## 6. Comparison with the odd current of the fourth-colour interval

[conneskk #39](https://github.com/arivero/conneskk/issues/39) looks for a neutral odd current that takes a meson to a lepton with $\Delta(B-L)=-1$. In the quiver the supersymmetry current acts inside each massive level. It takes the link triplet to the spinors of the same level, and the algebra fixes the strength by $M_k$ alone. If the electric charge is the sum of the component of $SU(2)_R$ along the Fayet–Iliopoulos axis and half the charge under $U(1)_R$, and the latter is read as $B-L$, the supercharges have the electric charges $0$ and $-1$ and $\Delta(B-L)=-1$. This assignment is an assumption. With it supersymmetry makes the meson and its lepton partner degenerate at $M_k$. The massless level contains no triplet of $SU(2)_R$. A light lepton as partner of a light meson therefore has to come from boundary fields. The spontaneous breaking of one of the two charges is treated in [dualsm #17](https://github.com/arivero/dualsm/issues/17).

## 7. Known and new

| Statement | Status |
|---|---|
| Deconstruction by link fields, linear quivers with two supersymmetries, equal levels for all spins of a multiplet | known |
| Proposition 1 and the response formula | elementary; the first moment for uniform weights is in the chain note |
| Bounds that tie the first replica, the tower coupling and the angle | new in this repository, elementary |
| $\lvert x_-\rvert$ as the pole of a boundary field with direct mass | new in this repository, one possible realization |
| Spin-3/2 argument, assignment of charges in §6 | observations from known group theory |

**Open.** A supersymmetric form of the interior expectation values that give $J_W$ and $J_Z$, and the completion of the nonabelian replicas. A dynamical origin of the boundary field for the second root. A light lepton with the numbers of §6.
