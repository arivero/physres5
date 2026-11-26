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
