# N6 — The hypercharge locus and the matter spectrum under Option B

Original calculation of 11 June 2026, extended on 1 January 2027.

For colour on the base, the scalar-function and Dirac tests below
identify five matter representations. The [internal tensor analysis](#internal-tensors-and-twists)
adds possible Higgs and charged-lepton representations at specified twists.
The joint bundle and light-mode problem is treated in the [common representation test](#a-common-representation-test-on-two-links).

Use the [summary conventions](../SUMMARY.md). The lepton assignment
normalizes the line character to $Y=m/6$. The table determines
representations. See [the current test](#which-current-acts) for the
additional coupling required to interpret the character as charge.
Checks A and B below refer to the June calculation.

## 1. The mode dictionary (rule used throughout)

Expansion block.
- Domain: 4D KK modes of a field on X = SU(3)/U(1)_{1,1} valued in the
  homogeneous bundle with isotropy module W, twisted by the charge-m line
  $L_m$ on X. By Frobenius reciprocity, modes are labelled by an
  SU(3)-irrep λ (dual to the 4D colour rep under Option B) together with one
  SU(2)-multiplet inside V_λ ⊗ W obeying the charge-balance condition
  q8(V_λ-weight) + q8(W-component) + m = 0.
- The fibre (weak) isospin I_w of the mode is the combined SU(2) spin of
  that multiplet (T4's rule, re-derived structurally in N2 §3).
- Branching data (T4, verified twice there, plus check A here):
  3 = 2_{+1} ⊕ 1_{−2}; 3̄ = 2_{−1} ⊕ 1_{+2}; 1 = 1_0.
  Spinor module: Δ₇ = 2_{+3} ⊕ 2_{−3} ⊕ 3_0 ⊕ 1_0 (hand derivation in
  check A via so(7) half-spin weights ½(±e₁±e₂±e₃), e₁ ↦ (2I₃,q8) = (2,0),
  e₂ ↦ (1,3), e₃ ↦ (1,−3); same result as the Λ•C²-twist route).
- For the singlet and fundamental colour representations coupled to
  $\Delta_7$, Clebsch–Gordan gives $I_w=1/2$ only
  from 2⊗3, 2⊗1, 1⊗2; I_w = 0 only from 2⊗2, 1⊗1.
- Status: derived (rule cited from T4/standard coset harmonics; all
  applications below are hand computations on this data).

## 2. Theorem 1 — colour singlets in the scalar function bundle

Take a scalar field on $X$ with isotropy module $W=1_0$ and allow any
line twist. The result applies to this bundle. An internal tensor
component has a different isotropy module.

- Proof for W = 1_0: colour singlet means λ = 1 = 1_0, so V_λ ⊗ W = 1_0:
  the only available multiplet has I_w = 0 and q8 = 0, forcing m = 0.
  A doublet (I_w = 1/2) never occurs, for any integer twist m. ∎
- (Twisting shifts the charge-balance, never the SU(2) content of 1_0⊗1_0.)
- Minimal weak-doublet scalars that DO exist (all coloured):
  (λ = 3, component 2_{+1}, m = −1, Y = −1/6) and conjugate
  (λ = 3̄, 2_{−1}, m = +1, Y = +1/6); next the colour-octet doublets at
  |m| = 3 (T4's m_3 candidate 2_{±3} ⊂ 8 — the Option-A Higgs, here a
  coloured object).
- A colour-preserving Higgs on this link requires a different field
  module or a composite. The [internal tensors](#internal-tensors-and-twists)
  supply candidates.

## 3. Theorem 2 — weak singlets of the pure Dirac module

Expansion block.
- Dirac fermions: W = Δ₇ (X_{1,1} is spin, T1; arbitrary extra line twists
  $L_m$ allowed). Colour singlet: λ = 1, so V_λ ⊗ W = Δ₇ itself.
- I_w = 0 requires the component 1_0 (the only SU(2)-singlet in Δ₇ — the
  3_0 gives I_w = 1, the 2_{±3} give I_w = 1/2): then q8 = 0 forces m = 0,
  Y = 0. So every colour-singlet weak-singlet fermion has Y = 0 (ν_R-like);
  |Y| = 1 (e_R) is excluded. ∎
- I_w = 1/2 requires the components 2_{±3}: then m = ∓3, Y = ∓1/2 — the
  lepton-doublet slot, and only it.
- The exclusion is sharper than the charge-balance bound |q8(Δ₇)| ≤ 3: even
  Y = ±1/2 is unavailable at I_w = 0. The e_R failure is a selection rule
  (I_w = 0 pins the W-component to 1_0), not a near-miss.
- Status: derived; independently confirmed (check B, Q2 — e_R absent).

## 4. The slot table (Dirac + line twists, both conjugation choices)

| SM slot | (colour, I_w, Y)_SM | realization on X_{1,1} | status |
|---|---|---|---|
| Q_L | (3, 1/2, +1/6) | λ=3̄: 2_{−1}⊗3_0 or 2_{−1}⊗1_0 or 1_{+2}⊗2_{−3}, m=+1, Y=+1/6 (conjugate at λ=3, m=−1) | EXISTS |
| u_R | (3, 0, +2/3) | λ=3̄: (2_{−1}⊗2_{−3})_{I_w=0}, m=+4, Y=+2/3 (conjugate at λ=3, m=−4) | EXISTS |
| d_R | (3, 0, −1/3) | λ=3̄: (2_{−1}⊗2_{+3})_{I_w=0} or 1_{+2}⊗1_0, m=−2, Y=−1/3 (conjugate at λ=3, m=+2) | EXISTS |
| L | (1, 1/2, −1/2) | λ=1: 1_0⊗2_{+3}, m=−3, Y=−1/2 (conjugate m=+3) | EXISTS |
| ν_R | (1, 0, 0) | λ=1: 1_0⊗1_0, m=0 | EXISTS |
| e_R | (1, 0, −1) | — | **ABSENT** (Theorem 2) |
| H | (1, 1/2, +1/2) scalar | — | **ABSENT** (Theorem 1) |

The lepton doublet fixes the normalization $Y=m/6$. Under this convention
the Dirac and scalar-function sectors contain five entries. The table
uses $\lambda$ for the representation in the charge balance. Its dual
is the physical colour representation. The conjugate modes are present
as well. Selecting chiral modes requires additional input.

## 5. The Z₆ charge correlation — enforced by the geometry

Expansion block.
- Triality: every weight of V_λ has q8 ≡ t(λ) (mod 3) (t(3) = 1, t(3̄) = 2,
  t(1) = 0; check on 3: {1,1,−2} ≡ 1; on 8: {±3,0} ≡ 0). Every Δ₇ component
  has q8 ≡ 0 (mod 3). Hence 6Y = m = −q8(λ) − q8(W) ≡ −t(λ) (mod 3).
- Parity: q8 ≡ 2I (mod 2) on V_λ (N2 §3b) and on Δ₇ (inspection: 2_{±3}
  odd-odd, 3_0/1_0 even-even); tensor products add both sides mod 2, so
  6Y = m ≡ 2I_w (mod 2).
- Combined (sign corrected after adversarial review, 2026-06-11; the CRT
  combination of −t mod 3 and 2I_w mod 2 is **2·t(λ) +
  3·(2I_w) (mod 6)**): one congruence fixing Y mod 1 from colour triality
  and weak doublet-parity. Every row of §4's slot table satisfies it
  (Q_L: λ=3̄, t=2, 2I_w=1: 4+3 ≡ 1 ≡ 6Y ✓; u_R: 4+0 ≡ 4 ✓; d_R: 4+3·0,
  6Y=−2 ≡ 4 ✓; L: 0+3 ≡ 3 ≡ −3 ✓; ν_R: 0 ✓). The SM's own correlation is
  the t ↦ −t form of the same law, so the geometry enforces the SM
  Z₆-quotient correlation exactly, with one global choice of which of 3/3̄
  is named "quark colour". On a vector-like spectrum (note (b) above) the
  choice is pure convention.
- e_R's residue (6Y ≡ 0) is arithmetically allowed by the congruence; its
  absence (§3) is a finer selection rule, beyond the Z₆ arithmetic.
- Status: derived; this matches check B's form verbatim (the note's first
  printing had the sign of the 2t term wrong; caught by the 2026-06-11
  adversarial review against the slot table and corrected).

## 6. Index of the base Dirac operator

Expansion block.
- The Dolan–Nash reading (R5(b)(iii), docs): hypercharge = background
  U(1) flux on CP², spin^c Dirac index on the base counting chiral zero
  modes. Spin^c index with twist c₁(L) = nH on CP²:
  ind D_n = ∫_{CP²} e^{nH/2} Â(CP²), Â = 1 − p₁/24, p₁(CP²) = 3H²,
  ∫ H² = 1: coefficient extraction gives n²/8 − 3/24 = n²/8 − 1/8 =
  **(n² − 1)/8**: n = 1 → 0, n = 3 → 1, n = 5 → 3. Matches the source
  verbatim (review doc lines ~2375–2397 per R5) and R5's two recomputations.
- In the standard holomorphic realization the three sections at $n=5$
  form one colour triplet or its conjugate when the base group is gauged.
  The index counts components. A family count needs the decomposition
  into colour representations and a chiral four-dimensional spectrum.
  See the [flag index and multiplicities](../../kkorchestra/out/D6_FERMION_BRIDGE.md#fermions-and-the-colour-index).

## 7. Loopholes and repair paths (named, bounded)

1. **Gravitino sector fills e_R in 11D-type embeddings.** For W = Δ₇ ⊗ m
   (Rarita–Schwinger modes), the component 2_{+3}(Δ) ⊗ 2_{+3}(m₃) ⊃
   (I_w = 0, q8 = +6), giving λ = 1, m = −6, Y = −1: an e_R-like slot.
   Status: comparison/possible completion — requires committing to a
   specific parent supergravity and surviving its own zero-mode counting;
   not part of the present derivation chain.
2. **Composite Higgs.** Colour-singlet weak-doublet bilinears of the §4
   quark slots exist group-theoretically (3̄⊗3 ⊃ 1 with 2⊗1 ⊃ 2, e.g.
   ⟨q̄_{I_w=0} q_{I_w=1/2}⟩ at Y = ±1/2). Whether X_{1,1} dynamics condenses
   them is a strong-coupling question. Status: target for future derivation
   (same path as N4 §6, N5 §5.2).
3. **Higher line twists / other λ** cannot evade Theorems 1–2: both proofs
   quantify over all integer m and use only the I_w-selection rule, which is
   λ-independent for λ = 1.

## 8. Physical scope

The charge congruence selects residues modulo six. At fixed colour,
weak spin and twist, the multiplicity space determines whether the
field is actually present. The two missing entries of §4 occur in
different tensor modules below. A colour representation that confines
in four dimensions cannot replace a colour-singlet elementary lepton.
The mode masses, projections and four-dimensional couplings must
be derived before the table can describe a generation.

## Sources

- archive/verification_20260531/T4.md (+ verification): branching tables.
- archive/verification_20260531/T1.md: X_{1,1} spin; O(n) bundles.
- archive/verification_20260531/R5.md (b)(iii) and verification pass 2
  (the hypercharge-spectrum doubt this note resolves into precise theorems).
- docs/KaluzaKlein_Hilo_Higgsing_KaluzaKlein_Review.md (Dolan–Nash flux and
  index, lines ~2291–2399 via R5's verbatim extraction).
- Collaborator runs: GPT-5.5 via codex exec, 2026-06-11 (checks A, B);
  outputs preserved in the session transcript; treated as independent
  colleague verification, not as derivation sources — every load-bearing
  step is derived in-note.

## Internal tensors and twists

Write the complexified tangent representation as
$\mathfrak m=3_0\oplus2_{+3}\oplus2_{-3}$ and the spin module as
$\Delta_7=1_0\oplus\mathfrak m$. Subscripts denote $H_8$ charge.
For a colour singlet impose $q+m=0$ and use $Y=m/6$. The two
spinor–tangent products with the same charge give
$2_{\pm3}\otimes2_{\pm3}=(1\oplus3)_{\pm6}$.
The other summands give the following complete decomposition of the
56-dimensional internal vector-spinor before gauge constraints.

| Charge q | Twist m | Y | Weak dimensions, for each sign |
|---|---|---|---|
| +6 or −6 | −6 or +6 | −1 or +1 | $1\oplus3$ |
| +3 or −3 | −3 or +3 | −1/2 or +1/2 | $3\cdot2\oplus2\cdot4$ |
| 0 | 0 | 0 | $3\cdot1\oplus4\cdot3\oplus5$ |

Thus $m=-6$ gives one $Y=-1$ singlet together with a charged triplet.
The two equal doublets in the spinor and tangent bundles provide charge
doubling. On the five-sphere the spinor is $1_{-1}\oplus2_0\oplus1_{+1}$
and the tangent is $2_{+1}\oplus2_{-1}\oplus1_0$. Multiplying their
charged components gives doublets at doubled charge. The product
singlets occur twice at each charge ±1. The comparison with a canonical
twist on CP² concerns representation content only.

For three-forms, take exterior powers of the three tangent summands:

- $\Lambda^3 3_0=1_0$.
- $\Lambda^2 3_0\otimes2_{\pm3}=(2\oplus4)_{\pm3}$.
- $3_0\otimes\Lambda^2 2_{\pm3}=3_{\pm6}$.
- $3_0\otimes2_{+3}\otimes2_{-3}=(3\oplus1\oplus3\oplus5)_0$.
- $\Lambda^2 2_{\pm3}\otimes2_{\mp3}=2_{\pm3}$.

These give $13+2(8)+2(3)=35$ components with **two doublets per odd
charge**. The mixed part $3_0\otimes2_{\pm3}$ of the symmetric metric
also supplies a doublet for each sign. The [June independent check](https://github.com/arivero/physres5/blob/f1d01bcd78cd8940423328b3ba73e29a1851de4e/family/kkFable/notes/2026-06-12-option-b-completing-the-generation.md#L161-L171) reproduced both decompositions and the five-sphere comparison.

The fields come from functions, metric tensors, forms, spinors and
vector-spinors of gravity plus flux. The presence of these representations
leaves the gauge projection, masses, chirality and survival of the triplet,
isospin-three-halves states and neutral quintet undetermined. A physical
construction must impose the same twisting rule on every field.

## A common representation test on two links

Use the same two choices on both links. First allow ordinary bulk fields with their natural geometric lifts. Then allow a homogeneous bundle twisted by any integer power $L^m$ of a primitive line and ask which representations would be present **if** the four-dimensional charge were $m/6$. The second choice specifies possible field content. A dynamical charge requires an independent coupling.

For $X=SU(3)/U(1)_{1,1}$ fix $L_m$ to have isotropy character $z^m$ with $h=\mathrm{diag}(z,z,z^{-2})$. The exact homotopy sequence identifies the character of weight one with a primitive first Chern class, up to orientation. The tautological base line at the reference point is spanned by the third coordinate of weight $-2$. Therefore $\pi^*\mathcal O(1)=L_2$ with this convention. The odd $L_m$ live on the link and restrict to the nontrivial torsion class on $\mathbb{RP}^3$. The image of the base has index two. In particular an arbitrary odd twist cannot simply be pulled back from a base line.

For $M=M^{1,1,1}$ write $P=\mathbb P(A)\times\mathbb P(V)$, $A=\bar{\mathbf3}$, $V=\mathbf2$, and use the [unit canonical circle](../../../notes/weak-divisor.md#2-one-family-of-spaces). Its primitive classes satisfy $(a,b)\sim(a+3,b+2)$. With the orientation opposite to $u$ in the linked note, $m=3b-2a$ for $\pi^*\mathcal O(a,b)$. This comparison uses $m$ only as the twist. The geometric circle momentum and the electromagnetic combination $Y=R_0+C/6$ in the wrapped model are separate.

The group acting on $X$ contains the left colour action and the lifted right weak rotations. For a representation $V_\lambda$ use $V_\lambda^*\otimes\mathrm{Hom}_{U(1)}(V_\lambda^*,W\otimes L_m)$, whose multiplicity space is the charge-zero subspace in $V_\lambda\otimes W\otimes L_m$ in the convention of §1. The combined weak generators act on both factors. In particular a scalar function with trivial colour has $q=0,I=0$. On $M$, pull the horizontal spin$^c$ module $\Lambda^{*,0}T^*P$ to the canonical circle. The tautological volume trivializes the pulled-back determinant. Together with the oriented vertical line this gives the spin module under the semisimple action. The link is simply connected, so there is no further choice of spin structure. A lift of the circle itself requires the determinant half-weight. Changing $(a,b)$ by $(3,2)$ changes the Fourier trivialization.

For the M column use the summands $1$, $F=\Omega^1_{\mathbb P(V)}=\mathcal O(0,-2)$ and $G=\Omega^2_{\mathbb P(A)}=\mathcal O(-3,0)$ of that spinor bundle. Tensor by $\mathcal O(a,b)$ before taking holomorphic sections of the indicated effective bidegree. The scalar uses the trivial summand of the scalar bundle. For example $H^0(\mathcal O(1,1))=A^*\otimes V^*$ supplies $(\mathbf3,\mathbf2)$. The table exhibits subrepresentations. It does not impose a Dirac equation or identify a massless mode.

| Channel | m | X, from the charge balance in §4 and the tensor decomposition | M, $(a,b)$ and summand | Effective degree on P |
|---|---:|---|---|---|
| $Q_L$ | 1 | $\bar3$ weight −1 times $1_0$ | $(1,1),1$ | $(1,1)$ |
| $u_R$ | 4 | $\bar3$ weight −1 times $2_{-3}$, singlet | $(1,2),F$ | $(1,0)$ |
| $d_R$ | −2 | $\bar3$ weight 2 times $1_0$ | $(1,0),1$ | $(1,0)$ |
| $L_L$ | −3 | $2_{+3}$ in the spinor | $(3,1),G$ | $(0,1)$ |
| $e_R$ | −6 | $1_{+6}$ in the vector-spinor | $(3,0),G$ | $(0,0)$ |
| $\nu_R$ | 0 | $1_0$ | $(0,0),1$ | $(0,0)$ |
| $H$ | 3 | $2_{-3}$ in the metric or three-form | $(0,1)$, scalar | $(0,1)$ |

The X column uses the dual colour convention of §4, with physical $V_\lambda^*=\mathbf3$ when $V_\lambda=\bar{\mathbf3}$. The two columns thus have the same physical colour orientation. In the untwisted comparison $m=0$ gives no nonzero **twist** charges. X has rank-three isometry and the quotiented right circle has zero Killing field. M also has the geometric R circle. Its ordinary scalar functions in circle sector $q$ have bidegree differences $(3q,2q)$, so weak spins are integral there. In the twisted comparison the line $(0,1)$ contains the colourless weak doublet and $(1,0)$ a colour triplet weak singlet. The untwisted absence statement cannot be applied to either.

### Which current acts?

An internal connection on $L_m$ is part of the wave equation on the compact space. A four-dimensional gauge field $A_B$ would also require a term $-i\,m A_{B,\mu}$ in the spacetime derivative in primitive charge units. For a Betti fluctuation $C_3=A_B\wedge\omega_2+\cdots$ a gauge transformation adds $d(\lambda\omega_2)$ and leaves pointlike metric harmonics invariant. A wrapped membrane instead has the world-line coupling $\big(\int_\Sigma\omega_2\big)\int A_B$ from its three-form action. The dual electric frame uses wrapped five-branes. Thus an extra charged sector can see this vector. Identifying its charge with $m$ requires a microscopic state map, with masses, chirality and flux quantization still to be determined. On M the known wrapped weak orbit at flux $N$ has spin $N/2$. Only the formal $N=1$ member is a doublet. The table cannot substitute for that calculation.

A tensor doublet on X does admit the signed algebra. On a chosen normalized copy $U$ its lifted generators obey $T_a=\sigma_a/2$ in a unitary basis. The map $D:U\to U\otimes\mathbf3$, $Du=(T_a u)_a$, has $D^\dagger D=3/4$. The difference $\|q\|^2-\|q-D^\dagger p\|^2$ on $U\oplus\mathrm{im}\,D$ gives the proposed block. The adjoint gives 2 with the same metric. A choice among repeated copies, an additional image amplitude, a common normalization and the map to pole currents are physical inputs. Gauge invariance forbids identifying inequivalent charged fields by an arbitrary linear map. The ordered sector minima obtained with [a different holonomy](../../../manuscript/sections/F_lens_poles.tex) illustrate one way of selecting the order. The inverted assignment would give $Z^2/W^2$ in place of the required ratio.
