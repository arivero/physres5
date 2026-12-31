# A positive finite-chain realization of the de Vries positive branch

Status: derived. The construction is a free quadratic model with a positive action: in a stated joint limit its light pole converges uniformly to $\mu^2x_+(J)$, its added poles decouple, and its zero-mode residue tends to one. The electroweak assignment, gauge completion, current normalization and coefficient selection are hypotheses listed in §10. Sources: [issue #2](https://github.com/arivero/physres5/issues/2) with its [boundary-measure comment](https://github.com/arivero/physres5/issues/2#issuecomment-7055111721) and [pole-angle comment](https://github.com/arivero/physres5/issues/2#issuecomment-7192851255) (§§1–8), [issue #3](https://github.com/arivero/physres5/issues/3) (§9), and [issue #6](https://github.com/arivero/physres5/issues/6) (real-time boundary correlator, end of §7). Numerical checks: `calculations/positive_chain.py` and `calculations/ssh_aspect_ratio.py` (Python 3, numpy/scipy), with tests in `calculations/tests/`. Manuscript summary: Sec. VI E (`sec:toy-positive-chain`, `sec:toy-aspect-ratio`) and Appendix C (`app:target-positive-chain`).

Throughout, $f(J)=x_+(J)=(\sqrt{J^2+4J}-J)/2$ and $r(J)=1-f(J)=(J+2-\sqrt{J^2+4J})/2$. For $J>0$, $0<r(J)<1$, $f^2+Jf-J=0$ and $r+r^{-1}=J+2$.

## 1. Positive action and declared normalization

Let $C\ge0$ be a dimensionless self-adjoint internal operator; on an eigenspace $C=J$. Take a boundary field $q=u_0$ and $N$ auxiliary-site fields $u_1,\ldots,u_N$, with Minkowski Lagrangian

$$
\mathcal L_{N,\varepsilon}=\frac12\|\partial_\mu q\|^2+\frac{\varepsilon}{2}\sum_{n=1}^{N}\|\partial_\mu u_n\|^2
-\frac{\mu^2}{2}\Big[\sum_{n=1}^{N}\|u_n-u_{n-1}\|^2+\sum_{n=1}^{N}\langle u_n,Cu_n\rangle\Big],\qquad\varepsilon>0 .
$$

The last site has a free endpoint and there is no boundary term $\langle q,Cq\rangle$. Every kinetic coefficient is positive and the potential is a sum of nonnegative quadratic forms. The source choices are: unit links, the same $C$ at every interior site, a free far endpoint, boundary kinetic coefficient one, and common interior kinetic coefficient $\varepsilon$. Write $A_N(J)$ for the dimensionless potential matrix on $(u_0,\ldots,u_N)$, $K_N=\mathrm{diag}(1,\varepsilon,\ldots,\varepsilon)$, and $H=K_N^{-1/2}A_NK_N^{-1/2}$; the mass squares are $m_k^2=\mu^2\lambda_k$, with $\lambda_k$ the eigenvalues of $H$ (the generalized eigenvalues of $A_Nv=\lambda K_Nv$).

## 2. Exact static boundary response

Fix $q$ and minimize the potential over the interior at internal eigenvalue $t\ge0$. Stationarity at $1\le n\le N-1$ gives $(u_n-u_{n-1})-(u_{n+1}-u_n)+tu_n=0$, and at $n=N$ it gives $(1+t)u_N-u_{N-1}=0$. Both are

$$
(2+t)u_n-u_{n-1}-u_{n+1}=0,\qquad u_0=q,\qquad u_{N+1}=u_N .
$$

The characteristic roots are $r(t)$ and $r(t)^{-1}$. Writing $u_n=\alpha r^n+\beta r^{-n}$, the far condition gives $\beta r^{-N-1}(1-r)=\alpha r^N(1-r)$, so $\beta=\alpha r^{2N+1}$ and

$$
\frac{u_n}{q}=\frac{r^n+r^{2N+1-n}}{1+r^{2N+1}} .
$$

Summation by parts with the stationarity equations reduces the minimized energy to the boundary term $q(u_0-u_1)$. The boundary stiffness is therefore

$$
F_N(t)=1-\frac{u_1}{q}=\frac{(1-r)(1-r^{2N})}{1+r^{2N+1}}=f(t)\thinspace \frac{1-r(t)^{2N}}{1+r(t)^{2N+1}} .
$$

Equivalently $F_N(t)=1-e_1^T(B_N+t)^{-1}e_1$, with $B_N$ the interior link Laplacian (diagonal $2,\ldots,2,1$, off-diagonal $-1$) with Dirichlet condition at the boundary and a free far end. At $t=0$ the profile is constant and $F_N(0)=0$. For $N=1$, $F_1(t)=t/(1+t)$.

**Static error.**

$$
f(t)-F_N(t)=\frac{(1-r^2)\thinspace r^{2N}}{1+r^{2N+1}}\in\Big[0,\frac1{N+1}\Big].
$$

With $y=r^2\in[0,1]$, $(1-y)y^N$ is maximal at $y=N/(N+1)$, where it equals $N^N/(N+1)^{N+1}\le1/(N+1)$. At fixed $t>0$ the error is exponentially small in $N$.

**Envelope derivative.** Differentiating the minimized energy at fixed minimizer,

$$
F_N'(t)=\sum_{n=1}^N\Big|\frac{u_n(t)}{q}\Big|^2,\qquad 0<F_N'(t)\le N,\qquad F_N'(0)=N,
$$

because $0<u_n/q\le1$. Also $F_N''(t)=-2e_1^T(B_N+t)^{-3}e_1<0$.

## 3. Pole equation, residue and uniform error bound

At four-momentum squared $s=\mu^2z$ the interior equations are the static ones with $t=J-\varepsilon z$, because the interior kinetic term adds $-\varepsilon z$ to the interior diagonal. Eliminating the interior gives the boundary inverse propagator, up to overall sign,

$$
\Gamma_q(s)=\mu^2\big[F_N(J-\varepsilon z)-z\big],\qquad z_{N,\varepsilon}(J)=F_N\big(J-\varepsilon z_{N,\varepsilon}(J)\big).
$$

For $J>0$, $h(z)=F_N(J-\varepsilon z)-z$ has $h'(z)=-1-\varepsilon F_N'<0$ on $[0,J/\varepsilon]$, $h(0)=F_N(J)>0$ and $h(J/\varepsilon)=-J/\varepsilon<0$: exactly one root lies there, and it is below one since $F_N<f<1$. The full mass form is positive, so there are no negative poles, and every $z$ below the root has $t\ge0$; this root is the lowest pole. At $J=0$ the lowest pole is zero.

**Uniform bound.** Since $z\le F_N(J)\le f(J)$, and $F_N(J)-z=F_N(J)-F_N(J-\varepsilon z)\le N\varepsilon z\le N\varepsilon$,

$$
0\le f(J)-z_{N,\varepsilon}(J)\le\frac{(1-r(J)^2)r(J)^{2N}}{1+r(J)^{2N+1}}+N\varepsilon\le\delta_N:=\frac1{N+1}+N\varepsilon,\qquad J\ge0 .
$$

The estimate is uniform over the spectrum of $C$, so functional calculus gives the corresponding operator-norm bound for the light-pole function.

**Residue.** Near the root, $d h/dz=-(1+\varepsilon F_N'(t))$, so the residue of the canonically normalized boundary propagator is

$$
Z_{N,\varepsilon}(J)=\big[1+\varepsilon F_N'(J-\varepsilon z_{N,\varepsilon})\big]^{-1},\qquad \frac1{1+N\varepsilon}\le Z_{N,\varepsilon}(J)\le1 .
$$

The script compares the root, the lowest eigenvalue of $H$ and the boundary weight $|\langle e_0,v_0\rangle|^2$ for $N=4,16,64$ over $0\le J\le10^3$; the largest observed $f-z_0$ is $7.3\times10^{-2}$, $1.7\times10^{-2}$, $4.3\times10^{-3}$ against $\delta_N=0.40$, $0.063$, $0.016$.

## 4. Heavy modes, the zero mode and the two limit orders

The interior principal block of $H$ is $B_N(J)/\varepsilon$ with $B_N(J)=JI_N+B_N$. Substituting $u_n=\sin(kn)$ into $B_Nu=\lambda u$ gives $\lambda=4\sin^2(k/2)$, and $u_{N+1}=u_N$ gives $2\cos(k(2N+1)/2)\sin(k/2)=0$, so $k=(2m+1)\pi/(2N+1)$, $m=0,\ldots,N-1$, and

$$
\lambda_{\min}(B_N)=4\sin^2\frac{\pi}{4N+2}\ \ge\ \frac{4}{(2N+1)^2}
$$

(using $\sin x\ge2x/\pi$ on $[0,\pi/2]$; the script confirms the formula at $N=4,7$ to $10^{-12}$). Cauchy interlacing for the $(N+1)$-dimensional $H$ and its $N$-dimensional interior block puts every eigenvalue above the lowest at

$$
\lambda_k\ \ge\ \frac{J+\lambda_{\min}(B_N)}{\varepsilon}\ \ge\ M_N:=\frac{4}{\varepsilon(2N+1)^2},\qquad k=1,\ldots,N,\ J\ge0 .
$$

**Zero mode.** At $J=0$ the vector $(q,q,\ldots,q)$ is massless, with kinetic norm $(1+N\varepsilon)|q|^2$ and boundary residue $Z_{N,\varepsilon}(0)=1/(1+N\varepsilon)$, in agreement with $F_N'(0)=N$.

**Joint limit.** If $N\to\infty$ with $N^2\varepsilon_N\to0$, then $\delta_N\to0$, $M_N\to\infty$ and $Z(0)\to1$: the light mass-squared function converges uniformly to $\mu^2x_+(J)$, all $N$ added poles go to infinite mass uniformly in $J\ge0$ at fixed $\mu>0$, and the massless $J=0$ mode keeps a boundary residue tending to one. The choice $\varepsilon_N=N^{-3}$ satisfies all three. At $N=10,100,1000$ it gives $Z(0)=0.990099$, $0.999900$, $0.999999$ and lowest heavy levels $22.5$, $244$, $2465$.

**Fixed $\varepsilon$.** With $\varepsilon=0.01$ the same $N$ give $Z(0)=0.909$, $0.500$, $0.091$ and lowest heavy levels $2.42$, $0.041$, $8.2\times10^{-4}$: the zero-mode residue tends to zero and the heavy levels fall onto the light pole. The order of limits matters, and the joint limit controls this failure. The decoupling statement concerns the added site modes; a tower of distinct Casimir labels $J$ remains if the internal Hilbert space contains one.

## 5. Half-line pole formula and the kinetic correction

At fixed $J>0$ and $\varepsilon>0$, the $N\to\infty$ pole solves $z=f(J-\varepsilon z)$, with normalizable interior profile $u_n=(1-z)^nq$. Substituting $t=J-\varepsilon z$ into $f^2+tf-t=0$ gives

$$
(1-\varepsilon)z^2+(J+\varepsilon)z-J=0,\qquad
z_\varepsilon(J)=\frac{2J}{J+\varepsilon+\sqrt{(J-\varepsilon)^2+4J}},\qquad 0<z_\varepsilon(J)<\min(1,J/\varepsilon),
$$

using $(J+\varepsilon)^2+4(1-\varepsilon)J=(J-\varepsilon)^2+4J$. The root extends continuously to $\varepsilon=0$. Checks: $z_0(J)=x_+(J)$ and $z_1(J)=2J/(2J+2)=J/(J+1)$. Comparing this formula with the lowest pole of a 400-site chain at $\varepsilon=0.1,0.5$ gives agreement to $10^{-12}$.

Implicit differentiation of $f^2+Jf-J=0$ gives $f'=(1-f)/(J+2f)$, and $\partial_\varepsilon z_\varepsilon|_{0}=-ff'$. With the assignment $J_W=3/4$, $J_Z=2$ supplied, the free-chain contribution to the pole-ratio remainder is

$$
\Delta_{\rm chain}=\Big[1-\frac{z_\varepsilon(J_W)}{z_\varepsilon(J_Z)}\Big]-\Big[1-\frac{f(J_W)}{f(J_Z)}\Big]
=\varepsilon\thinspace \frac{f(J_W)}{f(J_Z)}\big[f'(J_W)-f'(J_Z)\big]+O(\varepsilon^2)=0.117422\thinspace \varepsilon+O(\varepsilon^2),
$$

with $f'(3/4)=0.228493$, $f'(2)=0.077350$. The coefficient is positive because $f''<0$. The exact half-line values at $\varepsilon=10^{-2},10^{-3}$ are $1.17674\times10^{-3}$ and $1.17448\times10^{-4}$.

**Kinetic–aspect identity.** The half-line pole equation of the aspect-ratio family of §9 at ratio $\gamma$ is $(\gamma-\varepsilon)z^2+(J+1-\gamma+\varepsilon)z-J=0$, which depends on $\gamma$ and $\varepsilon$ only through $\gamma-\varepsilon$. Hence the half-line light pole at kinetic coefficient $\varepsilon$ equals the static response $f_{1-\varepsilon}(J)$ of the ratio $1-\varepsilon$ chain (checked to $10^{-14}$), and $0.117422$ is $-R'(1)$ of §9. Pole positions determine $\gamma-\varepsilon$, and the residue $Z$ supplies the second parameter.

**Finite $N$.** At $\varepsilon=0$ the static angle $1-F_N(3/4)/F_N(2)$ is $0.256148$, $0.229875$, $0.224405$, $0.223147$, $0.223103$ for $N=2,3,4,6,8$, approaching $0.223101$ from above (§8 proves the one-sided bound). Along $\varepsilon=N^{-3}$ the pole angle is $0.226290$, $0.223332$, $0.223130$, $0.223105$, $0.2231018$ for $N=4,8,16,32,64$.

## 6. The second root and a positive spectral representation

At $\varepsilon=0$ the half-line transfer equation $r+r^{-1}=J+2$ with $x=1-r$ is $x^2+Jx-J=0$. The two transfer roots are reciprocal,

$$
r_+=1-x_+(J)\in(0,1),\qquad r_-=r_+^{-1}>1,\qquad 1-r_-=-\frac{x_+}{1-x_+}=x_-(J),
$$

where the last equality is $x_++x_-=-J=x_+x_-$. The inversion $r\mapsto r^{-1}$ of transfer roots therefore acts on $x=1-r$ as the involution $x\mapsto -x/(1-x)$, which exchanges $x_+(J)$ and $x_-(J)$ at every $J$ and is consistent with $x_+x_-=-J$. In this model the branch involution of the archived `KKFixingImport`/`BranchInvolutionTarget` notes (`notes/lean/ParentDirectoryLoop34.lean`) is the exchange of decaying and growing transfer solutions. The negative algebraic root belongs to the growing transfer solution $r_-^n$, which has infinite quadratic energy for $J>0$ and is excluded by the half-line boundary condition. On a finite chain it enters only through the reflected term $r^{2N+1-n}$ of the profile. The branch is fixed within this model, and it supplies no scalar-mass or Higgs identification.

The response also has the integral representation

$$
f(J)=\int_0^4\frac{J}{J+t}\thinspace \rho(t)\thinspace dt,\qquad \rho(t)=\frac1{2\pi}\sqrt{\frac{4-t}{t}},\qquad\int_0^4\rho=1 .
$$

With $t=2-2\cos\theta$, $\rho\thinspace dt=(1+\cos\theta)\thinspace d\theta/\pi$. Put $D=J+2-2\cos\theta$, so $1+\cos\theta=(J+4-D)/2$, and use $\int_0^\pi D^{-1}d\theta=\pi/\sqrt{J(J+4)}$:

$$
\frac J\pi\int_0^\pi\frac{J+4-D}{2D}\thinspace d\theta=\frac J2\Big[\sqrt{\tfrac{J+4}{J}}-1\Big]=\frac{\sqrt{J^2+4J}-J}{2}.
$$

This is a complete Bernstein representation of $f$, giving the positive resolvent realization $f(C)=\int_0^4C(C+t)^{-1}\rho(t)\thinspace dt$ [Schilling–Song–Vondraček 2012; Kwaśnicki–Mucha 2018]. The density is the unit-ratio Marchenko–Pastur law (§9). The parameter $t$ belongs to the internal-operator representation; a Lorentzian spectral-density reading would require a separate source map.

## 7. Boundary spectral measure

Let $Hv_k=\lambda_kv_k$, $w_k=|\langle e_0,v_k\rangle|^2$ and $\nu^J_{N,\varepsilon}=\sum_kw_k\delta_{\lambda_k}$, the spectral measure of the canonically normalized boundary field; $\sum_kw_k=1$, $z_0=\lambda_0$, $Z_0=w_0$.

**Exact moments.** The column $He_0$ has entries $H_{00}=1$, $H_{10}=-\varepsilon^{-1/2}$ and zeros elsewhere, because $A_{00}=1$, $A_{01}=-1$, $K_{00}=1$. Hence, for every $N\ge1$, $J\ge0$, $\varepsilon>0$,

$$
\int\lambda\thinspace d\nu=\langle e_0,He_0\rangle=1,\qquad \int\lambda^2\thinspace d\nu=\|He_0\|^2=1+\varepsilon^{-1}.
$$

These are boundary-field spectral weights; physical current residues need the current map of §10.

**Weak convergence.** For bounded Lipschitz $g$,

$$
\Big|\int g\thinspace d\nu-g(f(J))\Big|\le w_0|g(\lambda_0)-g(f)|+(1-w_0)\thinspace 2\|g\|_\infty\le{\rm Lip}(g)\thinspace \delta_N+2\|g\|_\infty\frac{N\varepsilon}{1+N\varepsilon},
$$

so $\nu^J_{N,\varepsilon_N}\Rightarrow\delta_{f(J)}$ uniformly in $J\ge0$ in the joint limit. The first two moments remain separated from those of $\delta_{f(J)}$.

**Transport distances.** Against a single atom, $W_2^2(\nu,\delta_c)=\int(\lambda-c)^2d\nu=1+\varepsilon^{-1}-2c+c^2$, so

$$
W_2^2(\nu^J_{N,\varepsilon},\delta_{f(J)})=\varepsilon^{-1}+(1-f(J))^2
$$

exactly, and $W_2\to\infty$ in the joint limit. Once $M_N>1\ge f(J)$ (true for large $N$ in the joint limit), all heavy levels lie above the atom and $z_0\le f$, so the first-moment sum rule gives

$$
W_1(\nu^J_{N,\varepsilon},\delta_{f(J)})=1-f(J)+2Z_0\thinspace (f(J)-z_0),\qquad 0\le W_1-[1-f(J)]\le2\delta_N .
$$

At $J=0$, $W_1=1$ at every $N$. With $\varepsilon=N^{-3}$ the script reproduces $\sum w=1$, $\sum w\lambda=1$ and $\sum w\lambda^2=1+N^3$ to rounding for $N=8,\ldots,64$; at $J=3/4$, $N=64$: $z_0=0.56872881$ against $f=0.56872930$, and $W_1=0.43127169$ against the limit $0.43127070$.

**Fixed spacelike momentum.** At $z=-\sigma$, $\sigma>0$, the Schur complement of $H+\sigma$ on $e_0$ is $1+\sigma-\langle e_1,(B_N(J)+\varepsilon\sigma)^{-1}e_1\rangle$, so

$$
G_{N,\varepsilon}(-\sigma;J)=\langle e_0,(H+\sigma)^{-1}e_0\rangle=\frac{1}{\sigma+F_N(J+\varepsilon\sigma)},\qquad
\Big|G_{N,\varepsilon}(-\sigma;J)-\frac1{\sigma+f(J)}\Big|\le\frac{1/(N+1)+N\varepsilon\sigma}{\sigma^2},
$$

using $|f(J)-F_N(J+\varepsilon\sigma)|\le\lbrack f-F_N\rbrack(J)+\lbrack F_N(J+\varepsilon\sigma)-F_N(J)\rbrack$. The bound is uniform in $J\ge0$ for $\sigma\ge\sigma_0>0$; at $\sigma=0$, $J=0$ the zero mode produces the expected pole.

**Infrared layer.** Put $J_N=\alpha^2/N^2$ with $N^2\varepsilon_N\to0$. Then $Nf(J_N)\to\alpha$, $r(J_N)^{2N}\to e^{-2\alpha}$ and $F_N/f\to(1-e^{-2\alpha})/(1+e^{-2\alpha})$, so

$$
Nz_0(J_N)\to\alpha\tanh\alpha,\qquad z_0(J_N)/f(J_N)\to\tanh\alpha .
$$

The kinetic shift is negligible: $f(J)\le\sqrt J$, which follows from $f^2=J(1-f)$, gives $0\le F_N(J_N)-z_0\le N\varepsilon_Nz_0\le\alpha\varepsilon_N$, and $N\alpha\varepsilon_N\to0$. At $N=10^4$, $\varepsilon=N^{-3}$, the script finds $Nz_0=0.039475$, $0.761565$, $1.927869$, $3.996518$ for $\alpha=0.2,1,2,4$, against $\alpha\tanh\alpha=0.039475$, $0.761594$, $1.928055$, $3.997317$. Uniform absolute convergence therefore coexists with nonuniform relative convergence near $\ker C$: at finite $N$, $F_N(J)\sim NJ$ and $f(J)\sim\sqrt J$, and the crossover variable is $N\sqrt J$.

**Decoupling of observables.** Low-energy quantities (the light pole, its residue, bounded-Lipschitz test functions, spacelike resolvents at fixed $\sigma>0$, spatially smeared real-time two-point functions (below), and $W_1$ up to the fixed offset $1-f$) converge in the joint limit. Ultraviolet-sensitive sum rules (the second moment, $W_2$) diverge, and relative accuracy fails in the layer $J\lesssim N^{-2}$. A spectral-action, contact-subtraction or current-sum-rule use of this measure needs its observable and regulator stated first.

### Real-time boundary correlator

Status: derived ([issue #6](https://github.com/arivero/physres5/issues/6)). The bound uses only the weak-convergence estimate above, the pole bound of §3 and the residue bound of §3.

**Hypotheses.** Fix the number of spatial dimensions $d\ge1$, the mass unit $\mu>0$, a time window $T>0$ and a complex Schwartz function $u$ on $\mathbb R^d$, with $\widehat u(k)=\int u(x)e^{-ik\cdot x}d^dx$. For $d=1$ assume in addition $c_u:=\sup_{0\lt |k|\le1}|\widehat u(k)|/|k|\lt\infty$; it holds when $\widehat u(0)=\int u=0$, with $c_u\le\Vert xu\Vert_1$. Work on an eigenspace $C=J$, $J\ge0$, in units $\hbar=c=1$. The schedule is any sequence $\varepsilon_N$ with $N\to\infty$ and $N\varepsilon_N\to0$; the joint limit of §4 ($N^2\varepsilon_N\to0$) is one such schedule. Write $\nu^J_N=\nu^J_{N,\varepsilon_N}$ and $r_N=N\varepsilon_N/(1+N\varepsilon_N)$. Then $r_N\le N\varepsilon_N\le\delta_N$, so $\delta_N\to0$ controls both errors.

**Mode normalization.** In §1, $K_{00}=1$, so $q=u_0$ is canonically normalized. With $\phi=K_N^{1/2}u$ the Lagrangian becomes $\tfrac12\Vert \partial_\mu\phi\Vert^2-\tfrac{\mu^2}{2}\langle\phi,H\phi\rangle$. In the orthonormal eigenbasis $Hv_j=\lambda_jv_j$ the components $\phi_j=\langle v_j,\phi\rangle$ are independent canonical free fields of mass squared $\mu^2\lambda_j$, and $q=\phi_0=\sum_j\langle e_0,v_j\rangle\phi_j$. Put $\omega(k,\lambda)=\sqrt{|k|^2+\mu^2\lambda}$, $g_{t,k}(\lambda)=e^{-it\omega(k,\lambda)}/[2\omega(k,\lambda)]$ and $\rho_u(k)=|\widehat u(k)|^2/(2\pi)^d$. The smeared field $q(t,u)=\int u(x)q(t,x)d^dx$ has the Wightman function

$$
C_N(t;u,J)=\langle q(t,u)\Omega,q(0,u)\Omega\rangle=\int\rho_u(k)\Big[\int g_{t,k}\thinspace d\nu^J_N\Big]d^dk .
$$

The limit object is the same function of a single canonical free field of mass squared $\mu^2f(J)$:

$$
C(t;u,J)=\int\rho_u(k)\thinspace g_{t,k}(f(J))\thinspace d^dk .
$$

**Kernel estimate.** For $k\ne0$, $\lambda\ge0$ and $|t|\le T$, $\omega\ge|k|$ gives $\Vert g_{t,k}\Vert_\infty\le1/(2|k|)$, and $d\omega/d\lambda=\mu^2/(2\omega)$ gives

$$
\partial_\lambda g_{t,k}=-\frac{\mu^2}{4}e^{-it\omega}\big(\omega^{-3}+it\thinspace\omega^{-2}\big),\qquad
|\partial_\lambda g_{t,k}|\le\frac{\mu^2}{4}\Big(\frac{1}{|k|^3}+\frac{T}{|k|^2}\Big).
$$

The weak-convergence estimate holds for complex $g$ by the triangle inequality: the lowest atom contributes at most $w_0\thinspace{\rm Lip}(g)|\lambda_0-f(J)|\le{\rm Lip}(g)\delta_N$ (§3), and the remaining weight $1-w_0\le r_N$ (residue bound of §3, $w_0=Z_0$) contributes at most $2\Vert g\Vert_\infty r_N$. Positivity and $\nu^J_N([0,\infty))=1$ give the second bound $2\Vert g_{t,k}\Vert_\infty\le1/|k|$. Hence

$$
\Big|\int g_{t,k}\thinspace d\nu^J_N-g_{t,k}(f(J))\Big|\le\min\Big\lbrace\frac1{|k|},\quad\frac{\mu^2\delta_N}{4}\Big(\frac{T}{|k|^2}+\frac1{|k|^3}\Big)+\frac{r_N}{|k|}\Big\rbrace .
$$

**Uniform bound.** For $\kappa\ge0$ put

$$
L_\kappa=\int_{|k|\lt\kappa}\frac{\rho_u(k)}{|k|}\thinspace d^dk,\qquad A_{\kappa,p}=\int_{|k|\ge\kappa}\frac{\rho_u(k)}{|k|^p}\thinspace d^dk .
$$

Using the first bound below $\kappa$ and the second above it,

$$
\sup_{|t|\le T,\thinspace J\ge0}|C_N(t;u,J)-C(t;u,J)|\le L_\kappa+\frac{\mu^2\delta_N}{4}\big(T A_{\kappa,2}+A_{\kappa,3}\big)+r_NA_{\kappa,1}.
$$

For $0\lt\kappa\le1$, split at $|k|=1$; Plancherel gives $\int\rho_u\thinspace d^dk=\Vert u\Vert_2^2$. With $a=\Vert \widehat u\Vert_\infty^2/(2\pi)^d$ and $|\mathbb S^{d-1}|$ the area of the unit sphere,

$$
L_\kappa\le\frac{a|\mathbb S^{d-1}|}{d-1}\kappa^{d-1}\quad (d\ge2),\qquad
A_{\kappa,p}\le a|\mathbb S^{d-1}|\int_\kappa^1 s^{d-1-p}ds+\Vert u\Vert_2^2 .
$$

**Rates.** Choose $\kappa$ per dimension. The constants depend only on $\mu$, $\Vert u\Vert_2$ and $\Vert \widehat u\Vert_\infty$ (on $c_u$ for $d=1$), and the bounds are uniform in $J\ge0$ and $|t|\le T$.

| $d$ | choice | $\sup_{\lvert t\rvert\le T,\thinspace J\ge0}\lvert C_N-C\rvert$ |
|---|---|---|
| $\ge4$ | $\kappa=0$; $A_{0,1},A_{0,2},A_{0,3}$ finite | $O\big((1+T)\delta_N\big)$ |
| $3$ | $\kappa=\sqrt{\delta_N}$; $L_\kappa\le2\pi a\delta_N$, $A_{\kappa,3}\le2\pi a\ln(1/\delta_N)+\Vert u\Vert_2^2$ | $O\big(\delta_N[1+T+\ln(1/\delta_N)]\big)$ |
| $2$ | $\kappa=\sqrt{\delta_N}$; $L_\kappa\le2\pi a\sqrt{\delta_N}$, $A_{\kappa,2}\le\pi a\ln(1/\delta_N)+\Vert u\Vert_2^2$, $A_{\kappa,3}\le2\pi a/\sqrt{\delta_N}+\Vert u\Vert_2^2$ | $O\big(\sqrt{\delta_N}+T\delta_N[1+\ln(1/\delta_N)]\big)$ |
| $1$ | $\kappa=\sqrt{\delta_N}$; $\rho_u\le c_u^2k^2/(2\pi)$ on $\lvert k\rvert\le1$, $L_\kappa\le c_u^2\delta_N/(2\pi)$, $A_{\kappa,3}\le(c_u^2/(2\pi))\ln(1/\delta_N)+\Vert u\Vert_2^2$ | $O\big(\delta_N[1+T+\ln(1/\delta_N)]\big)$ |

For $d=3$ the remaining integrals are $A_{\kappa,1}\le2\pi a+\Vert u\Vert_2^2$ and $A_{\kappa,2}\le4\pi a+\Vert u\Vert_2^2$; for $d=2$, $A_{\kappa,1}\le2\pi a+\Vert u\Vert_2^2$; for $d=1$, $A_{\kappa,1}\le c_u^2/(2\pi)+\Vert u\Vert_2^2$ and $A_{\kappa,2}\le c_u^2/\pi+\Vert u\Vert_2^2$. The choice $\kappa=\sqrt{\delta_N}$ balances $L_\kappa$ against $\delta_NA_{\kappa,3}$. With $\varepsilon_N=N^{-3}$, $\delta_N=1/(N+1)+N^{-2}$. In $d=1$ with only $\int\rho_u/|k|\thinspace dk\lt\infty$, $L_\kappa\to0$ by dominated convergence, and taking $N\to\infty$ at fixed $\kappa$ before $\kappa\downarrow0$ gives uniform convergence without a rate.

The massless sector is included: at $J=0$, $f(0)=0$ and $C(t;u,0)=\int\rho_u(k)e^{-it|k|}/(2|k|)\thinspace d^dk$ is the smeared Wightman function of a massless canonical field, finite under the hypotheses above. The unsmeared correlator at exactly zero spatial momentum lies outside the statement. The time-dependent kernels suppress large $\lambda$ through $\omega^{-1}$, so the result is compatible with the divergence of $\int\lambda^2d\nu$ and of $W_2$.

**Mixed smearings.** The form $(u,v)\mapsto\langle q(t,u)\Omega,q(0,v)\Omega\rangle$ is sesquilinear, and polarization over $u+i^mv$, $m=0,1,2,3$, gives the same rates for the mixed function, with constants evaluated at those four test functions.

**Outside the statement.** The result concerns the canonical boundary field $q$ of the free chain. The map from physical electroweak currents to $q$ (§10 item 3 and §11), interactions and widths, limits $T\to\infty$ (the bounds grow linearly in $T$), the order of limits at fixed $\varepsilon$ (where $r_N\to1$) and ultraviolet sum rules lie outside it.

## 8. Pole-angle bound and boundary residue response

Status: derived (commit ff365f2). Source: the [pole-angle comment](https://github.com/arivero/physres5/issues/2#issuecomment-7192851255).

Fix the dimensionless Casimir $J>0$, the number of interior sites $N\ge1$ and the common mass unit $\mu$. The boundary coordinate is $q=u_0$. The kinetic matrix is $K=\operatorname{diag}(1,\varepsilon,\ldots,\varepsilon)$ with $\varepsilon>0$. The potential quadratic form in units of $\mu^2$ is

$$
 \sum_{n=1}^N |u_n-u_{n-1}|^2 + J\sum_{n=1}^N|u_n|^2 .
$$

Write $z_J$ for the lowest mass squared in units of $\mu^2$ and $Z_J$ for the residue of its pole in the propagator of the canonically normalized boundary field. Varying $\varepsilon$ tests the source theory at fixed electroweak vacuum.

### The light pole and its kinetic weight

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

The last identity follows by implicit differentiation at fixed $J$. Independently, in a simple generalized eigenstate $Av=zKv$ with $v^\dagger Kv=1$, $\varepsilon\thinspace \partial_\varepsilon\log z=-\varepsilon\sum_{n\ge1}|v_n|^2=|v_0|^2-1$. The boundary residue is precisely $|v_0|^2$.

### Ordered samples and endpoint limits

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

This gives two related observables in a free quadratic model. The electroweak assignment, the coupling of the physical currents to the boundary field and interacting pole matching require additional source data. [Manuscript targets](../manuscript/sections/D_theorem_targets.tex)

## 9. Aspect-ratio family: a Marchenko–Pastur test of the square-root onset

Status: derived (operator identities, regimes, kinetic scan, symmetry analysis); numerical checks in `calculations/ssh_aspect_ratio.py` (Python 3, numpy/scipy) and `calculations/tests/test_ssh_aspect_ratio.py`; the source-theory selector of the aspect ratio is open. Source question: [issue #3](https://github.com/arivero/physres5/issues/3).

### Terminated operator, boundary vector and SSH reading

On $\ell^2(\mathbb N)$ with basis $e_0,e_1,\ldots$ let $Se_n=e_{n+1}$ and, for $\gamma>0$,

$$
 D_\gamma=I+\sqrt\gamma\thinspace S,\qquad T_\gamma=D_\gamma D_\gamma^\dagger .
$$

Since $SS^\dagger=I-e_0e_0^\dagger$,

$$
 T_\gamma=(1+\gamma)I-\gamma\thinspace e_0e_0^\dagger+\sqrt\gamma\thinspace (S+S^\dagger),
$$

the Jacobi matrix with diagonal $(1,1+\gamma,1+\gamma,\ldots)$ and off-diagonal $\sqrt\gamma$. The boundary vector is $e_0$. In Su–Schrieffer–Heeger form, the block matrix $H_\gamma$ with zero diagonal blocks and off-diagonal blocks $D_\gamma$, $D_\gamma^\dagger$ acts on sites $A_n,B_n$ with intracell bonds $(A_n,B_n)$ of strength $v=1$ and intercell bonds $(B_n,A_{n+1})$ of strength $w=\sqrt\gamma$. The chain starts at $A_0$, which couples only through a $v$ bond. Then $H_\gamma^2=T_\gamma\oplus D_\gamma^\dagger D_\gamma$, and $\Gamma=\mathrm{diag}(1,-1)$ gives the chiral symmetry $\Gamma H_\gamma\Gamma=-H_\gamma$ for every $\gamma$.

### Tail Schur complement, branch and measure

Let $m_\gamma(z)=\langle e_0,(T_\gamma-z)^{-1}e_0\rangle$ and let $g(z)$ be the same diagonal resolvent element of the tail on sites $n\ge1$. The tail is uniform, with diagonal $1+\gamma$ and off-diagonal $\sqrt\gamma$, and removing its first site returns the same tail. Two Schur complements give

$$
 m_\gamma=\frac{1}{1-z-\gamma g},\qquad g=\frac{1}{1+\gamma-z-\gamma g}
 \ \Longrightarrow\ \gamma g^2-(1+\gamma-z)g+1=0 .
$$

On the positive axis put $z=-J$, $J>0$. Positivity of the tail requires $0<g<1/J$ and $g\to0$ as $J\to\infty$, which selects
$g=[(1+\gamma+J)-\sqrt{(1+\gamma+J)^2-4\gamma}]/(2\gamma)$. Define the normalized response

$$
 f_\gamma(J)=J\thinspace m_\gamma(-J)=\int\frac{J}{J+t}\thinspace d\mu_\gamma(t),
$$

with $\mu_\gamma$ the $e_0$ spectral measure of $T_\gamma$. With $u=\gamma g$ the first relation gives $u=1+J-J/f_\gamma$, so $u-1-J=-J/f_\gamma$. The tail equation $u^2-(1+\gamma+J)u+\gamma=0$ becomes $u(u-1-J)=\gamma(u-1)$, that is $-uJ/f_\gamma=\gamma(J-J/f_\gamma)$, hence $u=\gamma(1-f_\gamma)$. Equating the two expressions for $u$ and multiplying by $f_\gamma$:

$$
 \gamma f_\gamma^2+(J+1-\gamma)f_\gamma-J=0,\qquad
 f_\gamma(J)=\frac{-(J+1-\gamma)+\sqrt{(J+1-\gamma)^2+4\gamma J}}{2\gamma}.
$$

The branch is fixed by $g\to0$, i.e. $f_\gamma\to1$ as $J\to\infty$. The same quadratic is the Stieltjes equation of the Marchenko–Pastur law of ratio $\gamma$ [Marchenko–Pastur 1967; Bai–Silverstein 2010, Ch. 3], whose transform $s(z)=\int(t-z)^{-1}d\mu$ obeys $\gamma z s^2+(z+\gamma-1)s+1=0$; substituting $s=f/J$, $z=-J$ reproduces the quadratic above. A Stieltjes transform determines its measure, so

$$
 d\mu_\gamma(t)=\max\negthinspace \left(0,1-\tfrac1\gamma\right)\delta_0
 +\frac{\sqrt{(t-a_\gamma)(b_\gamma-t)}}{2\pi\gamma t}\thinspace \mathbf 1_{[a_\gamma,b_\gamma]}\thinspace dt,
 \qquad a_\gamma,b_\gamma=(1\mp\sqrt\gamma)^2 .
$$

Its first three moments are $\langle e_0,e_0\rangle=1$, $\langle e_0,T_\gamma e_0\rangle=1$ and $\|T_\gamma e_0\|^2=1+\gamma$.

**Zero atom and edge mode.** $\ker T_\gamma=\ker D_\gamma^\dagger$. The equation $D_\gamma^\dagger a=0$, in components $a_n+\sqrt\gamma\thinspace a_{n+1}=0$, gives $a_n=a_0(-1/\sqrt\gamma)^n$, square summable iff $\gamma>1$ (the SSH edge mode on sublattice $A$ for $w>v$). Normalizing, $|a_0|^2=1-1/\gamma$, which is $\mu_\gamma(\{0\})$, the atom in the formula above.

### Three regimes

| Regime | Interior band of $T_\gamma$ | Zero atom | $f_\gamma(J)$, $J\downarrow0$ | $1-f_\gamma(3/4)/f_\gamma(2)$ |
|---|---|---|---|---:|
| $\gamma<1$ (shown $\gamma=1/2$) | $[(1-\sqrt\gamma)^2,(1+\sqrt\gamma)^2]$, gapped | none | $J/(1-\gamma)+O(J^2)$ | 0.287305 |
| $\gamma=1$ | $[0,4]$, gapless | none | $\sqrt J-J/2+J^{3/2}/8+O(J^{5/2})$ | 0.223101 |
| $\gamma>1$ (shown $\gamma=2$) | $[(\sqrt\gamma-1)^2,(\sqrt\gamma+1)^2]$ | $1-1/\gamma$ | $1-1/\gamma+O(J)$ | 0.131565 |

The forms at small $J$ follow from the closed root: for $\gamma\ne1$ the square root at $J=0$ equals $|1-\gamma|$. At $\gamma=1/2$ the response is exactly $f_{1/2}(3/4)=1/2$. The script reproduces each tabulated value by direct integration of the density plus atom, and by the spectral measure of a 401-site truncation; the edge-mode boundary weight equals $1-1/\gamma$ to $10^{-12}$ for $\gamma=2,4$.

### Equivalent positive chain and agreement with the de Vries integral

Since $T(T+J)^{-1}=D(D^\dagger D+J)^{-1}D^\dagger$ and $D_\gamma^\dagger e_0=e_0$,

$$
 f_\gamma(J)=1-\langle e_0,(D_\gamma^\dagger D_\gamma+J)^{-1}e_0\rangle ,
$$

with $D_\gamma^\dagger D_\gamma$ the uniform Jacobi matrix (diagonal $1+\gamma$, off-diagonal $\sqrt\gamma$). Relabel the sites of $D^\dagger_\gamma D_\gamma$ as $n=1,2,\ldots$ and flip $u_n\to(-1)^nu_n$. Then $f_\gamma$ is the boundary Schur complement of the positive quadratic form

$$
 E_\gamma[u]=|u_0-u_1|^2+\sum_{n\ge1}|u_{n+1}-\sqrt\gamma\thinspace u_n|^2+J\sum_{n\ge1}|u_n|^2 ,
$$

because $|u_0-u_1|^2$ supplies the entries $1,-1$ at the boundary and the bulk links supply diagonal $\gamma$ at site 1, $1+\gamma$ beyond it, and off-diagonal $-\sqrt\gamma$. So $f_\gamma(J)$ is the static boundary stiffness of a chain with a unit boundary link and bulk links twisted by $\sqrt\gamma$. At $\gamma=1$, $E_1$ is the half-line potential of the chain of §1, $f_1=x_+$, and $\rho_1(t)=\sqrt{(4-t)/t}/(2\pi)$ is the density of the de Vries integral representation in §6. The resolvent response, the chain stiffness and the integral representation coincide there.

At $J=0$ the zero-energy profile is $u_1=u_0$, $u_{n+1}=\sqrt\gamma\thinspace u_n$. It is square summable for $\gamma<1$, constant (marginal) at $\gamma=1$, and growing for $\gamma>1$, where the half-line infimum is $f_\gamma(0)=1-1/\gamma$. The atom of $T_\gamma$ and the nonzero $J=0$ stiffness of $E_\gamma$ are the same quantity.

### Finite chains and the order of limits

Truncate to $N+1$ interior sites with a free far end:
$E_{\gamma,N}=|u_0-u_1|^2+\sum_{n=1}^{N}|u_{n+1}-\sqrt\gamma u_n|^2+J\sum_{n=1}^{N+1}|u_n|^2$. This equals the square truncation $T_{\gamma,N}=D_ND_N^\dagger$ on sites $0,\ldots,N$, i.e. the SSH chain $A_0,\ldots,B_N$ of $2N+2$ sites (checked to $10^{-14}$ in the script). The profile $u_n=\gamma^{(n-1)/2}u_0$ has zero energy at $J=0$ for **every** $\gamma$. Hence $F_{\gamma,N}(0)=0$ and, by the envelope theorem,

$$
 F_{\gamma,N}'(0)=\sum_{n=1}^{N+1}|u_n/u_0|^2=\sum_{k=0}^{N}\gamma^k
 =\langle e_0,T_{\gamma,N}^{-1}e_0\rangle=\|D_N^{-1}e_0\|^2 ,
$$

using $D_N^{-1}e_0=\sum_{k=0}^N(-\sqrt\gamma)^ke_k$. Every finite chain has a linear onset. The regimes separate only as $N\to\infty$: the slope tends to $1/(1-\gamma)$ for $\gamma<1$; it equals $N+1$ at $\gamma=1$, where the crossover to $\sqrt J$ occurs at $N\sqrt J\sim1$ (the $\alpha\tanh\alpha$ layer of §7); and it grows like $\gamma^N$ for $\gamma>1$, where the response rises to $1-1/\gamma$ within $J\lesssim\gamma^{-N}$. In that case $T_{\gamma,N}$ has an exponentially small eigenvalue ($\det D_N=1$, so it stays positive) that becomes the atom. A finite-chain onset test at $\gamma=1$ therefore needs $J\gg N^{-2}$.

### A continuous source: the kinetic scan

The $SU(2)$ Casimirs are $J=s(s+1)\in\{0,3/4,2,15/4,\ldots\}$, so the region $0<J<3/4$ that distinguishes $\sqrt J$ from $J/(1-\gamma)$ is absent from the spectrum of $C$. The interior kinetic coefficient $\varepsilon$ supplies a continuous variable at fixed $J$. With the kinetic terms of §1 and the links of $E_\gamma$, the inverse boundary propagator is proportional to $f_\gamma(J-\varepsilon z)-z$, because the interior momentum term shifts the interior diagonal by $-\varepsilon z$. With $t=J-\varepsilon z$ the light pole and residue are

$$
 z=f_\gamma(t),\qquad (\gamma-\varepsilon)z^2+(J+1-\gamma+\varepsilon)z-J=0,\qquad
 Z=\frac{1}{1+\varepsilon f_\gamma'(t)},\qquad \frac{\partial\log z}{\partial\log\varepsilon}=Z-1 .
$$

The quadratic follows by substituting $t=J-\varepsilon z$ into the quadratic for $f_\gamma$; at $\gamma=1$ it is the half-line pole equation $(1-\varepsilon)z^2+(J+\varepsilon)z-J=0$. For $\gamma\le1$ the map $\varepsilon\mapsto t$ decreases continuously from $J$ to $0$, so measured pairs $(\varepsilon,z)$ trace the response curve as $(t,f_\gamma(t))=(J-\varepsilon z,z)$ on $(0,J]$. At large $\varepsilon$, $z=J/\varepsilon+O(\varepsilon^{-2})$ in both regimes, with

$$
 \gamma<1:\ t\simeq\frac{(1-\gamma)J}{\varepsilon},\quad Z\simeq\frac{1-\gamma}{\varepsilon};\qquad
 \gamma=1:\ t\simeq\frac{J^2}{\varepsilon^2},\quad Z\simeq\frac{2J}{\varepsilon^2}.
$$

The residue exponent $d\log Z/d\log\varepsilon\to-1$ or $-2$ is the onset observable available at a single Casimir. For $\gamma>1$ the interior continuum of the kinetic chain is $[(J+(\sqrt\gamma-1)^2)/\varepsilon,(J+(\sqrt\gamma+1)^2)/\varepsilon]$. The function $f_\gamma(J-\varepsilon z)-z$ decreases on $0\le z\le(J+(\sqrt\gamma-1)^2)/\varepsilon$, and at the band edge the tail resolvent equals $1/\sqrt\gamma$, so $f_\gamma=1-1/\sqrt\gamma$ there. An isolated light pole below the continuum exists iff

$$
 \varepsilon<\varepsilon_c=\frac{J+(\sqrt\gamma-1)^2}{1-1/\sqrt\gamma},
 \qquad \varepsilon_c(\gamma=2,J=3/4)=3.146447 .
$$

Above $\varepsilon_c$ no isolated level lies below the band; at $\varepsilon=2\varepsilon_c$ the script finds the largest boundary weight on a level above the band. The script compares the half-line formulas with 40000-site kinetic chains at $J=3/4$: poles agree to $10^{-10}$, $\varepsilon Z/(1-\gamma)=1.0025$ at $\gamma=1/2$ and $\varepsilon^2Z/(2J)=1.0011$ at $\gamma=1$ for $\varepsilon=1000$, and the $\gamma=2$ light level disappears between $0.99\varepsilon_c$ and $1.01\varepsilon_c$. The far free end of a $\gamma>1$ chain carries a second localized mode with zero boundary weight. In the $J=0$ sector the half-line has a massless pole with residue $Z(0)=(1-\gamma)/(1-\gamma+\varepsilon)$ for $\gamma<1$, residue zero at $\gamma=1$ (the finite-chain value $1/(1+N\varepsilon)$ requires the joint limit of §4), and no massless pole for $\gamma>1$.

### Constraints from the two assigned Casimirs

At $\varepsilon=0$ the family predicts $R(\gamma)=1-f_\gamma(3/4)/f_\gamma(2)$. A scan finds $R$ strictly decreasing on $0.05\le\gamma\le5$, with $R'(1)=-0.117422$. The pole input $s^2_{\rm pole}=0.2231768\pm0.0002608$ (Sec. III, PDG 2025) then gives

$$
 \gamma_{\rm fit}=0.99936\pm0.00222 .
$$

The PDG 2026 input $s^2_{\rm pole}=0.2233064\pm0.0001550$ (Sec. III, updated 16 December 2026) gives $\gamma_{\rm fit}=0.99825\pm0.00132$ to first order in $\gamma-1$ with the slope $R'(1)$; the same linearization reproduces the 2025 value above.
Given the Casimir assignment, the measured angle fixes the aspect ratio within 0.2% of the equal-hopping point; the PDG 2026 value lies 1.3 standard deviations below one. With an interior kinetic coefficient the half-line pole depends on $\gamma-\varepsilon$ only (§5), so the fit determines $\gamma-\varepsilon=0.99825\pm0.00132$ (PDG 2026); the residue separates the two parameters. The angle determines the single fit parameter. The $J=0$ sample imposes the inequality $\gamma\le1$ (vanishing photon response). A test of the onset needs a second datum: the residues $Z_W,Z_Z$ after a current normalization, the residue exponent under a kinetic scan, or the static second moment $\|T_\gamma e_0\|^2=1+\gamma$. The boundary measure of the kinetic chain has moments $1$ and $1+1/\varepsilon$ for every $\gamma$, since only the unit boundary link touches $e_0$; its third moment $1+2/\varepsilon+(1+\gamma+J)/\varepsilon^2$ is the first one that depends on $\gamma$.

### Exchange symmetry of the terminated system

1. **Bulk bond exchange.** A one-site translation maps the bulk with bonds $(v,w)$ to the bulk with bonds $(w,v)$, so the exchange is a symmetry of the bulk for every $\gamma$; on the half-line it changes the termination. The swapped termination has $D'=\sqrt\gamma I+S$ and $D'D'^\dagger=\gamma\thinspace T_{1/\gamma}$. After normalizing the boundary first moment to one, its measure is $\mu_{1/\gamma}$ and its response is $f_{1/\gamma}$ (checked numerically). The exchange therefore acts on the terminated family as $\gamma\mapsto1/\gamma$, the Marchenko–Pastur $n\leftrightarrow p$ duality, mapping the gapped regime to the edge-mode regime. Requiring the normalized response to be the same for both terminations selects $\gamma=1$: the atoms $\max(0,1-1/\gamma)$ and $\max(0,1-\gamma)$ agree only at $\gamma=1$. This requirement compares two different boundary couplings, so it is an added postulate about the boundary.
2. **Symmetries at fixed boundary field.** Reality of the hoppings, the chiral symmetry $\Gamma$, positivity $T_\gamma=D_\gamma D_\gamma^\dagger\ge0$, phase rotation of the fields, unit-cell translation of the bulk, unit norm of $e_0$ and the unit boundary link $\langle e_0,T_\gamma e_0\rangle=1$ hold for every $\gamma>0$. The unequal-hopping models $\gamma\ne1$ satisfy every symmetry imposed on the terminated action with the measured boundary field held fixed.
3. **Finite reflection.** A chain $A_0,B_0,\ldots,A_N$ of $2N+1$ sites has bond sequence $(v,w,\ldots,v,w)$; reflection reverses it, so this interval is reflection symmetric iff $v=w$. A chain $A_0,\ldots,B_N$ of $2N+2$ sites has $(v,w,\ldots,w,v)$ and is reflection symmetric for every $\gamma$. The odd interval carries a chiral zero mode with weight $(1-1/\gamma)/(1-\gamma^{-(N+1)})$ at $e_0$, equal to $1/(N+1)$ at $\gamma=1$. Reflection therefore selects equal hoppings only for an interval with two identical $A$-type ends, and it exchanges the measured boundary site with the far end.

### Selector conclusion

In the Marchenko–Pastur/SSH family, $\gamma<1$ is gapped with a linear onset, $\gamma=1$ is gapless with the de Vries square-root onset, and $\gamma>1$ carries an edge mode whose atom makes the $J\downarrow0$ response nonzero. The square-root onset selects $\gamma=1$ uniquely in this family; vanishing response at $J=0$ selects only $\gamma\le1$; the measured angle with the assigned Casimirs fixes $\gamma=0.99825\pm0.00132$ (PDG 2026), a value 1.3 standard deviations below one. No symmetry of the half-line terminated action with fixed boundary field selects $\gamma=1$. The two selectors identified here are (i) a reflection of a finite interval with two identical boundary ends, and (ii) an onset observable such as the residue exponent under a kinetic scan or the second boundary moment. Section 11 supplies a third criterion using a diagonal gauge current at two sites. A physical completion still has to justify the endpoint strengths. References: Su, Schrieffer and Heeger, Phys. Rev. Lett. 42, 1698 (1979); Asbóth, Oroszlány and Pályi, [arXiv:1509.02295](https://arxiv.org/abs/1509.02295), ch. 1; Marchenko and Pastur, Math. USSR Sb. 1, 457 (1967); Bai and Silverstein, *Spectral Analysis of Large Dimensional Random Matrices* (Springer, 2010).

## 10. Scope and the independent source data

Sections 3–8 give pole positions (§§3, 5), weights and residues (§§3, 4, 7, 8) and both limit orders (§4, §7) for a sequence of finite positive chains, all from one action. The result serves as a free boundary-field benchmark. The following data lie outside the theorem and remain open:

1. **Link/coefficient ratio.** With link coefficient $a>0$ and interior coefficient $bC$ the static response is $a\thinspace f((b/a)J)$. The overall factor is absorbed into $\mu^2$; the shape parameter $b/a=1$ gives the de Vries function. The source must also explain the absent boundary $C$ term and the kinetic hierarchy $N^2\varepsilon_N\to0$. The bulk link twist $\sqrt\gamma$ of §9 is a second shape parameter, fixed at $\gamma=1$.
2. **Gauge generator.** A zero eigenvalue of $C$ supplies a normalized massless quadratic mode. Its identification with the photon requires a $U(1)_{\rm em}$ generator, the charge lattice and vector gauge invariance.
3. **Current normalization.** The residues $Z_J$ and the measure $\nu^J$ are boundary-field quantities. Comparison with W/Z data requires the map from the physical currents to $q$, after generator normalization, and separate radiative and complex-pole matching; the free theory has zero widths.
4. **Electroweak assignment.** The samples $J_W=3/4$, $J_Z=2$, the Higgs mechanism and the vacuum ray are supplied data. A common scale $\mu^2(v)\propto v^2$ keeps a single radial deformation at the quadratic level; the heavy-mode bound is stated at fixed $\mu>0$ and is not uniform through $\mu=0$.
5. **Two-channel target.** The signed $Q(J)$ lies outside this model's positive mass spectrum; its quadratic reappears as the boundary transfer equation (§6). The positive-Schur obstruction in `family/IDEAS.md` §§2–3 concerns the full signed mass-matrix target with its stated hypotheses.
6. **Interactions and towers.** Radiative stability of $\varepsilon_N$, interaction strengths after canonical normalization, and the surviving Casimir representations need a completed theory. The Gaussian construction makes no ultraviolet-completion claim.

**Relation to the static constructions.** The [difference of energies](../family/kkorchestra/notes/Relative_Gain_Source_Action_Admission_Test.md) gives $Q(J)$ as a signed static matrix. A single mixing term alone leaves the second diagonal entry open. The half-cylinder Dirichlet-to-Neumann map of [N9](../family/IDEAS.md#3-closed-routes) supplies $\sqrt C$. The flat-chain countertest of [N8](../family/IDEAS.md#3-closed-routes) concerns the operator with diagonal $(0,-J,-J,\ldots)$ and hopping $\sqrt J$, and its conclusion holds for that operator. For the present chain, the boundary stiffness is $f(C)$ itself, and the pole equation $z=F_N(J-\varepsilon z)$ retains the momentum dependence of the eliminated sector, so the light pole, its residue and the heavy poles are poles of the same positive action.

References: R. L. Schilling, R. Song and Z. Vondraček, *Bernstein Functions: Theory and Applications*, 2nd ed. (de Gruyter, 2012); M. Kwaśnicki and J. Mucha, J. Evol. Equ. 18, 1341 (2018), [arXiv:1707.02475](https://arxiv.org/abs/1707.02475).

## 11. Electroweak currents at both ends

The [diagonal electroweak link construction](electroweak_chain_sources.md) supplies a common photon generator and independently normalized endpoint probes. Their transverse exchange measures the product of the bulk link twists. For fixed homogeneous hopping, a nonzero limiting charge and subexponentially growing endpoint strengths force equal hopping. The same note gives an unequal-hopping gauge countermodel, the exact single-irrep obstruction from the neutral current, and a doublet-plus-quartet realization with matched scalar VEVs.

## 12. A single-trace continuum realization

[Appendix E](../manuscript/sections/F_lens_poles.tex) constructs smooth warped metrics on an interval times a round lens space. The transverse mass form is positive on every member of the sequence. Its lowest eigenvalue approaches the radical for bounded sets of Casimirs. The comparison with §3 here is at fixed angular degree. Each smooth metric has a strictly positive lower bound on the angular energy per unit kinetic weight, which precludes uniform convergence on an unbounded angular spectrum. A boundary kinetic measure emerges by concentration of the bulk volume. The limiting metric is singular.

The choice of flat connection selects the first charged and first massive neutral levels, and their overlap predicts a further charged vector in the WZ channel. The [tree interaction test](../manuscript/sections/F_lens_poles.tex#L200) is independent of fitting a scale to either measured mass.
