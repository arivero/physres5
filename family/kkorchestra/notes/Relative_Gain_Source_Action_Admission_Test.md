# Relative Gain Source Action Admission Test

Date: 2026-06-01.

Status: exact algebra plus admission test for the surviving signed-source route in the
no-priori De Vries programme.

## Purpose

The active route needs a source action whose second variation gives a retained response block
with:

```text
mixed term:          <q,P^*p>,
response stiffness: <p,P P^* p>,
coefficient ratio:  c=beta/alpha^2,
```

while `P` and its multiplier are computed elsewhere from the named branch, boundary, group, or
finite operator.  The algebraic source shape has now been isolated:

```text
relative gain = mismatch before response - mismatch after response.
```

This note records the exact calculation and the conditions under which it can count as a source
action rather than an imposed subtraction.

## Exact Algebra

Let

```text
q in E,
p in F,
h=P^*p in E,
```

with one Hilbert or finite trace norm on `E`.  Define the positive mismatch energy:

```text
E_mis(q,p) = (tau/2) ||q-P^*p||_E^2.
```

The relative gain is:

```text
G(q,p) = E_mis(q,0) - E_mis(q,p).
```

Expansion gives:

```text
G(q,p)
  = tau Re <q,P^*p>_E
    - (tau/2) <p,P P^*p>_F.
```

Thus the Hessian in the retained variables has:

```text
overall factor tau,
mixed entry P^*,
response stiffness P P^*.
```

After the overall factor `tau` is separated as the physical scale, the normal-form convention is:

```text
alpha_norm=1,
beta_norm=1,
c=1.
```

The coefficient comes from the same squared norm in the first and second variations of
`E_mis`.  No representation multiplier has entered this calculation.

## Singular pair, scale and elimination

For a singular pair $Pu_j=s_jv_j$, $P^\dagger v_j=s_j u_j$ with unit
vectors, write $J_j=s_j^2=x_0 C_2(j)+\sigma_j$. Consider

$$
H=\begin{pmatrix}0&\alpha P^\dagger\\ \alpha P&-\beta PP^\dagger\end{pmatrix},
\quad K_j=\alpha^2J_j,\qquad c=\beta/\alpha^2 .
$$

Away from $\lambda=-\beta J_j$, the second amplitude is
$\alpha(\lambda+\beta PP^\dagger)^{-1}Pu$. Substituting it into the
first equation gives $\alpha^2P^\dagger(\lambda+\beta PP^\dagger)^{-1}Pu=\lambda u$.
On the singular pair,

$$
\lambda=\frac{\alpha^2 J_j}{\lambda+\beta J_j}
       =\frac{K_j}{\lambda+c K_j},\qquad
\lambda^2+\beta J_j\lambda-\alpha^2J_j=0 .
$$

For positive root $a_j$ and negative magnitude $b_j$ one obtains
$a_j^2/(1-ca_j)=K_j=b_j^2/(1+cb_j)$. The sign of the denominator
therefore depends on the branch. For $\sigma_j=0$ and $\beta x_0>0$
use $X=\lambda/(\beta x_0)$. The shape in $X^2+C_2 X-r C_2=0$ depends
only on $r=\alpha^2/(\beta^2x_0)$. With a free mass scale the unit
shape fixes one condition. Requiring $c=1$ and $\alpha^2x_0=1$
separately also fixes the unit. This is the [scale correction](https://github.com/arivero/physres5/issues/12).

## Weighted Norm Version

If the source mismatch norm is weighted by a positive operator `W_E` on `E`,

```text
E_mis(q,p) = (tau/2) ||W_E^(1/2)(q-P^*p)||^2,
```

then the same calculation gives:

```text
G(q,p)
  = tau Re <q,W_E P^*p>
    - (tau/2) <p,P W_E P^*p>.
```

The same block appears with the weighted adjoint convention.  The named operator under test
becomes the weighted map, and the coefficient relation survives because the same `W_E` appears
in both entries.

Failure occurs if the unpatched baseline uses a different norm `B_E`:

```text
(tau/2)||B_E q||^2 - (tau/2)||W_E^(1/2)(q-P^*p)||^2.
```

Then a `q-q` entry remains unless `B_E^*B_E=W_E`.  The source no longer has the retained
two-field normal form.

## Response Kinetic Normalization

The relative gain computes the response stiffness.  The response kinetic norm still has to be
read from the same source package or from a separately justified trace metric:

```text
||p_r||_kin^2 = m_r(u) |p_r|^2.
```

On a retained singular sector, canonical normalization gives:

```text
K_r^can = K_r(u)/m_r(u).
```

The route survives only when `m_r(u)` is common across the compared sectors, or when the source
computes a controlled correction.  If the kinetic norm of `p` is the image norm
`||P^*p||^2`, the multiplier collapses to one on every nonzero retained sector.

## Admission Criteria

A relative-gain block can enter the active derivation only if one of the following source
origins is written before the comparison:

```text
1. boundary/interface effective action difference between unpatched and patched configurations;
2. finite trace source principle whose observable is the response improvement;
3. constraint or saddle action where G is the unreduced quadratic form and stability is supplied
   by other fields;
4. determinant or gluing source whose second variation is the graph-distance improvement.
```

In each case the source has to provide the baseline, patched norm, response field, and response
kinetic norm in the same convention.

The following constructions do not pass admission:

```text
choosing the relative sign only to cancel the q-q entry,
adding a free counterterm to tune beta,
using a positive mismatch energy as the final Hessian,
integrating out p before reading the retained spectrum,
choosing P after the desired multiplier is known,
using image stiffness as the kinetic norm of p.
```

## Proargument

The strongest current chain is:

```text
unitary branch or trace norm
  -> one mismatch energy E_mis(q,p),

source computes response improvement
  -> G=E_mis(q,0)-E_mis(q,p),

same squared norm
  -> mixed term and P P^* stiffness with unit coefficient ratio,

separate common response kinetic norm
  -> multiplier survives canonical normalization,

named group-action or boundary operator
  -> mu_r and shifts are computed independently.
```

Together with the KK covariant-derivative normalization result, this gives a coherent route:
ordinary KK symmetry can protect the dimensionless group-action multiplier, while a relative
source can protect the signed coefficient.

## Counterargument

The route still lacks the physical source.  A finite or boundary model that contains only the
positive mismatch energy supplies stabilization and branch selection, not the retained signed
block.  A model with an independent image-stiffness term changes the coefficient.  A model whose
response norm equals image stiffness erases the multiplier.  Any of those outputs deletes the
candidate from the De Vries derivation while leaving any non-De-Vries constraint it computes.

## Repair Tests

For the next source proposal, record:

```text
E_mis(q,p) from the parent action,
E_mis(q,0) from the same parent action,
whether the effective observable is a gain, a constraint, or a positive energy,
the norm used in both terms,
the retained response field p,
the response kinetic coefficient m_r(u),
the p-p stiffness operator M,
any independent image-stiffness term,
the named P and computed multiplier mu_r,
the shifts sigma_r^can.
```

Accept the coefficient part only if the source gives the relative gain with one norm and no
independent image term.  Accept the De Vries comparison only after the named operator and
response kinetic quotient have also been computed.

## Ledger Consequence

The algebraic part of the relative-gain route is now settled:

```text
relative gain with one mismatch norm
  -> M=P P^*,
  -> unit coefficient ratio in the signed block.
```

The physical-source part remains open.  The active search therefore narrows to finding a D5,
D6, D7, Calderon, finite trace, determinant, or branch-interface action that naturally computes
that relative gain and its response kinetic norm.

## D6 source data

The following table condenses the [June support record](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkorchestra/notes/DeVries_Current_Source_Status_Audit.md#L24-L51)
for the folded collar. The original workspace contained roughly 200 further
notes. Statements whose proofs were absent from the imported collection
remain conditional. Each row specifies a quantity needed to compare two
models with the same observables.

| Source or test | Data and consequence |
|---|---|
| Mismatch and branch release | One norm yields the mixed term, $M=PP^\dagger$ and unit ratio. A branch graph can supply the control variable. The release observable still requires an action interpretation. |
| Fixed control and compliance | Retain $p$ at fixed $q$. Relaxing other stable variables supplies a positive Schur weight $W$. The signed observable is the difference $S_{\rm eff}(q,0)-S_{\rm eff}(q,p)$. |
| Folded collar | Geometry specifies $x,T_B,L_B,\Lambda_B$. The response map $P_B$, trace norm $m_B$ and $\gamma_B$ require normalization. The target is $C_B/A_B$ or a finite $\kappa_B$. |
| Finite geometry | Real structures, inner fluctuations, finite wall modules and spectral-action coefficients can encode these data. A common trace must give the wall covariance and response norm. |
| Angular capacity | For monodromy $\mu_\delta>0$ the regular disk supplies $\kappa_{\rm ang}=2\pi a_B^\perp\mu_\delta$. The regular angular-neutral mode has zero capacity. |
| Character of the mismatch | The spinor/link eta data have an angular shift. The usual bosonic associated trace has $\rho_h(G_B^2)=+1$, with $E_j=V_j$, $F_j=V_j\otimes A$. The character of $h$ needs a bosonic construction. |
| Twisted trace | Derive the flat line $L_\delta$ from a trace bundle, fixed locus, induced action, finite module or normal gradient. Tensoring both traces by a unit line in a product metric preserves the vertical multiplier and kinetic norms. |
| Twisted quotient | $q_{\rm tw}=2\pi a_B^\perp\mu_\delta\gamma_B^2$. The normal gradient coefficient and soft-wall residuals must use the same D6 trace as $\gamma_B$. |
| Principal symbol | Round covariance and the cone angle constrain the symbol. Compute the absolute stiffness $\tau_z h_z$ from the wall action. |
| Normalization changes | Changes in angular measure, sheet counting or realification require simultaneous recomputation of $P_B,m_B,\gamma_B,\kappa_{\rm ang}$. Common trace rescaling leaves $q_B=\kappa_B\gamma_B^2$ invariant. |
| Soft wall | The Schur factor is $q_B/(1+\epsilon_r)$, $\epsilon_r=\kappa_B/\lambda_r$. Test small $\epsilon_r$ and the difference of the residual shifts $\sigma_2^{\rm can}-\sigma_1^{\rm can}$ against the separation $\mu_2-\mu_1=5/4$. |
| Boundary response | For the scalar collar multiplier $\ell>0$, compare $\ell$, $\ell\coth(T_B\ell)$ and $\ell\tanh(T_B\ell)$ on a half-line, a Dirichlet cap and a Neumann cap. A short Dirichlet cap also needs $T_B,Q_B,\kappa_B,q_B$ and sector shifts from the source. |
| Logarithmic core | For $T_B=\log(R/\rho)\to\infty$ the regular angular-neutral core has zero softness. A finite coefficient needs a cap, endpoint term, finite module, twist or a running boundary rule. |
| KK and custodial tests | Round inertia and normalized generators allow $\gamma_B^2=1$ after extracting the common scale. The single-doublet condition $\rho=1$ tests the vacuum independently. |
| D5/D7 matching | Compare trace conventions, electromagnetic periods, flat lifts and roundness on $S^5\times S^2$ and the projective Hopf fibre. Check $L_\delta$ against the D5 lens and D7 metric after computing $\rho_h(G_B^2),a_B^\perp,A_B,\kappa_B$ on D6. |

### Data required before comparison

At $B_4=\pi^{-1}(\mathbb{RP}^2)$ identify the mismatch $h$, retained
response $p$ and relaxed collar, layer or wall variables $x,z$. Specify
$P_B$, the finite covariance $A_B$, $m_B$, $\gamma_B$, the round
coefficient $\kappa_B$ and the sector-dependent shifts $\delta_r$.
The archive lists the following alternative ways to compute the same data.

- A branch-local source with Hessian $H_B$ and coupling $J_B$ gives
  $A_B=J_B H_B^{-1}J_B^\dagger$. A compliance calculation also specifies
  the fixed control, $S_{\rm eff}$ and $W_B$.
- For a smoothing layer derive the thickness $\ell_B$, density and
  endpoint condition. For a dynamical wall specify $z_B,K_B,E_B,L_z$
  and the Schur complement. A finite module needs the two trace spaces,
  $Z_B,K_F,L_F,E_F,P_F,m_F$.
- For relative determinants give $L_B(h)$, its two variations $V_1,V_2$,
  sign, counterterm convention $A_{\rm ct}$ and positive round covariance
  $A_{\rm det}$. A boundary triple needs $\Gamma_0,\Gamma_1,R_{\rm def},
  \Theta_R$ and the finite logarithmic Weyl prescription.
- An induced metric construction needs a map $h\mapsto\delta g_B$ and
  $E_{\rm ind}$. Gravity or fixed-locus twists require the shape map or
  $z_{\rm tw},K_{\rm tw},E_{\rm tw},L_{\rm tw}$. A gauge realization needs
  a Yang–Mills or finite defect coupling, or a constraint current $J_B$,
  its kernel $L_G$, the release sign and response norm.

Each alternative must compute $A_B$ or $\kappa_B$ before fitting the pole
ratio. The endpoint charge, flat character, $\gamma_B$, isotropy and
custodial tests can then use that same choice.
