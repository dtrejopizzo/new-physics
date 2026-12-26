# A physical receiver where four hypotheses are necessary

## Record check

12 December 2026. Checked the [design and selection history](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md), [CD1–CD2](../phase-013-charged-record/DRIVE.md), [CM1](../phase-013-charged-record/MIXED.md), [temporal mean](../phase-017-asymmetric-records/TEMPORAL.md), [AN3](../phase-017-asymmetric-records/TERNARY.md), [general reduction](REDUCTION.md), [spherical result](SPHERE.md) and [priority review](bibliography/). Searches included lower hull, jump flags, four-state tests, affine maximum representations, occupation words and simple tilted gates. We test the minimum **off probability** itself at an attainable mass. A change in the integrated load set alone would not answer this question.

## HF1 · NUMERICAL · A four-sine calibration with a strict interior junction

**Specification.** Keep the JT1 incident rails, qubit phase, ideal filled sea and the CD1 controls. Take $s\in(0,1)$ on the 100 ps aperture and $e_k=\sqrt2\sin(k\pi s)$ for odd k, $i\sqrt2\sin(k\pi s)$ for even k. Gram–Schmidt the following complex rows, in order with the Hermitian inner product, to get H.
$$
 \begin{pmatrix}
 3i&-1-4i&2+i&-2i\\
 -3&4&i&-2i\\
 -2+3i&-4&-4-3i&-4+3i
 \end{pmatrix}.
$$
Use $g_j=\sum_k\overline{H_{jk}}e_k$ and $R_j=\sqrt{\eta_j}\overline{g_j}$ with $\eta=(4/5,4/5,3/10)$. These are orthonormal gates in $H^1_0$ before transmission. Use the inverse command of CD1 and a 112 GHz pole on both quadratures. In the initial vacuum memory this realizes the specified modes on one incident field. No additional mixing or loss after the charge measurement is used to produce these raw words.

**Outward calculation.** The self-contained [certificate](checks/receiver.py) uses the real and complex integer interval core of [the previous rotation check](../phase-014-background-floor/checks/rotation.py), here with four sine components. The scale is $10^{340}$, printed outwards at 19 decimals. The sine-integral alternating tail, Machin arctangent series, logarithm and incident profile bounds are the same as in [CM1–CM4](../phase-013-charged-record/MIXED.md). Only the basis dimension changes. The projection residual is bounded by $10^{-30}$ per component. No tail of an unknown optimized waveform is truncated. The four-term gate is the full specified waveform. For each input spinor c use $K+(Tc)(Tc)^*$ as in CM1, where K is the transmitted sea compression and T contains the transmitted signal overlaps. Evaluate the three principal pair minors and full determinant, then use inclusion and exclusion. The two z poles, positive x and both y poles give $w_i,w_i p_i$ in x,z,y order by affinity. Omitting the added electron gives $s_i$. Phase conventions, including conjugation of the rows, matter.

Number the charged words $0,\ldots,6$ in order **111, 110, 101, 011, 100, 010, 001**, with 000 always failed. The [enclosures](experiments/receiver.txt) give a CD2 upper bound $U^2<3.718<4$, peak coupling below 7.083 and peak command below 10.682 in units of $10^5\,{\rm s}^{-1/2}$. The peak statements are sufficient bounds. The [time-domain replay](INDEPENDENT.md) estimates a smaller RMS directly. The minimum charged center weight exceeds 0.0237. All eight effects and the off law are positive and normalized. The arithmetic enclosures do not model experimental error.

**Lower faces.** Use the normalized positions $p_i$ and costs $c_i=s_i/w_i$. Set $o=p_2$, $J=(4,3,1,0)$ in this order, and let $\lambda_j(p)$ be barycentric coordinates on the tetrahedron with vertices $p_{J_j}$, $0\le j<4$. Put
$$
 a_j=\lambda_j(o),\quad C(p)=\sum_j\lambda_j(p)c_{J_j},\quad
 D=C(o)-c_2 .
$$
The coordinates $o\simeq(-0.01314758,0.10414399,0.00307207)$ have norm below 0.105016. All four weights are positive, approximately $(0.480962,0.203337,0.092678,0.223024)$, and $0.02109829<D<0.02109830$. For each j the plane
$$
 L_j(p)=C(p)-D\,\lambda_j(p)/a_j
$$
interpolates the cost at o and the three base points other than $J_j$. These are respectively the planes **0123, 0124, 0234, 1234**. The program constructs them independently by solving for each plane, and checks $c_i-L_j(p_i)>0.0438$ at every charged point outside its four contacts. The determinant of the three rows $\nabla(L_j-L_3)$, $j<3$, is between $-0.190520$ and $-0.190519$. All these are strict conditions. In particular the effect rank is four. The last coordinate of every charged normalized direction exceeds −0.112, excluding $(0,0,-0.133)$. The physical hull contains a neighborhood of o, **not** the entire radius-0.133 ball. [HR1](REDUCTION.md) handles infeasible laws separately.

## HF2 · PROVED · The exposed price, including capacities

On this entire tetrahedron the exact pointwise minimum from HR1 at word price s is
$$
 f(p)=\max_{0\le j<4} L_j(p)= C(p)-D\,\min_j\lambda_j(p)/a_j . \tag{1}
$$
Each plane gives a lower bound for every nonnegative decomposition by HF1. Conversely put $b=\min_j\lambda_j(p)/a_j$. Use center shares $r_2=b$ and $r_{J_j}=\lambda_j(p)-b a_j$, all others zero. They are nonnegative, sum to one, average to p and cost exactly (1). The actual word densities are $k_i=r_i/w_i$. This continuous selection includes ties. A point in another lower simplex can use its own nonnegative barycentric weights.

Let $\mu$ denote the [undiluted temporal mean](../phase-017-asymmetric-records/TEMPORAL.md), in x,z,y order. The [JT4 Gram data](../phase-012-joint-register/experiments/target.txt) give
$$
 \mu=\frac{(2G_{13},G_{11}-G_{33},0)}{G_{11}+G_{33}}.
$$
Use these choices of desired mean m, total mass t and variable fraction $\alpha$.

| Target | m | t | $\alpha$ | Residual simplex |
|---|---|---:|---:|---|
| Spatial | 0 | 0.11 | 0.10 | 1346 |
| Temporal | $0.133\mu$ | 0.065 | 0.80 | 1234 |

For any law $\zeta$ supported in a sufficiently small neighborhood of o and **of mean o**, use
$$
 \nu=\alpha\zeta+(1-\alpha)\delta_q,\qquad q=(m-\alpha o)/(1-\alpha).
$$
The certificate checks that both q have norm below 0.133, strictly positive simplex coordinates and genuine lower supporting planes. In particular the spatial residual is outside the need for any extrapolation of (1). The two means are held fixed separately. Temporal t is below the original aperture mass. The temporal targets here are alternate analyzers on that aperture.

**Budget check at the junction.** With $\zeta=\delta_o$ the load of word i is
$$
 t[\alpha\,1_{i=2}+(1-\alpha)r_i(q)]/w_i .
$$
For the spatial residual the largest is below 0.920 on 001. For the temporal residual it is below 0.960 on 101. These follow by substitution of the word and residual intervals in HF1. Every row therefore has strict slack. By continuity of the displayed selection, one small open ball about o suffices uniformly over all laws supported there. This gives the exact minimum off cost
$$
 P_{\rm off}^{\min}=t\big[\alpha\int f\,d\zeta+(1-\alpha) f(q)\big] . \tag{2}
$$
The lower bound applies to every decoder and the separate word kernels attain it. No projected or jointly pooled budget has replaced an individual constraint. Equation (2) is also constructive outside that neighborhood whenever the displayed loads pass, as checked for the finite [parity trial](PARITY.md).

## HF3 · PROVED · No preselected finite list of three-state tests can recover (2)

The number of states is the number of hypotheses in an ordinary guessing problem **on one copy**, with fixed priors and input states. It is unrelated to the number of memory levels, the number of outcome words or the number of experiments in the list.

Use local coordinates $u_j=L_j(p)-L_3(p)$, $j=0,1,2$. They are invertible by HF1 and take o to zero. Up to an affine function the cost there is
$$
 F(u)=\max(0,u_0,u_1,u_2).
$$
The following local form of the [known affine maximum obstruction](../../00-references/receiver-dependence/2305.16933v1.pdf) explains why even signed combinations and nonlinear prediction of **means** require care.

On the plane $u_0=0$ take the jump of the derivative in $u_0$, right minus left, away from other ties. For F it is $1_{\{u_1<0,u_2<0\}}$. For a maximum of at most three affine forms the jump vanishes generically unless a pair agrees on the whole plane. Such a pair has constant normal slope difference. Its jump is either that constant in magnitude everywhere, zero, or that constant times the indicator of one half-plane selected by the third form. If all three agree on the plane the jump is the fixed range of slopes. Discard finitely many lines on which the calculation is ambiguous. For any finite sum the change of this jump across $u_1=0$ in the plane must be constant along that line away from finitely many exceptional points. Only half-plane boundaries containing that line can contribute. For F the change is nonzero at $u_2<0$ and zero at $u_2>0$. Both occur arbitrarily near the origin. This proves nonmembership in the span on every open neighborhood, including after adding arbitrary affine functions.

Fix any finite list of such tests. By (2) of [HR2](REDUCTION.md), at fixed mass and mean their only varying terms are integrals of exactly these maxima. On the vector space of finite signed sums of point masses in a small ball from HF2, the functional integrating f cannot vanish on the common kernel of these test functions and the affine coordinates. Otherwise it would factor through their finite-dimensional image, giving the excluded linear identity by evaluation on point masses. Hence a finite signed witness exists with zero mass and first moment. Normalize the positive and negative parts separately. They share a mean r and have different f integrals. Mix both with equal weight of the common atom $2o-r$, using a ball centered at o. Their means now equal o, all requested tests still match, and their f integrals still differ. Substitution in (2) gives different **attainable minimum prices** at the same mass for both choices of m. This rules out arbitrary nonlinear functions of those fixed scores as well.

By [HR3](REDUCTION.md) four hypotheses always suffice for the entire frontier. Thus the minimum possible maximum number of hypotheses equals four on this receiver when variable lengths are allowed. On the local family one particular four-state score suffices for (2), by HR2 applied to the four planes with $D_{\rm shift}=8$, plus the known residual correction if needed. This statement and the lower bound have different quantifiers. The separating pair depends on the proposed list. No list-independent gap is claimed. On a closed ball inside this local regime the gap can in fact be made arbitrarily small by increasing a binary list. Approximate f uniformly by polynomials, expand monomials into sums of powers of linear forms by polarization, then interpolate each power on its bounded interval by affine splines. Each such spline is affine plus a finite sum of binary hinges. Uniform error $\epsilon$ bounds the difference in (2) for two laws matching those scores by $2t\alpha\epsilon$. This estimate does not control feasibility at a changing endpoint.

**Stability of the example.** The determinant, support slacks, interior weights, charge probabilities and budget margins used here are strict. They persist under a sufficiently small physical calibration change by continuity of the finite formulas. Recompute o and the two residuals after any such change. The original RMS and transmission assumptions must still hold. No numerical tolerance radius or fixed unchanging optimal kernel under drift is asserted.
