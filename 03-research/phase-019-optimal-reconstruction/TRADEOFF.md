# Sign information versus simultaneous reconstruction

## Record check

12 December 2026. This is the post-inspection extension in [DESIGN](DESIGN.md). Read the [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md), [JT1–JT5](../phase-012-joint-register/JOINT-TARGET.md), [AT1–AT3](../phase-017-asymmetric-records/TEMPORAL.md), [risk proof](RISK.md), [optima](OPTIMUM.md), [rotor comparison](ROTOR.md) and [literature audit](bibliography/PRIORITY.md). Searched the project and context for simultaneous discrimination and estimation, pole tests and tradeoffs. Supplementary searches of arXiv, Nature and journal results combined qubit tomography, Fisher precision, single-copy binary discrimination, Gill–Massar, joint estimation, information and disturbance. Leads included [adaptive tomography](https://www.nature.com/articles/npjqi20161), [incompatible observables](https://www.nature.com/articles/s41534-024-00894-x) and [information and disturbance](https://arxiv.org/abs/quant-ph/0610196) at search-result level here. No priority conclusion follows. This test changes the inference constraint of RO1–RO3 while retaining their measurement class.

## RD1 · PROVED · What the sign test can force

Use the success measure, axes and visibility of [RO1–RO3](OPTIMUM.md) at $t=t_0$ with any budget at or above the corresponding floor (4). In each encoding compare the logical y poles with equal priors. For the temporal electron the inputs $(1,\pm i)/\sqrt2$ have opposite line covariances $\mp3h/(8\pi)$ in the convention of JT1. For the spatial code this is a coherence test. Success probabilities are equal and the null is identical. Subtracting the two densities and integrating the absolute value gives
$$
 \mathrm{TV}=t E|p_y|,\qquad P_{\rm correct}=(1+\mathrm{TV})/2 .
$$
There is a guess even on failures. Require $\mathrm{TV}\ge tk$, $k\ge0$, on the same record used for full reconstruction. Only the single-copy test uses the two-point prior. The reconstruction loss still ranges over the whole ball.

Write $a=|m|$, $b=\sqrt{v^2-a^2}$ so that $b=v$ for the centered problem. Then $(E|p_y|)^2\le E p_y^2\le v^2-|m|^2$ by the planar second moment bound. Equality requires constant planar part m, constant length v and equal signs of $p_y=\pm b$ in probability. Such designs are realized below. At equality a unit planar direction orthogonal to m is invisible. The antipodal inputs in this direction have identical records for every N. The average of their squared losses is at least one, attained in worst case by always estimating zero. Thus the minimax risk is exactly one for every N and the scaled coefficient diverges. Larger k is infeasible.

## RD2 · PROVED · Sharp temporal curve

For $0\le k<b$ let $\kappa=\max(k,b/\sqrt2)$. The best possible coefficient subject to the test is
$$
 C_{\rm time}(k)=\frac{1+a}{t}
 \left(\frac1{\kappa^2}+\frac1{b^2-\kappa^2}+\frac{1-t-ta}{a^2}\right). \tag{1}
$$

For the converse above the breakpoint evaluate at $e=m/a$. Use $j,P,j_*,P_*$ in RO2. By weighted Cauchy–Schwarz,
$$
 Y=J_{yy}(e)=tE\frac{p_y^2}{1+e\cdot p}
 \ \ge\ Y_0=\frac{t k^2}{1+a}\ \ge\ P_*/2 .
$$
The inverse trace is at least $1/j+1/Y+1/(P-Y)$ by diagonal pinching. At fixed j this is bounded below by taking $Y=Y_0$ and $P=P_*-(1-v^2)(j-j_*)$, since $Y\ge P/2$. If no positive final denominator is possible the design is singular. Otherwise the derivative of the resulting lower bound with respect to j is
$$
 -1/j^2+(1-v^2)/(P_*-(1-v^2)(j-j_*)-Y_0)^2>0
$$
by $2\sqrt{1-v^2}\,j_*>P_*$. Substitution of $j_*$ proves (1). Below the breakpoint RO2 alone gives the same bound.

Take the four labels of equal weight
$$
 p=a e\ \pm\sqrt{b^2-\kappa^2}\,d\ \pm\kappa y
$$
with independent signs. Their Fisher matrix on the axis is diagonal. The inverse trace at $se$ is (1) with $a$ replaced by $as$ in the two linear factors only. Both transverse derivatives vanish by reflection. The derivative in s at 1 is positive by RO2 because $1/\kappa^2+1/(b^2-\kappa^2)\ge4/b^2$. Strong concavity [RR2](RISK.md) proves the supremum is at e.

## RD3 · PROVED · Sharp spatial curve and hardware feasibility

For $0\le k<v$ take $\kappa=\max(k,v/\sqrt3)$. Then
$$
 C_{\rm space}(k)=\frac1t\left(\frac1{\kappa^2}+\frac4{v^2-\kappa^2}\right). \tag{2}
$$
At the center the trace is at most $tv^2$ and the y diagonal is at least $t k^2$. For $k\ge v/\sqrt3$, minimize the reciprocal sum by assigning $t k^2$ to y and splitting the remaining trace equally, since $1/Y+4/(tv^2-Y)$ increases above $tv^2/3$. For smaller k use RO1. To attain this, use independent signs $\pm\kappa y$ added to an equiprobable equilateral planar triple of radius $\sqrt{v^2-\kappa^2}$ with one direction opposite $\hat h$ of RO1. Its symmetry under a third-turn in the plane and reflection of y forces the gradient at zero to vanish. The information there attains the eigenvalues used in the bound. The construction uses six labels, whereas the tetrahedron suffices when the test is omitted.

**Implementation lemma for both curves.** Each family contracts its planar offsets around its mean as $\kappa$ increases. At the two ends of this contraction the SA1 form z is strictly negative on every label by [the calibration](experiments/precision.txt), hence throughout by affinity. The mean H of the positive part of h is a convex function of the offset radius with a minimum at zero by Jensen. It cannot increase under contraction. The average S available with zero A load is therefore $\bar M-(r_c+u)H$, at least as large as at the breakpoint. There $tS>1.2937$ for the temporal square and $tS>1.0061$ for the spatial triple with both signs. Apply the S and R mixture of RO3 using the actual label weights, also at the limiting two-point law. Reflection in y balances the words. Total B loads are one, A is zero and the integrated F, C and G loads depend only on the fixed mean. This gives precisely the RO3 floors for every point of each curve, with all seven word capacities respected. The target realizations are as in RO5. No unreported refinement is available to the estimator.

## RD4 · NUMERICAL · Matched comparison

[Interval calculations](checks/precision.py) use the undiluted TV enclosure of [JT4](../phase-012-joint-register/experiments/target.txt). Dilution of the input multiplies the difference by v. The original adjacent rotor is feasible at the common off cap 0.370 in the temporal comparison by AT3, at a minimum cost near 0.369512. The optimized rules cost about 0.369457. The budgets and entire success effects are matched. The minimum costs and the output coordinates differ.

| Temporal report at $t_0$ | Single-copy correct sign | Asymptotic worst squared-error coefficient |
|---|---:|---:|
| Diluted adjacent rotor, full record | 50.70791% | 2133.29743 |
| Four labels, minimum coefficient | 51.42195% | 1345.53817 |
| Four labels, 90% of maximum TV | 51.80984% | 2104.86195 |
| Largest sign contrast | 52.01094% | Infinite |

The second and third rows improve **both** metrics relative to the first. The increase in (1) becomes unavoidable only above the free threshold. For the spatial code the corresponding free and maximum correct probabilities are 51.71933% and 52.97797%. At 90% of maximum TV they give 52.68017% with coefficient 2813.54640. These are model predictions from [precision.txt](experiments/precision.txt) and [RC3](ROTOR.md). The historical two-mode sign experiment had a different admissible class with no such per-label visibility limit. Its probabilities cannot be ranked against this table as a resource-matched comparison. Neither curve imposes the original energy and time marginal labels as constraints.

## RD5 · PROVED · Even one original energy event costs precision

Suppose a state-independent randomized reading of the new successful labels must reproduce the original adjacent-rotor event consisting of energy indices $-1,0$, for **all** logical states, without reclassifying failures. Its probability at the center must then be w and the longitudinal component of its effect must be z from [RC4](ROTOR.md). Append the independent random coin to the record. The score on a given label does not change on either branch, so its Fisher contribution is unchanged. Conditional Jensen on the event and its complement yields exactly the RC4 lower bound on j. The transverse bound in RO2 uses only the visibility cap and the prescribed mean. Therefore **every** such rule has coefficient at least $\psi_C=1/j_c+4/\psi(j_c)>1654.90938$ by RC4–RC5, even if the time coordinate is completely free. Here $\psi(j_c)$ denotes the transverse upper bound in RC4.

A shorter obstruction at exact optimality follows from RO2. Every success has longitudinal projection a. Any nonempty event extracted from successes has that same conditional projection, but $z/w>0.1123$ while $a<0.0981$. In particular one cannot disclose a common refinement of the rotor and the optimal four labels within the same per-label cap and common null. A common physical parent with unconstrained raw word contrasts is consistent with this conclusion. The sharp optimum under both marginal constraints remains open. This argument does not bound what can be predicted statistically from a reconstructed state.
