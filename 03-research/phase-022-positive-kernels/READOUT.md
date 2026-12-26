# Two finite alphabets on one calibrated electronic register

## Record check

12 December 2026. Checked the [design](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md), [priority](bibliography/PRIORITY.md), [BR2](../phase-014-background-floor/RECEIVER.md), [SA1–SA3](../phase-015-spatial-scores/ALLOCATION.md), [AT2](../phase-017-asymmetric-records/TEMPORAL.md), [RO3](../phase-019-optimal-reconstruction/OPTIMUM.md), [digital contrasts](../phase-019-optimal-reconstruction/TEST.md), [MX3](../phase-020-fixed-marginals/SPATIAL.md) and [KL1–KL3](CELLS.md). The post-inspection change from 020 is a minimal table with a fixed number of jointly reported pairs, followed by a direct integer implementation. No proposed change to the raw device.

## KD5 · PROVED · Conditional reporting including the failure

Use the 100 ps, 112 GHz BR2 gate, fixed phase, ideal zero-temperature sea and efficiencies specified in BR2. Its raw outcomes in order are 111,110,101,011,100,010,001 and 000. The last always fails. Keep every earlier loss, failed report and leftover probability in the one observed null. The raw receiver has three capture levels. Paper 02 instead concerns two levels and a different loss. The closed-loop comparison here grants no access to the underlying raw outcomes at estimation time.

For each entry of KL2, denote the undamped successful vector by p, $X=(1,p_x,p_z)$ and $Y=p_y$. Use projected columns $F,A,B,C,G$ for 111,110, the sum of the next pair, the sum of the following pair, and 001. Their representation in the basis $(F,C,G)$ uses coordinate functionals $f,c,g$ and coordinates $a_i=i(A), b_i=i(B)$ for $i=f,c,g$. The two paired differences in the y coordinate are $b_y,c_y>0$ in the original Bloch frame. The notation $c_y$ here is a difference of raw y components. Define the scalar functions
$$
 M=f/b_f,\quad N=g/b_g,\quad r=a_f/b_f,\quad u=-a_g/b_g,\quad
 h=(M-N)/(r+u),\quad H=E[h]_+,\quad S=EM-(r+u)H,\quad W=EM-rH .
$$
Use the positive part **inside** the uniform mean over cells. Use the following densities evaluated at X.

| Record | A density $\alpha$ | Mean B density $\beta$ | Split $\xi$ |
|---|---:|---:|---:|
| Temporal | 0 | $\min(M,N)/(tS)$ | $1/8$ |
| Spatial | $[h]_+$ | $M-r[h]_+$ | $3/4$ |

Set $P_i=i(X)-a_i\alpha-b_i\beta$. The list of probabilities of emitting this cell conditional on each of the first seven words is
$$
 \frac{t}{2k}\left(P_f,\ \alpha,\ \beta+\xi\kappa Y/b_y,\ \beta-\xi\kappa Y/b_y,\
 P_c+(1-\xi)\kappa Y/c_y,\ P_c-(1-\xi)\kappa Y/c_y,\ P_g\right). \tag{1}
$$
The projected columns reproduce X exactly by substitution. The paired differences reproduce $\kappa Y$. The added terms sum to zero along **each row and column for each raw word** by the KL2 arrays. Thus the kernel change is hidden even from the two marginal reporting laws conditional on any raw word. It also leaves each full joint source-off probability fixed since the two partners of each raw pair have the same off probability. The cap refers to the probability of a report on an independent source-off incident. It is distinct from the one-electron error rate.

The [interval check](checks/cells.py) below bounds positivity at both endpoint signs, so interpolation to any $\kappa\in[0,1]$ is valid. For time the integrated A load vanishes and each B load is $t S/(t S)=1$, saturating the absolute cost floor RO3. For space $P_f=0$ identically. $P_g=b_g[N-M]_+$ vanishes exactly on the positive h branch. Both formulas follow from the definitions of M,N. All other capacity inequalities are tested directly. The spatial price fits the 0.42 budget. No claim that this orientation minimizes spatial price among all joint tables is needed.

## KD6 · NUMERICAL · Arithmetic and failed choices

[The receipt](experiments/cells.txt) uses the BR2 enclosures and JT4 aperture intervals at their original precisions. The temporal off probability is between 0.369457405068319 and 0.369457405068321. The spatial one is between 0.415312623962134 and 0.415312623962135. The temporal B supply before scaling is above 1.3013 and the spatial B load is below 0.99167. At $\kappa=1$, select the cells whose *original* Y is positive. Their incident probabilities on the two y antipodes are approximately 0.23731348 and 0.21050100 for time and 0.24110054 and 0.20671395 for space. In fact their differences are $2tb/3$ and $tv/\sqrt3$, respectively, by summing the absolute transverse components with the center weights. On the temporal inputs these are the opposite signs of the line covariance in JT1. The positive y state has the negative covariance.

At first the spatial tetrahedron was aligned directly with E and D. With the displayed T rule a constant split would have had to be above 0.5496 on one cell and below 0.4718 on another. This rejects the common split for that orientation only. Screening rotations by a rational half-angle parameter gave the selected $1/5$ and hence $12/13,5/13$. Only the selected orientation is used for the certificate. An initial interval check demanded a strictly positive lower numerical endpoint for an analytically zero load. The subsequent branch test also initially reused a previous h value. The final code evaluates the branch for each cell and checks exact zeros by their identities and strict positivity elsewhere.

## KD7 · PROVED · Paired integer implementation

Use one uniform 24-bit integer per incident, $L=2^{24}$. For each raw word take the floors of L times its $\kappa=0$ cell probabilities. Analytic zeros stay zero. The activation term in (1) for $\kappa=1$ is separable into the signed integers
$$
 (2,-1,-1,-2,1,1)\quad\text{or}\quad(1,-1,-1,1,-1,1,1,-1)
$$
and one coefficient per word obtained using $Y=b/2$ or $v/\sqrt3$ respectively. Round L times each coefficient to the nearest integer once. The certified integers of each reflected pair are exact opposites, with no half-integer tie. At activation add the signed multiple to each base count. The two integer tables have identical marginal kernels for each word and identical loads by zero sums. The reported raw 000 count is zero. Pair signs still cancel in source-off data. Allocate contiguous intervals of these sizes to the cells and send the rest to failure. Cell probabilities differ from their real-valued versions by less than $2/L$ by the floor and rounding errors. Positivity, totals and all step counts are in [the receipt](experiments/cells.txt). Rounding may change the exact conditional blindness, radius and asymptotic optimum. The equalities **between** the two digital marginal kernels, including the null, are exact.

## KD8 · CONDITIONAL · A two-arm discrimination check

Use independent incident trials with equally likely y poles and a fresh 24-bit draw. Multiply the prepared sign by the sign of the original Y on the reported cell, with zero on failure. This score is in $[-1,1]$. Its mean is the signed y component of the sum of raw effects weighted by the signed digital reports, using the raw Bloch convention in (1). The off arm here means the activation term is disabled while the source still fires. Its mean is exactly zero since paired words have identical base counts. The active arm has mean above 0.025 in **both** models by [the digital calculation](experiments/cells.txt). Do not give the pole sign to the reporting rule.

Test each arm using 100,000 incidents and threshold 0.0125, assuming absolute total bias at most 0.001 in each predicted mean, including pulse and pole calibration. Each one-sided error is at most $\exp[-100000(0.0115)^2/2]<1/700$ by the bounded-variable argument of [KD4](DISPLACEMENT.md). Cross-check the complete two conditional histograms by raw word on a separate diagnostic stream. Either a changed marginal kernel or missing contrast would challenge the joint model. The bound concerns this contrast, not a statistical certificate of the exact matrix optimum or the physical reliability of BR2. No detector data are being reported.
