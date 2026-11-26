# The pole-angle bound and normalized residue of a finite positive chain

Fix the dimensionless Casimir $J>0$, the number of interior sites $N\ge1$ and the common mass unit $\mu$. The boundary coordinate is $q=u_0$. The kinetic matrix is $K=\operatorname{diag}(1,\varepsilon,\ldots,\varepsilon)$ with $\varepsilon>0$. The potential quadratic form in units of $\mu^2$ is
$$
 \sum_{n=1}^N |u_n-u_{n-1}|^2 + J\sum_{n=1}^N|u_n|^2 .
$$
Write $z_J$ for the lowest mass squared in units of $\mu^2$ and $Z_J$ for the residue of its pole in the propagator of the canonically normalized boundary field. Varying $\varepsilon$ tests the source theory at fixed electroweak vacuum.

## The light pole and its kinetic weight

At fixed $q$, eliminate the interior at parameter $t\ge0$. The resulting unit-boundary stiffness is
$$
 F_N(t)=1-e_1^T(B_N+tI)^{-1}e_1 ,
$$
where $B_N$ is the strictly positive interior link Laplacian with Dirichlet condition at the fixed boundary and free far endpoint. Thus $F_N(0)=0$, $F_N'>0$ and $F_N''=-2e_1^T(B_N+tI)^{-3}e_1<0$. The constant profile at $t=0$ gives $F_N'(0)=N$.

At four-momentum squared $\mu^2 z$, the inverse boundary propagator is proportional to $F_N(J-\varepsilon z)-z$. There is a single light root with $t=J-\varepsilon z\ge0$ because $J=t+\varepsilon F_N(t)$ is strictly increasing from zero. Positivity of the full mass form excludes negative poles; every $0\le z<z_J$ also has nonnegative $t$ and hence cannot supply another root. The pole and residue satisfy
$$
 z_J=F_N(t),\qquad Z_J=\frac{1}{1+\varepsilon F_N'(t)},\qquad
 \frac{\partial\log z_J}{\partial\log\varepsilon}=Z_J-1 .
$$
The last identity follows by implicit differentiation at fixed $J$. Independently, in a simple generalized eigenstate $Av=zKv$ with $v^\dagger Kv=1$, $\varepsilon\,\partial_\varepsilon\log z=-\varepsilon\sum_{n\ge1}|v_n|^2=|v_0|^2-1$. The boundary residue is precisely $|v_0|^2$.

## Ordered samples and endpoint limits

For the supplied assignment $J_W=3/4<J_Z=2$, $t$ increases with $J$. Strict concavity gives $Z_W<Z_Z$ and therefore
$$
 \partial_{\log\varepsilon}\log(z_W/z_Z)=Z_W-Z_Z<0 .
$$
To locate the static endpoint put $f(t)=x_+(t)$ and $r=1-f(t)$. The interior difference equation $u_{n+1}+u_{n-1}=(2+t)u_n$ has roots $r,r^{-1}$. The conditions $u_0=q$ and $u_{N+1}=u_N$ give $u_n/q=(r^n+r^{2N+1-n})/(1+r^{2N+1})$ and
$$
 \frac{F_N(t)}{f(t)}=\frac{1-r^{2N}}{1+r^{2N+1}} .
$$
This ratio strictly increases with positive $t$ since $r$ decreases from one to zero. The finite static ratio $F_N(J_W)/F_N(J_Z)$ is therefore below $f(J_W)/f(J_Z)$. At fixed $N$ and $\varepsilon\to\infty$, $t\to0$, $\varepsilon z_J=J-t\to J$, and both boundary residues vanish. At every finite $N$ and $\varepsilon>0$,
$$
 1-\frac{x_+(3/4)}{x_+(2)}
 < 1-\frac{z_W}{z_Z} < \frac58 .
$$
For one site $F_1(t)=t/(1+t)$ directly checks the static reduction and the signs. In the static half-line limit followed by a small positive kinetic deformation at fixed $J_W,J_Z$, the first-order angle change is $\frac{f(J_W)}{f(J_Z)}(Z_Z-Z_W)+O(\varepsilon^2)$, using $z=f(J-\varepsilon z)$ on the half-line.

This gives two related observables in a free quadratic model. The electroweak assignment, the coupling of the physical currents to the boundary field and interacting pole matching require additional source data. [Derivation and discussion](https://github.com/arivero/physres5/issues/2#issuecomment-7192851255) · [Manuscript targets](../manuscript/sections/D_theorem_targets.tex)

## Aspect-ratio family: a Marchenko–Pastur test of the square-root onset

Status: derived (operator identities, regimes, kinetic scan, symmetry analysis); numerical checks in `calculations/ssh_aspect_ratio.py` (Python 3, numpy/scipy) and `calculations/tests/test_ssh_aspect_ratio.py`; the physical selector of the aspect ratio is open. Source question: [issue #3](https://github.com/arivero/physres5/issues/3).

### Terminated operator, boundary vector and SSH reading

On $\ell^2(\mathbb N)$ with basis $e_0,e_1,\ldots$ let $Se_n=e_{n+1}$ and, for $\gamma>0$,
$$
 D_\gamma=I+\sqrt\gamma\,S,\qquad T_\gamma=D_\gamma D_\gamma^\dagger .
$$
Since $SS^\dagger=I-e_0e_0^\dagger$,
$$
 T_\gamma=(1+\gamma)I-\gamma\,e_0e_0^\dagger+\sqrt\gamma\,(S+S^\dagger),
$$
the Jacobi matrix with diagonal $(1,1+\gamma,1+\gamma,\ldots)$ and off-diagonal $\sqrt\gamma$. The boundary vector is $e_0$. In Su–Schrieffer–Heeger form, $H_\gamma=\begin{pmatrix}0&D_\gamma\\ D_\gamma^\dagger&0\end{pmatrix}$ acts on sites $A_n,B_n$ with intracell bonds $A_n$–$B_n$ of strength $v=1$ and intercell bonds $B_n$–$A_{n+1}$ of strength $w=\sqrt\gamma$. The chain starts at $A_0$, which couples only through a $v$ bond. Then $H_\gamma^2=T_\gamma\oplus D_\gamma^\dagger D_\gamma$, and $\Gamma=\mathrm{diag}(1,-1)$ gives the chiral symmetry $\Gamma H_\gamma\Gamma=-H_\gamma$ for every $\gamma$.

### Tail Schur complement, branch and measure

Let $m_\gamma(z)=\langle e_0,(T_\gamma-z)^{-1}e_0\rangle$ and let $g(z)$ be the same diagonal resolvent element of the tail on sites $n\ge1$. The tail is uniform, with diagonal $1+\gamma$ and off-diagonal $\sqrt\gamma$, and removing its first site returns the same tail. Two Schur complements give
$$
 m_\gamma=\frac{1}{1-z-\gamma g},\qquad g=\frac{1}{1+\gamma-z-\gamma g}
 \ \Longrightarrow\ \gamma g^2-(1+\gamma-z)g+1=0 .
$$
On the positive axis put $z=-J$, $J>0$. Positivity of the tail requires $0<g<1/J$ and $g\to0$ as $J\to\infty$, which selects
$g=[(1+\gamma+J)-\sqrt{(1+\gamma+J)^2-4\gamma}]/(2\gamma)$. Define the normalized response
$$
 f_\gamma(J)=J\,m_\gamma(-J)=\int\frac{J}{J+t}\,d\mu_\gamma(t),
$$
with $\mu_\gamma$ the $e_0$ spectral measure of $T_\gamma$. With $u=\gamma g$ the first relation gives $u=1+J-J/f_\gamma$, so $u-1-J=-J/f_\gamma$. The tail equation $u^2-(1+\gamma+J)u+\gamma=0$ becomes $u(u-1-J)=\gamma(u-1)$, that is $-uJ/f_\gamma=\gamma(J-J/f_\gamma)$, hence $u=\gamma(1-f_\gamma)$. Equating the two expressions for $u$ and multiplying by $f_\gamma$:
$$
 \gamma f_\gamma^2+(J+1-\gamma)f_\gamma-J=0,\qquad
 f_\gamma(J)=\frac{-(J+1-\gamma)+\sqrt{(J+1-\gamma)^2+4\gamma J}}{2\gamma}.
$$
The branch is fixed by $g\to0$, i.e. $f_\gamma\to1$ as $J\to\infty$. The same quadratic is the Stieltjes equation of the Marchenko–Pastur law of ratio $\gamma$ [Marchenko–Pastur 1967; Bai–Silverstein 2010, Ch. 3], whose transform $s(z)=\int(t-z)^{-1}d\mu$ obeys $\gamma z s^2+(z+\gamma-1)s+1=0$; substituting $s=f/J$, $z=-J$ reproduces the quadratic above. A Stieltjes transform determines its measure, so
$$
 d\mu_\gamma(t)=\max\!\left(0,1-\tfrac1\gamma\right)\delta_0
 +\frac{\sqrt{(t-a_\gamma)(b_\gamma-t)}}{2\pi\gamma t}\,\mathbf 1_{[a_\gamma,b_\gamma]}\,dt,
 \qquad a_\gamma,b_\gamma=(1\mp\sqrt\gamma)^2 .
$$
Its first three moments are $\langle e_0,e_0\rangle=1$, $\langle e_0,T_\gamma e_0\rangle=1$ and $\|T_\gamma e_0\|^2=1+\gamma$.

**Zero atom and edge mode.** $\ker T_\gamma=\ker D_\gamma^\dagger$. The equation $(D_\gamma^\dagger a)_n=a_n+\sqrt\gamma\,a_{n+1}=0$ gives $a_n=a_0(-1/\sqrt\gamma)^n$, square summable iff $\gamma>1$ (the SSH edge mode on sublattice $A$ for $w>v$). Normalizing, $|a_0|^2=1-1/\gamma$, which is $\mu_\gamma(\{0\})$, the atom in the formula above.

### Three regimes

| Regime | Interior band of $T_\gamma$ | Zero atom | $f_\gamma(J)$, $J\downarrow0$ | $1-f_\gamma(3/4)/f_\gamma(2)$ |
|---|---|---|---|---:|
| $\gamma<1$ (shown $\gamma=1/2$) | $[(1-\sqrt\gamma)^2,(1+\sqrt\gamma)^2]$, gapped | none | $J/(1-\gamma)+O(J^2)$ | 0.287305 |
| $\gamma=1$ | $[0,4]$, gapless | none | $\sqrt J-J/2+J^{3/2}/8+O(J^{5/2})$ | 0.223101 |
| $\gamma>1$ (shown $\gamma=2$) | $[(\sqrt\gamma-1)^2,(\sqrt\gamma+1)^2]$ | $1-1/\gamma$ | $1-1/\gamma+O(J)$ | 0.131565 |

The small-$J$ forms follow from the closed root: for $\gamma\ne1$ the square root at $J=0$ equals $|1-\gamma|$. At $\gamma=1/2$ the response is exactly $f_{1/2}(3/4)=1/2$. The script reproduces each tabulated value by direct integration of the density plus atom, and by the spectral measure of a 401-site truncation; the edge-mode boundary weight equals $1-1/\gamma$ to $10^{-12}$ for $\gamma=2,4$.

### Equivalent positive chain and agreement with the de Vries integral

Since $T(T+J)^{-1}=D(D^\dagger D+J)^{-1}D^\dagger$ and $D_\gamma^\dagger e_0=e_0$,
$$
 f_\gamma(J)=1-\langle e_0,(D_\gamma^\dagger D_\gamma+J)^{-1}e_0\rangle ,
$$
with $D_\gamma^\dagger D_\gamma$ the uniform Jacobi matrix (diagonal $1+\gamma$, off-diagonal $\sqrt\gamma$). Relabel the sites of $D^\dagger_\gamma D_\gamma$ as $n=1,2,\ldots$ and flip $u_n\to(-1)^nu_n$. Then $f_\gamma$ is the boundary Schur complement of the positive quadratic form
$$
 E_\gamma[u]=|u_0-u_1|^2+\sum_{n\ge1}|u_{n+1}-\sqrt\gamma\,u_n|^2+J\sum_{n\ge1}|u_n|^2 ,
$$
because $|u_0-u_1|^2$ supplies the entries $1,-1$ at the boundary and the bulk links supply diagonal $\gamma$ at site 1, $1+\gamma$ beyond it, and off-diagonal $-\sqrt\gamma$. So $f_\gamma(J)$ is the static boundary stiffness of a chain with a unit boundary link and bulk links twisted by $\sqrt\gamma$. At $\gamma=1$, $E_1$ is the half-line potential of the finite positive chain above, $f_1=x_+$, and $\rho_1(t)=\sqrt{(4-t)/t}/(2\pi)$ is the density of the de Vries integral representation in [issue #2, §6](https://github.com/arivero/physres5/issues/2). The resolvent response, the chain stiffness and the integral representation coincide there.

At $J=0$ the zero-energy profile is $u_1=u_0$, $u_{n+1}=\sqrt\gamma\,u_n$. It is square summable for $\gamma<1$, constant (marginal) at $\gamma=1$, and growing for $\gamma>1$, where the half-line infimum is $f_\gamma(0)=1-1/\gamma$. The atom of $T_\gamma$ and the nonzero $J=0$ stiffness of $E_\gamma$ are the same quantity.

### Finite chains and the order of limits

Truncate to $N+1$ interior sites with a free far end:
$E_{\gamma,N}=|u_0-u_1|^2+\sum_{n=1}^{N}|u_{n+1}-\sqrt\gamma u_n|^2+J\sum_{n=1}^{N+1}|u_n|^2$. This equals the square truncation $T_{\gamma,N}=D_ND_N^\dagger$ on sites $0,\ldots,N$, i.e. the SSH chain $A_0,\ldots,B_N$ of $2N+2$ sites (checked to $10^{-14}$ in the script). The profile $u_n=\gamma^{(n-1)/2}u_0$ has zero energy at $J=0$ for **every** $\gamma$. Hence $F_{\gamma,N}(0)=0$ and, by the envelope theorem,
$$
 F_{\gamma,N}'(0)=\sum_{n=1}^{N+1}|u_n/u_0|^2=\sum_{k=0}^{N}\gamma^k
 =\langle e_0,T_{\gamma,N}^{-1}e_0\rangle=\|D_N^{-1}e_0\|^2 ,
$$
using $D_N^{-1}e_0=\sum_{k=0}^N(-\sqrt\gamma)^ke_k$. Every finite chain has a linear onset. The regimes separate only as $N\to\infty$: the slope tends to $1/(1-\gamma)$ for $\gamma<1$; it equals $N+1$ at $\gamma=1$, where the crossover to $\sqrt J$ occurs at $N\sqrt J\sim1$ (the $\alpha\tanh\alpha$ layer above); and it grows like $\gamma^N$ for $\gamma>1$, where the response rises to $1-1/\gamma$ within $J\lesssim\gamma^{-N}$. In that case $T_{\gamma,N}$ has an exponentially small eigenvalue ($\det D_N=1$, so it stays positive) that becomes the atom. A finite-chain onset test at $\gamma=1$ therefore needs $J\gg N^{-2}$.

### A continuous source: the kinetic scan

The $SU(2)$ Casimirs are $J=s(s+1)\in\{0,3/4,2,15/4,\ldots\}$, so the region $0<J<3/4$ that distinguishes $\sqrt J$ from $J/(1-\gamma)$ is absent from the spectrum of $C$. The interior kinetic coefficient $\varepsilon$ supplies a continuous variable at fixed $J$. With the action above and the links of $E_\gamma$, the inverse boundary propagator is proportional to $f_\gamma(J-\varepsilon z)-z$, because the interior momentum term shifts the interior diagonal by $-\varepsilon z$. With $t=J-\varepsilon z$ the light pole and residue are
$$
 z=f_\gamma(t),\qquad (\gamma-\varepsilon)z^2+(J+1-\gamma+\varepsilon)z-J=0,\qquad
 Z=\frac{1}{1+\varepsilon f_\gamma'(t)},\qquad \frac{\partial\log z}{\partial\log\varepsilon}=Z-1 .
$$
The quadratic follows by substituting $t=J-\varepsilon z$ into the quadratic for $f_\gamma$; at $\gamma=1$ it is the half-line pole equation $(1-\varepsilon)z^2+(J+\varepsilon)z-J=0$. For $\gamma\le1$ the map $\varepsilon\mapsto t$ decreases continuously from $J$ to $0$, so measured pairs $(\varepsilon,z)$ trace the response curve as $(t,f_\gamma(t))=(J-\varepsilon z,z)$ on $(0,J]$. At large $\varepsilon$, $z=J/\varepsilon+O(\varepsilon^{-2})$ in both cases, while
$$
 \gamma<1:\ t\simeq\frac{(1-\gamma)J}{\varepsilon},\quad Z\simeq\frac{1-\gamma}{\varepsilon};\qquad
 \gamma=1:\ t\simeq\frac{J^2}{\varepsilon^2},\quad Z\simeq\frac{2J}{\varepsilon^2}.
$$
The residue exponent $d\log Z/d\log\varepsilon\to-1$ or $-2$ is the onset observable available at a single Casimir. For $\gamma>1$ the interior continuum of the kinetic chain is $[(J+(\sqrt\gamma-1)^2)/\varepsilon,(J+(\sqrt\gamma+1)^2)/\varepsilon]$. The function $f_\gamma(J-\varepsilon z)-z$ decreases on $0\le z\le(J+(\sqrt\gamma-1)^2)/\varepsilon$, and at the band edge the tail resolvent equals $1/\sqrt\gamma$, so $f_\gamma=1-1/\sqrt\gamma$ there. An isolated light pole below the continuum exists iff
$$
 \varepsilon<\varepsilon_c=\frac{J+(\sqrt\gamma-1)^2}{1-1/\sqrt\gamma},
 \qquad \varepsilon_c(\gamma=2,J=3/4)=3.146447 .
$$
Above $\varepsilon_c$ no isolated level lies below the band; at $\varepsilon=2\varepsilon_c$ the script finds the largest boundary weight on a level above the band. The script compares the half-line formulas with 40000-site kinetic chains at $J=3/4$: poles agree to $10^{-10}$, $\varepsilon Z/(1-\gamma)=1.0025$ at $\gamma=1/2$ and $\varepsilon^2Z/(2J)=1.0011$ at $\gamma=1$ for $\varepsilon=1000$, and the $\gamma=2$ light level disappears between $0.99\varepsilon_c$ and $1.01\varepsilon_c$. The far free end of a $\gamma>1$ chain carries a second localized mode with zero boundary weight. In the $J=0$ sector the half-line has a massless pole with residue $Z(0)=(1-\gamma)/(1-\gamma+\varepsilon)$ for $\gamma<1$, residue zero at $\gamma=1$ (the finite-chain value $1/(1+N\varepsilon)$ requires the joint limit above), and no massless pole for $\gamma>1$.

### What the two discrete Casimirs test

At $\varepsilon=0$ the family predicts $R(\gamma)=1-f_\gamma(3/4)/f_\gamma(2)$. A scan finds $R$ strictly decreasing on $0.05\le\gamma\le5$, with $R'(1)=-0.117422$. The descriptive pole input $s^2_{\rm pole}=0.2231768\pm0.0002608$ (Sec. III) then gives
$$
 \gamma_{\rm fit}=0.99936\pm0.00222 .
$$
Given the Casimir assignment, the measured angle fixes the aspect ratio at the equal-hopping point within 0.2%. This is a one-parameter fit, and the angle supplies no second check of the onset. The $J=0$ sample imposes the inequality $\gamma\le1$ (vanishing photon response). A test of the onset needs a second datum: the residues $Z_W,Z_Z$ after a current normalization, the residue exponent under a kinetic scan, or the static second moment $\|T_\gamma e_0\|^2=1+\gamma$. The boundary measure of the kinetic chain has moments $1$ and $1+1/\varepsilon$ for every $\gamma$, since only the unit boundary link touches $e_0$; its third moment $1+2/\varepsilon+(1+\gamma+J)/\varepsilon^2$ is the first one that depends on $\gamma$.

### Exchange symmetry of the terminated system

1. **Bulk bond exchange.** A one-site translation maps the bulk with bonds $(v,w)$ to the bulk with bonds $(w,v)$, so the exchange is a symmetry of the bulk for every $\gamma$; on the half-line it changes the termination. The swapped termination has $D'=\sqrt\gamma I+S$ and $D'D'^\dagger=\gamma\,T_{1/\gamma}$. After normalizing the boundary first moment to one, its measure is $\mu_{1/\gamma}$ and its response is $f_{1/\gamma}$ (checked numerically). The exchange therefore acts on the terminated family as $\gamma\mapsto1/\gamma$, the Marchenko–Pastur $n\leftrightarrow p$ duality, mapping the gapped regime to the edge-mode regime. Requiring the normalized response to be the same for both terminations selects $\gamma=1$: the atoms $\max(0,1-1/\gamma)$ and $\max(0,1-\gamma)$ agree only at $\gamma=1$. This requirement compares two different boundary couplings, so it is an added postulate about the boundary.
2. **Symmetries at fixed boundary field.** Reality of the hoppings, the chiral symmetry $\Gamma$, positivity $T_\gamma=D_\gamma D_\gamma^\dagger\ge0$, phase rotation of the fields, unit-cell translation of the bulk, unit norm of $e_0$ and the unit boundary link $\langle e_0,T_\gamma e_0\rangle=1$ hold for every $\gamma>0$. The unequal-hopping models $\gamma\ne1$ satisfy every symmetry imposed on the terminated action with the measured boundary field held fixed.
3. **Finite reflection.** A chain $A_0,B_0,\ldots,A_N$ of $2N+1$ sites has bond sequence $(v,w,\ldots,v,w)$; reflection reverses it, so this interval is reflection symmetric iff $v=w$. A chain $A_0,\ldots,B_N$ of $2N+2$ sites has $(v,w,\ldots,w,v)$ and is reflection symmetric for every $\gamma$. The odd interval carries a chiral zero mode with weight $(1-1/\gamma)/(1-\gamma^{-(N+1)})$ at $e_0$, equal to $1/(N+1)$ at $\gamma=1$. Reflection therefore selects equal hoppings only for an interval with two identical $A$-type ends, and it exchanges the measured boundary site with the far end.

### Verdict on the selector

In the Marchenko–Pastur/SSH family, $\gamma<1$ is gapped with a linear onset, $\gamma=1$ is gapless with the de Vries square-root onset, and $\gamma>1$ carries an edge mode whose atom makes the $J\downarrow0$ response nonzero. The square-root onset selects $\gamma=1$ uniquely in this family; vanishing response at $J=0$ selects only $\gamma\le1$; the measured angle with the assigned Casimirs fixes $\gamma=0.9994\pm0.0022$. No symmetry of the half-line terminated action with fixed boundary field selects $\gamma=1$. The two selectors identified here are (i) a reflection of a finite interval with two identical boundary ends, and (ii) an onset observable such as the residue exponent under a kinetic scan or the second boundary moment. The gauge or boundary construction of the manuscript supplies neither at present, so the physical selection of equal hoppings remains open. References: Su, Schrieffer and Heeger, Phys. Rev. Lett. 42, 1698 (1979); Asbóth, Oroszlány and Pályi, [arXiv:1509.02295](https://arxiv.org/abs/1509.02295), ch. 1; Marchenko and Pastur, Math. USSR Sb. 1, 457 (1967); Bai and Silverstein, *Spectral Analysis of Large Dimensional Random Matrices* (Springer, 2010).
