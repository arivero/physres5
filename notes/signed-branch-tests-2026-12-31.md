# Tests of the signed mass relation

31 December 2026 · [Appendix D](../manuscript/sections/E_signed_currents.tex) · [Issue 18](https://github.com/arivero/physres5/issues/18)

## Fixed comparison for subsequent Higgs data

Fix the displayed 2026 inputs from the [W](https://pdg.lbl.gov/2026/listings/rpp2026-list-w-boson.pdf), [Z](https://pdg.lbl.gov/2026/listings/rpp2026-list-z-boson.pdf) and [Higgs](https://pdg.lbl.gov/2026/listings/rpp2026-list-higgs-boson.pdf) listings and [electroweak review, Eq. (10.24)](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-standard-model.pdf#page=18). Use the independent-error convention of manuscript Sec. III. The masses and widths $(91.1879(20),2.4955(23))$ and $(80.3625(77),2.14(5))$ in GeV enter as running-width parameters. A pole mass is $M/\sqrt{1+(\Gamma/M)^2}$. The Higgs listing $125.13(11)$ GeV is the narrow-state estimate.

Fix the scale by the Z pole, set $C_*=x_+(3/4)/x_+(2)$ and calculate $W=\sqrt{C_*}Z$. Use the assignment $(2,-)\mapsto F^2$, $(3/4,-)\mapsto m_H^2$ for the magnitudes, with the respective shifts $(-d,+d)$ and $d=\tfrac38(1-C_*)Z^2$. The prediction to compare with a subsequent independent Higgs mass is

$$
m_{H,3/8}=Z\sqrt{A+\tfrac38(1-C_*)}=125.1525\pm0.0027\ \mathrm{GeV}
\quad (125.153\ \mathrm{GeV}\ \text{rounded}).
$$

The uncertainty covers the Z inputs alone. Keep this value fixed, including the anchor and coefficient, when comparing to a new result with its own uncertainty. The 2026 data were already known. The equation is a phenomenological prediction conditional on the assignment. The tree potential with quadratic coefficient $-(AZ^2+d)$ predicts a different curvature.

Use $F^2=1/(2\sqrt2G_F)$ with $G_F=1.1663785(6)\times10^{-5}\ \mathrm{GeV}^{-2}$ obtained from the muon lifetime after Fermi-theory QED. This defines an observable. If the branch instead represents $v^2/2$ in a source Lagrangian, the conversion to $F^2$ divides by $1+\delta_\mu$. The observable prescription imposes no claim of a vanishing radiative correction to a Lagrangian vacuum.

## Tests before and after splitting

At this anchor $kZ^2=31009.6484$ and $AZ^2=14967.9984$ in $\mathrm{GeV}^2$. The measured sum is $45969.5803$ and the predicted sum $45977.6468$ in the same units. The signed difference is $-8.07\pm27.60\ \mathrm{GeV}^2$. It is identical for every opposite insertion.

The positive branches give $d=695.1567\ \mathrm{GeV}^2$. The residual in $F^2$ is $-2.4283\pm1.3315\ \mathrm{GeV}^2$ and in $m_H^2$ it is $-5.6382\pm27.54\ \mathrm{GeV}^2$. For $B=k-\kappa(1-C_*)$, $T=A+\kappa(1-C_*)$ their covariance is $BT\,\sigma_{Z^2}^2$. Adding the two residuals returns the sum test. Under the independent input convention

$$
 \sigma_{\kappa_F}^2=
 \frac{\sigma_{F^2}^2+(F^2/Z^2)^2\sigma_{Z^2}^2}
 {(1-C_*)^2 Z^4}.
$$

With measured W only in the insertion the numerator becomes $\sigma_{F^2}^2+(k-\kappa_F)^2\sigma_{Z^2}^2+\kappa_F^2\sigma_{W^2}^2$ and the denominator $(Z^2-W^2)^2$. That choice gives $d=695.7957\ \mathrm{GeV}^2$. It uses the charged measurement and cannot predict it. A neutral extraction would require the projected residues and the second mass in [Eq. (17)](../notes/elliptic-weak-transition.md#predicting-the-charged-pole-from-neutral-measurements).

## A bounded count of modelling choices

This retrospective comparison counts four coefficients $\{0,1/8,1/4,3/8\}$, two anchors $\{Z,W\}$, two assignments of the magnitudes to $(F^2,m_H^2)$ and two vector conventions. The coefficients include zero, the doublet third-generator square divided by the adjoint Casimir, the single-generator trace ratio and the full Casimir ratio. The raw running-width control records the convention used in older comparisons. The physical test uses the poles. The W anchor, with effective Z scale $W/\sqrt{C_*}$, differs from inserting a measured W only in $d$.

These choices give 32 correlated comparisons. For this count require each unanchored quantity (the other vector, $F$ and $m_H$) to agree within twice its combined experimental standard error. For an anchor yielding scale $z$ with error $\sigma_z$ and a prediction $cz$, the denominator is $\sqrt{c^2\sigma_z^2+\sigma_{\rm obs}^2}$. The shared anchor correlates the comparisons. The rectangular window tests each separately.

Interchanging the two magnitudes puts $F$ below 126 GeV in all 16 cases. With the stated assignment and $\kappa\le1/4$ the smallest $F$ is above 174.75 GeV, with error below 0.018 GeV. This excludes 12 more cases. For the remaining four choices the magnitude of the F pull decides the outcome. The other vector lies within 1.6 standard deviations and the Higgs within 0.7 in all four.

| Convention used for the anchor | Anchor | Predicted F (GeV) | $(F_{\rm obs}-F_{\rm pred})/\sigma$ | All three within $2\sigma$ |
|---|---|---:|---:|---|
| Pole | Z | 174.1106 | −1.82 | yes |
| Pole | W | 174.0876 | +0.95 | yes |
| Running width control | Z | 174.1758 | −18.89 | no |
| Running width control | W | 174.1493 | −2.74 | no |

Two of 32 pass this window. None passes a one-standard-error window on all three quantities because the held-out vector already misses it. This count has no sampling distribution. It cannot provide a global significance for the historical search over kernels, labels, continuous coefficients and conventions.
