# Sharp simultaneous reconstruction on the two electron codes

## Record check

12 December 2026. Checked the [design](DESIGN.md), [routes through 018-14](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md), [BR2](../phase-014-background-floor/RECEIVER.md), [SA1–SA3](../phase-015-spatial-scores/ALLOCATION.md), [SE2](../phase-015-spatial-scores/ELECTRON.md), [AT1–AT2](../phase-017-asymmetric-records/TEMPORAL.md), [HR1](../phase-018-receiver-dependence/REDUCTION.md), [RR1–RR5](RISK.md) and [prior work](bibliography/). Searches covered optimal design, Fisher trace, angular frames, null effects, anisotropy and constrained estimation. The qubit tomography precedents in the review matter in particular for the isotropic case. The question here includes a prescribed nonzero effect, fixed background, a per-label constraint and a physical decoder.

## RO1 · PROVED · Centered optimum and equality

Use the [RR1](RISK.md) model with ordinary Euclidean length in logical coordinates x,z,y and squared Bloch loss. For each success, p is its normalized effect vector and $|p|\le v=0.133$. The success law is $t(1+p\cdot r)d\nu$ with $E_\nu p=m$. The null has weight $1-t$ and vector $-tm/(1-t)$. The asymptotic minimax coefficient C is the worst inverse Fisher trace on the whole ball, including limits to pure states, with all failures retained. The optimizer of C has a single global estimation rule by RR2–RR3. A rank deficiency has infinite coefficient.

At $m=0$, $\operatorname{tr} J(0)=t E|p|^2\le tv^2$. Hence $C\ge9/(tv^2)$ by the inequality for the three positive eigenvalues and their reciprocals. Equality requires every successful vector to have length v almost surely and $Epp^\top=v^2 I/3$. These conditions suffice. The calibration score at zero has squared norm constant on reports, and the mean direction vanishes. Its risk at r before averaging is $9/(tv^2)-|r|^2$. Equivalently the inverse Fisher trace has zero gradient at zero and is strongly concave by RR2. This recovers [SE2](../phase-015-spatial-scores/ELECTRON.md) and allows finite frames.

One convenient optimum uses the h form of SA1. Let $\hat h$ denote its unit planar slope, $f=(\hat h_z,-\hat h_x,0)$ and y the remaining unit vector. Form four directions of equal probability
$$
 n_0=-\hat h,\qquad
 n_{j+1}=\hat h/3+\frac{\sqrt8}{3}
 (f\cos(2\pi j/3)+y\sin(2\pi j/3)),\quad j=0,1,2 .
$$
Set $p_i=v n_i$. Distinct directions have dot product $-1/3$, giving the asserted first and second moments. Three or fewer centered successful directions cannot span the three-dimensional linear space, so four is minimal here. These labels are successful reports and the null remains a fifth outcome.

## RO2 · PROVED · Longitudinal information and its transverse cost

Now fix the JT4 temporal mean and write
$$
 m=v\mu=a e,\qquad d=(e_z,-e_x,0),\qquad b^2=v^2-a^2,\qquad
 0<t\le t_0=0.4(G_{11}+G_{33}).
$$
Here e is unit and planar, $a>0$, and $G$ is the aperture Gram in [AT1](../phase-017-asymmetric-records/TEMPORAL.md). Failure has longitudinal vector $f_0 e$ with $f_0=-ta/(1-t)$. Use the axial state $r=e$ for a lower bound. Write $z=e\cdot p$ on success, $j=e^\top J(e)e$, $P=\operatorname{tr}J(e)-j$. Then
$$
 \begin{aligned}
 j&=t E\frac{z^2}{1+z}+\frac{t^2 a^2}{1-t-ta}
 \ \ge\ j_*=\frac{t a^2}{(1+a)(1-t-ta)},\\
 P&\le P_*-(1-v^2)(j-j_*),\qquad P_*=\frac{t b^2}{1+a}.
 \end{aligned} \tag{1}
$$
The first inequality is strict convexity of $z^2/(1+z)$, with equality exactly when $z=a$ almost surely. For the second use $P\le t E[(v^2-z^2)/(1+z)]$ and $1/(1+z)=1-z+z^2/(1+z)$. This is equality exactly when $|p|=v$ almost surely. The extra longitudinal information comes at a calculable cost in transverse trace.

Pinching in an orthonormal basis gives $\operatorname{tr}J^{-1}\ge\sum_i1/J_{ii}$ by Cauchy–Schwarz, with equality only for a diagonal matrix. Hence
$$
 C\ \ge\ 1/j+4/P
 \ \ge\ 1/j_*+4/P_* .
$$
Indeed $1/j+4/[P_*-(1-v^2)(j-j_*)]$ is strictly increasing on the relevant range if $2\sqrt{1-v^2}\,j_*>P_*$. This holds throughout the temporal interval since $2\sqrt{1-v^2}\,a^2>b^2$ already at the zero-yield limit. A zero denominator means singularity. Equality forces
$$
 p=a e+b u,\quad u\perp e,\quad |u|=1,\qquad E u=0,\quad E uu^\top=(I-ee^\top)/2. \tag{2}
$$
The transverse second moment follows by equality in the two-dimensional reciprocal inequality. This is a circle at a fixed projection onto e.

For any law (2), the axis information is diagonal at $r=s e$ and the inverse trace is
$$
 F(s e)=\frac{1+a s}{t}
 \left(\frac4{b^2}+\frac{1-t-ta s}{a^2}\right).
 \tag{3}
$$
The transverse derivatives vanish there. In the gradient in RR2 each successful term has the same $|J^{-1}p|^2$ and denominator on the axis, so the transverse terms cancel by $Eu=0$. At $s=1$ the axial derivative is strictly positive because
$4a^2+(1-2t-2ta)b^2>0$, checked at $t_0$ where it is smallest. The supporting gradient and strong concavity give a unique worst state $e$. Thus (2) is also sufficient whenever it can be implemented. Our standard four labels are
$$
 p=a e+\frac b{\sqrt2}(\pm d\pm y)
$$
with independent equiprobable signs. The center is not the worst state. Missing the null or using only $J(0)$ changes the prediction.

**Weakest direction.** At zero the smallest Fisher eigenvalue is at most $tv^2/3$ for the centered case. At temporal mean its value is at most $t b^2/2$ since $E z^2\ge a^2$ leaves at most $b^2$ in the transverse second moment. Both bounds are attained by the respective frames. In the latter case the longitudinal eigenvalue at zero is $ta^2/(1-t)>tb^2/2$. This local check is distinct from the global squared-error result.

## RO3 · PROVED · Exact minimum background and an attaining kernel

Use the notation of [SA1](../phase-015-spatial-scores/ALLOCATION.md). Number the words in order 111, 110, 101, 011, 100, 010, 001, always failing on 000. Project each success onto $X=(1,p_x,p_z)$ and put $Y=p_y$. Let $\bar A,\bar B$ denote respectively the integrated 110 load and the mean of the two integrated B loads. The projected equations give, for every rule with this mean,
$$
 P_{\rm off}=t\ell(1,m_x,m_z)+\delta_A\bar A+\delta_B\bar B
 \ \ge\ t\ell(1,m_x,m_z)+\delta_B \tag{4}
$$
because $\delta_A>0$, $\delta_B<0$, $\bar B\le1$. Equality requires 110 never reports and **both** 101 and 011 always report. This uses no symmetry assumption for the converse.

At $t=t_0$ both frames satisfy the following sufficient conditions, checked below. The SA1 scalar forms $M,N$ are positive on all chosen directions, so the mandatory A load vanishes. Set $S=E\min(M,N)$, with $tS>1$. For each label use a constant mixture of rules S and R with weights $1/(tS)$ and $1-1/(tS)$. In the first rule take B mean density $\beta=\min(M,N)$ and in the second take zero, always with A density zero. The remaining F, C-mean and G densities are the projected linear forms $f-b_f\beta,c-b_c\beta,g-b_g\beta$. For C mean density $\chi$ set $D=b_y\beta+c_y\chi$. Use individual B and C densities
$$
 \beta(1\pm Y/D),\qquad \chi(1\pm Y/D)
$$
inside each rule separately. These are nonnegative by SA1 and implement the y component. Reflection in y balances each pair. Mix the densities, then multiply by $t/4$ for each of the four equiprobable labels to obtain the conditional reporting probability at each raw word. The residual probability at every word is failure.

The full B loads, zero A load and common projected mean fix the F, C and G integrated loads. These are within their individual budgets by [the outward checks](experiments/precision.txt). This proves simultaneous attainment of (4) and the unrestricted information limits for **both** means. It also proves a dichotomy at this specific t. Below (4) no law with the prescribed total effect is feasible. At or above it the entire best precision is attainable. Active precision costs at other t are analyzed in [ACTIVE](ACTIVE.md) and [LATITUDE](LATITUDE.md).

## RO4 · NUMERICAL · Common exposure and finite bounds

The [interval program](checks/precision.py) uses BR2, the JT4 Gram and the visibility exactly as in the [comparison check](../phase-017-asymmetric-records/CERTIFICATE.md). Here $t_0\simeq0.447814485$, $a\simeq0.09809670$, $b\simeq0.08981112$. The common budget 0.42 and the tighter spatial 0.416 and temporal 0.370 are feasible. Source-off costs refer to separate calibration trials.

| Quantity per incident preparation | Spatial | Temporal |
|---|---:|---:|
| Minimum off probability | 0.414515992 | 0.369457405 |
| $t S$ | 1.13685841 | 1.29375183 |
| Optimal weakest central Fisher eigenvalue | 0.00264046347 | 0.00180604410 |
| Inverse trace at the center of the chosen design | 1136.16417 | 1235.53070 |
| Optimal worst-case coefficient $C$ | 1136.16417 | 1345.53817 |
| Upper bound on minimax squared error at one million copies | 0.001134 | 0.001343 |

Use the estimator in [RR2–RR3](RISK.md) at zero and e respectively, including the null contributions. The last row uses $C/(\sqrt N+1)^2$, and is an upper bound only. The coefficients are limits of N times worst-case squared Bloch error. They are dimensionless and are not identification percentages.

## RO5 · PROVED · Which experiment is being optimized

For the spatial law [RA5](ACTIVE.md) supplies a fixed bounded Zak realization via a stochastic kernel on a compatible modular measurement. The kernel acts **before** disclosure of the constrained labels. For the temporal law [HP3](../phase-018-receiver-dependence/PARITY.md) realizes every required mean-matched direction law by logical dilution before aperture compression, an aperture POVM and independent thinning. At $t_0$ the thinning is one. Inverting a known logical preparation model recovers all its predicted outcome probabilities. The four labels need not preserve the adjacent rotor's time and energy coordinates on individual trials.

At the physical BR2 register both kernels operate on the **same** raw calibrated words and estimate the logical state from reports plus the common failure symbol. The spatial analyzer and temporal aperture are alternate target interpretations. Their physical encodings are distinct. The result does not optimize the raw apparatus, infer two sharp values on an electron or claim a gain over an estimator with unrestricted access to the words. All contrasts here are for the declared visibility, budget, exposure and information available to the estimator.
