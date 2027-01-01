# N9 — The D5–D6–D7 ladder under Option B: the electroweak alternation

Date: 2026-06-11.

With colour on the base, the specified isometry algebras have ranks
3, 2 and 3 along the D5, D6, D7 ladder. The geometric circle candidate
for hypercharge occurs on D5, the geometric weak rotations on D7.
At D6 two bundle characters remain. A transition that keeps physical
electroweak currents needs a mechanism for their gauge bosons.

Use [the metric conventions](../SUMMARY.md), [Hopf correspondence](../../kkorchestra/out/D6_FERMION_BRIDGE.md#hopf-correspondence)
and [lift and charge calculation](2026-06-11-option-b-hypercharge-locus-and-matter.md#lift-isometries-and-scalar-harmonics).

## 1. Ladder data (cited)

- D7: SO(3) → X_{1,1} = SU(3)/U(1)_{1,1} → CP².
- D6: S² → Y_6 = X_{1,1}/SO(2) ≅ SU(3)/T² → CP²; fermion bridge twists:
  base spin^c flux n (base index: ind D_n = (n²−1)/8), vertical monopole
  degree r. For r = 1 the fibre kernel has rank two. Its direct image is a [bundle over the plane](../../kkorchestra/out/D6_FERMION_BRIDGE.md#direct-image-of-the-weak-fibre).
- D5: M_5(n) = S(O(n)) → CP², the unit circle bundle of the hypercharge
  line; M_5(n) ≅ S⁵/Z_n for n > 0; n = 1 is the Hopf S⁵.
- Circle relations: S¹ = T²/U(1)_{1,1} → X_{1,1} → Y_6 (D6→D7 restoration);
  the proposed D6→D5 transition changes the bundle to the O(n) circle. A topology-changing mechanism is open.

## 2. The two circles inside T²

Expansion block.
- T² ⊂ SU(3) = the diagonal torus, spanned by H8 = diag(1,1,−2) (the
  U(1)_{1,1}/hypercharge direction, T1) and H3 = diag(1,−1,0) (the
  isotropy-SU(2) Cartan; under Option B the weak T₃ axis after the fibre
  identification). B-orthogonal: tr(H8·H3) = 1−1+0 = 0.
- D7 quotients by U(1)_{1,1} only: the H3-circle survives into the coset and
  generates the fibre SO(3)'s Cartan — geometric, gauged. The Y-circle is
  the isotropy — a character of the lift.
- D6 quotients by all of T²: both circles are isotropy — both flux.
- D5 keeps the O(n)-phase circle as the FIBRE of M_5(n): the Y-circle is
  geometric there; the weak directions are gone (the S² collapsed).
- On D7 the pullback of $\mathcal O(n)$ has character $2n$ under
  $H_8$. Odd characters are intrinsic to the link. At D5 the circle
  of $\mathcal O(n)$ has its own primitive period.

## 3. Per-rung gauge content

The table counts vectors from continuous isometries, up to finite quotients.

| Rung | Isometry (identity component) | Hand derivation | Option-B gauge content | rank |
|---|---|---|---|---|
| D7 X_{1,1} | SU(3)×SO(3) | Right factor = N(U(1)_{1,1})⁰/U(1)_{1,1} = U(2)/Z = SO(3) by the normalizer calculation | colour + weak; Y flux | 3 |
| D6 Y_6 | SU(3) | N(T²)⁰ = T²: any X ∈ su(3) normalizing t² preserves each root space; ad(t²) is nondegenerate on every root direction, so X ∈ t². Right factor T²/T² = trivial; Weyl group finite. (Maximality of SU(3) as the full isometry of a generic invariant metric: asserted on this normalizer evidence, no independent citation located — flagged; the rank-2 row would survive any finite or rank-preserving enhancement) | colour only; Y AND weak flux (n, r) | 2 |
| D5 M_5(n) | U(3)/Z_n (n>2; at n=1 the full SO(6), n=2 larger than U(3)/Z₂ — both still rank 3) | the round S⁵ ⊂ C³ has Isom = SO(6); for n>2 the centralizer of the deck scalar rotation z·1 (z ≠ z̄) in SO(6) is U(3); quotient acts as U(3)/Z_n. Contains SU(3)×U(1)_Y up to finite quotient: the U(1) factor IS the fibre/O(n)-phase circle | colour + hypercharge; weak absent | 3 |

The electroweak and colour factors together require rank four.
The indicated geometric actions have rank at most three. At $n=2$
the antipodal map commutes with the full rotation group, giving
$SO(6)/\{\pm1\}$ for the identity component.

## 4. The electroweak alternation theorem

| Rung | Y-circle | weak (T₃/SO(3)) |
|---|---|---|
| D5 | **geometric — gauged U(1)_Y** | absent (flux memory r at best) |
| D6 | flux (n) | flux (r) |
| D7 | line character $m$ | **geometric — gauged SO(3)** |

**On no rung are both electroweak directions geometric.** The D5 ↔ D7
transition through D6 exchanges the geometric and flux roles of the two EW
Cartans, with D6 the fully-fluxed middle where both are indices and only
colour is dynamical. Proof = rows of §3 plus §2's circle bookkeeping. ∎

Two readings:
- Option-A comparison: under A the whole EW pair sits inside the base SU(3),
  hence is gauged at every rung — and colour is absent at every rung. The
  alternation is the Option-B face of one and the same rank ceiling; the
  flip relocates the deficit, never removes it.
- The fermion bridge proposes spectral flow between the three spaces.
  The gauge fields require their own dynamical account of the transition.

## 5. Colour-singlet scalar functions and spinors

For functions on D5 the colour group acts transitively, so an invariant
function is constant. On D6 the trivial colour representation has just
one torus weight, $(0,0)$. A homogeneous scalar line with an invariant
section must have both characters zero. This statement concerns the
net characters of the scalar line. The spin$^c$ determinant of a spinor
problem uses a different shift. On D7 a colour-singlet scalar function
has zero weak spin by the [isotropy calculation](2026-06-11-option-b-hypercharge-locus-and-matter.md#lift-isometries-and-scalar-harmonics).
On the monopole sphere the allowed spins start at $|r|/2$ and rise
in unit steps. Odd $r$ gives half-integral spin, with the doublet
occurring at $|r|=1$.

The earlier proposal placed the index on D6, the lepton doublet
on D7 and an electron on D5. Under $Y=-c/3$ the D5 spinor singlets
at Hopf charges $c=\pm3/2$ have $|Y|=1/2$. The [spinor calculation](2026-06-11-option-b-hypercharge-locus-and-matter.md#the-homogeneous-bundle-test)
gives the allowed charges. The D7 vector-spinor instead supplies
a candidate singlet with $|Y|=1$ before its gauge projection.

## 6. Rank-four geometries

The family's deficit is one circle (or one SU(2)) per rung. The completions
that keep CP²/colour data visible:
- **S⁵ × S²** = M_5(1) × S²: Isom⁰ ⊇ SO(6) × SO(3), and for the lens
  versions M_5(n>2) × S²: (U(3)/Z_n) × SO(3) — rank 4: colour + Y (from the
  S⁵/lens factor) + weak (from the S² factor). This is precisely the
  inherited standing rule "give S⁵×S² priority over S⁷ for Standard-Model
  endpoint diagnostics" (PRIOR-AGENTS.md) — explained: S⁵×S² is the minimal
  member of the CP²-suspended family carrying the full SM rank.
- **M^{p,q,r}**: the twisted version (U(1) bundle over CP²×S², isometry
  SU(3)×SU(2)×U(1), CDF/Witten), where the U(1) charge lattice ties base and
  sphere data. The [comparison of two links](2026-06-11-option-b-hypercharge-locus-and-matter.md#a-common-representation-test-on-two-links)
  uses the same twisting rule in the two spectra.

## 7. Physical tests of the ladder

The $SO(2)$ subgroups with different axes in $SO(3)$ are conjugate.
An axis choice alone cannot change the count of commuting generators.
A colour Cartan admixture to the D5 circle would charge some gluons
since the colour algebra has zero centre. Gauge fields outside the
specified isometries require their own charged matter and kinetic
terms. Additional continuous isometries at special metrics would
require a new rank calculation. To realize the proposed transition,
derive the transport of the vector and fermion modes in one action.

## Sources

- [Hopf construction](../../kkorchestra/out/D6_FERMION_BRIDGE.md#hopf-correspondence); [fermion bridge](../../kkorchestra/out/D6_FERMION_BRIDGE.md) (ladder
  definitions, bridge twists (n, r), D5 collapse — all cited as proposals,
  per their own status lines).
- archive/verification_20260531/T1.md (O(n) along U(1)_{1,1}; M_5(n) circle).
- [D7 isometry, lift and scalar selection rule](2026-06-11-option-b-hypercharge-locus-and-matter.md#lift-isometries-and-scalar-harmonics).
- PRIOR-AGENTS.md (the S⁵×S² priority rule, here explained).
- Wilking, Proc. AMS 127 (1999) (D7 maximality).

## Fibre spectrum and collapse

On $X_{1,1}$ the isotropy acts trivially on $\mathfrak m_0$. With
$B$ the Killing form take the positive coefficients of $-B$ on
$\mathbb RT_3,\mathfrak m_0^\perp,\mathfrak m_3$ to be
$x_\parallel,x_\perp,x_2$. The left SU(3) action survives. The right
SO(3) at $x_\parallel=x_\perp$ reduces to an axial circle when the
coefficients differ. The traceless deformation is in the quintet of
$\mathrm{Sym}^2(3)=1\oplus5$. Shrinking the axial orbits gives the
flag quotient. Under the circle action a weight $I_3$ becomes a section of
the monopole line with $r=2I_3$ in the covering convention of period
$4\pi$. Ordinary functions on the SO(3) fibre have integer $I,I_3$ and
even $r$. Odd $r$ requires additional bundle data.

The scalar fibre Laplacian is $(R_1^2+R_2^2)/x_\perp+R_3^2/x_\parallel$
in Hermitian-generator conventions. At fixed weight the smallest allowed
spin is $I=|I_3|$. Therefore

$$
\lambda_{I,I_3}=\frac{I(I+1)-I_3^2}{x_\perp}+\frac{I_3^2}{x_\parallel},
\qquad \lambda_{\min}(r)=\frac{|r|}{2x_\perp}+\frac{r^2}{4x_\parallel}.
$$

At the D6 end $x_\parallel\to0$, fixed nonzero charges have masses
proportional to $|r|/(2\sqrt{x_\parallel})$ and decouple. This linear
law follows kinematically. At fixed $r,x_\perp$ a large circle leaves
the horizontal monopole contribution proportional to $|r|$ in mass
squared. For the full gap to close, this term and the base spectrum
also need a scaling law. The D0 comparison concerns the vertical
momentum alone. This corrects the [original endpoint assignment](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkFable/notes/2026-06-12-option-b-ladder-transitions.md#L164-L198).

The inertia ratio $g_{T_3}^{-2}/g_W^{-2}=x_\parallel/x_\perp$ and
the masslessness of the axial gauge field at positive radii survive
a common normalization. With $V\propto\sqrt{x_\parallel x_\perp^2 x_2^4}$
the unnormalized transverse inertia $x_\perp V$ also tends to zero
at fixed $x_\perp,x_2$. A claim about absolute couplings, vector
masses or the endpoint vacuum needs the physical frame and a potential
for the quintet. The asymmetric collapse leaves the electroweak
vacuum ray.
