# What positive sampling costs across the detector

## Record check

13 December 2026. Read [the decision](DESIGN.md), [context](../../01-context/), [routes through 039-61](../../05-meta-and-planning/ROUTES-INDEX.md), [FCS1–3](PRICE.md), [FCD1–5](SHARING.md), [FCC1–3](CONSISTENCY.md), [FCH1–2](PACKING.md), [the eight masks and windows](../phase-037-marginal-error/EIGHT.md) with the X replacement of FCD4, [spectral and Fourier rules](../phase-035-alphabet/SPECTRA.md) and [sources](bibliography/). Searches included bounded duals, dispersion under constraints, projected scores, conditioning, signed measures, incidence inequalities, quantized information and multiple correct answers. Reopen 039-59 and 039-61 with many cell-dependent events of the full marginal laws. The state mixtures, binning, combinations, scale choices and separation threshold were selected after inspection. No measured device or priority claim.

## FCJ1 · PROVED · Enforcing positivity on separately chosen scores

Fix the nominal raw POVM and a single stochastic encoder S as in [the design](DESIGN.md). If no decoder works at the nominal measurement, this encoder cannot achieve the training guarantee. Otherwise fix **one** such nominal decoder. It supplies a probability for every marginal event B, even when B is chosen differently for each raw label. Expectation here includes the fresh word and reporting coins. Let $d_B$ be the resulting conditional probabilities on raw cells, $m_B=p^t d_B$ and $y_B=Q^t d_B$ in FCD1 notation. Take a faithful probe and remove zero cells.

Separately choose eight event rules on the same words, each within $\tau=.00013$ in operator norm of its own target on the nominal device. They need not be compatible with one another. They can even be the eight distinct minimizers of FCS1 at this tolerance. Write $d_j$ for the eight conditional scores, Y for their achieved response columns and
$$
 h_i=Q_{i,:}^t/p_i,\qquad v_i=J^{-1}h_i,\qquad
 f_{ij}=d_j(i)-p^td_j-v_i^ty_j .
$$
Use the six spectral masks, one time and one position window from FCD4. The inverse test below ensures Y is invertible. The centered image of S has dimension at most eight and the responses already have rank eight. Thus the response map is one-to-one on this image. In particular
$$
 d_B(i)=m_B+v_i^t y_B+\ell_B^t f_i,\qquad \ell_B=Y^{-1}y_B . \tag{1}
$$
Indeed the centered score minus the same combination of the eight centered scores has zero response and must vanish. This step works because all decisions use one fixed encoder. It also covers a randomized assignment. With extra independent columns the injection can fail.

Suppose the verified lower bound on $-m_B-v_i^t y_B$ is $a_{iB}>0$ and $\|\ell_B-L_{iB}\|_2\le r_{iB}$. Nonnegativity in (1) requires $\ell_B^t f_i\ge a_{iB}$. For any nonnegative weights $b_{iB}$ supported on these cuts, Cauchy–Schwarz gives
$$
 \|f_i\|_2\ \ge\
 \frac{\sum_B b_{iB}a_{iB}}
 {\|\sum_B b_{iB}L_{iB}\|_2+\sum_B b_{iB}r_{iB}}=:D_i .
$$
Use zero for a cell with no selected constraint. A positive numerator with zero denominator rules out feasibility. The same $f_i$ must work for **both** requests even though B may range over different axes. No joint law across the two requests is imposed. The test makes no demand for sharp simultaneous values. Summing cells,
$$
 \frac18\sum_{j=1}^8 \left[\operatorname{Var}_p(d_j)-y_j^tJ^{-1}y_j\right]
 =\frac18\sum_i p_i\|f_i\|_2^2
 \ge D:=\frac18\sum_i p_i D_i^2. \tag{2}
$$
The equality is the orthogonal residual identity. For a single cut the norm step is tight when its coefficients, direction and mass bounds are tight and $f_i$ is a nonnegative multiple of that coefficient vector. Nothing ensures simultaneous attainment over cells or that the constraints used exhaust positivity. In exact arithmetic (1)–(2) are unchanged by a change of basis of traceless inputs, simultaneous unitary conjugation, or a proportional split with the same encoder row and inherited cuts. The interval arithmetic below uses the chosen coordinates.

**Sign control.** By FCD2 there exists a real-score construction for any fixed achieved responses, with maximum excess $\eta/\|Y^{-1}r\|_1^2$. This optimizes over encoders for that relaxed task. It has no obligation to implement the nominal positive laws. Comparing a lower bound on the average in (2) with this signed maximum also bounds the ratio of the corresponding maxima. The comparison concerns only the **excess over the efficient raw variance**. Neither the total variance nor a probability of guessing, time scale or training count is multiplied by that ratio.

## FCJ2 · NUMERICAL · A finite test on all raw cells

[The exact program](checks/laws.py) and [receipt](experiments/laws.txt) use 8626 raw labels including rejection and mixtures $(w,(1-w)/2,(1-w)/2)$ in packet order $f,g_T,g_X$. Both the probability vector p and the response matrix Q refer to the same raw measurement. The test changes no calibration input. Hats below indicate the pinned synthetic raw columns and computed target values. Each raw column has absolute sum error at most $\delta=2.3\cdot10^{-9}$ as in FCD4. For p use $(2-w)\delta$.

### Information matrix and score transfer

Let $S_0=10^{11}$. Round each synthetic score to $1/S_0$ and each synthetic probability to $10^{-20}$, and form K by summing the weighted outer products. Each true and synthetic score component is bounded by $L=\lfloor 2/(1-w)\rfloor+2$. For the true score use the population differences, positivity on every packet pair and the overlap correction as in FCD5. The program tests the synthetic values. For any Euclidean unit direction x the variational expression for $x^tJx$ maximizes $\sum_i(2a_i Q_{i,:}x-a_i^2 p_i)$ over $|a_i|\le\sqrt8 L$. The same restriction works for the unrounded synthetic array. Transfer the supremum in both directions, then add the score and mass rounding cost, bounded by $8(3L/S_0+8626 L^2/10^{20})<10^{-7}$ (synthetic total mass below 1.01). Thus
$$
 \|K-J\|\le\epsilon_K=8\delta(2L+(2-w)L^2)+10^{-7}<.001 .
$$
The positive-pivot test gives $K\succ .15 I$ and hence $J\succ .149 I$.

Write $\hat h_i$ for the rounded score and $\hat p_i$ for the rounded mass. Use $\underline p_i=\hat p_i-(2-w)\delta-10^{-20}$, skipping nonpositive lower bounds. Multiply $\hat h_i$ by the inverse of K rounded to 15 places and round each output to $1/S_0$, obtaining z. Since $\|\hat h_i\|_2\le\sqrt8 L$, the two roundings cost less than $10^{-9}$ in Euclidean norm. The program uses
$$
 \|v_i-z\|_2\le 10^{-9}+
 \frac{\epsilon_K(\|z\|_2+10^{-9})+
 (3\delta+(2-w)\delta(\|\hat h_i\|_2+10^{-9}))/\underline p_i+10^{-10}}{.149}.
$$
This follows by subtracting the two linear systems, bounding the unrounded ratio error via the true mass denominator, and allowing $10^{-10}$ for rounding the score. All square roots use outward integer bounds.

### Selecting the constraints

For E use 128 equal bins on the original band, two of the [XME1 panels](../phase-037-marginal-error/EIGHT.md) per bin. For T and X use 25 blocks per axis with even centers from $-24$ through 24 in [ACS1](../phase-035-alphabet/SPECTRA.md). For T the width parameter in that formula is 2. For X use the difference of the two square roots. Integrate the even powers of the Fourier block polynomials, as in FCD4. The three packet diagonals are denoted by $a,b,c$. Center the six coherence coordinates by subtracting a times the full-band values. Round the diagonals and eight slopes at $S_0$. From these form, again at $S_0$, the following per-bin numbers
$$
 \hat m=\tfrac{.92}{3}(a+b+c)+.08\{wa+(1-w)(b+c)/2\}, \qquad
 \hat y=.08\,(\text{eight centered slopes}) .
$$
At each cell, on each axis, select the union B of bins with $\hat m+z^t\hat y<0$. This defines test events, without using the unknown physical scores to select the bins. Neither the exterior nor the remaining bins are discarded from the sampling task. A union has the sums $\hat m_B,g=\hat y_B$ and diagonal sum $t_B$. XME2 and ACS1–3 with the overlap allowance in FCD4 give errors below $10^{-10}$ per unrounded integral here (at most $10^{-11}$ for each printed overlap). Even 128 times that bound with the two roundings costs less than $10^{-7}$ per summed coordinate. The mixed-state trace uses the inverse Gram matrix. Its distance to the identity is below $.0051$, so its contribution to the mean error is covered by $.0051|t_B|/3+10^{-7}$ including rounding. Positivity of the integrated packet matrix justifies the trace comparison.

Since one nominal positive decoder succeeds at $e=.00005$,
$$
 m_B\le\hat m_B+e+.0051|t_B|/3+10^{-7},\qquad
 \|y_B-g\|_\infty\le .000102=:d_0
$$
using the trace norm bound 2.02 on the slopes. Subtract the displayed mean ceiling, $z^tg$, $d_0\|z\|_1$ and the bound on $\|v_i-z\|_2$ times $(\|g\|_2+3d_0)$ from zero. Retain this value as $a_{iB}$ only if positive.

### Transferring to any eight directions at the larger tolerance

Write $B_0=\widehat Y^{-1}$ for the printed target inverse using the rows of FCD4. Its one-norm is below 64, and the largest $\|B_0x\|_2$ for $\|x\|_\infty\le1$ is below 94 by convexity and all 256 sign vectors. Each entry of $Y-\widehat Y$ has magnitude below $d_1=.000264$ by $2.02\tau+10^{-9}$. Therefore $3(94)d_1<1$ ensures invertibility. Compute $L_{iB}$ by rounding $B_0$ to $1/S_0$ and applying it to g. The check $\|g\|_1<2$ implies both one- and two-norm errors below $10^{-8}$. By the inverse identity,
$$
 r_{iB}=10^{-8}+
 \frac{94[d_0+d_1(\|L_{iB}\|_1+10^{-8})]}{1-3(94)d_1}
$$
suffices. Apply the largest of the single-cut bounds and positive combinations over all pairs and the triple. For each combination use integer weights
$\lfloor 10^{10} a_{iB}/(\|L_{iB}\|_{2,\mathrm{up}}+r_{iB})^2\rfloor$,
omitting zero-weight combinations. Round down each mass-weighted squared contribution at $10^{22}$.

For the signed control use $W=(K+\epsilon_K I)^{-1}$. Then $J^{-1}\succeq W$ and
$$
 \eta\le \hat p_R(1-\hat p_R)-\hat r^tW\hat r+2\cdot10^{-8},\qquad
 \|Y^{-1}r\|_1\ge
 \frac{\|B_0\hat r\|_1-64(8)\delta}{1+64(8)(2.02\tau+10^{-9})}.
$$
The first guard follows from $\|W\hat r\|_1<2$, the mass error and the linear perturbation in the quadratic form, whose omitted second-order term has favorable sign. The second applies the triangle inequality to $B_0 r=(I+B_0(Y-\widehat Y))Y^{-1}r$.

| Probe w | Cells contributing | Combined probability above | E alone, D above | Best individual cut per cell, D above | Combined D above | Signed maximum achievable below |
|---|---:|---:|---:|---:|---:|---:|
| .88 | 4010 | .141970 | .000044901 | .000048769 | .000050769 | .000009538 |
| .99 | 3605 | .117546 | .000117567 | .000117567 | .000126259 | .00000007024 |

At .88 adding the T cut to E wins on 926 cells, adding X to E on one. At .99 these counts are 224 and 68, respectively. T and X also have nonzero bounds separately. The table does not imply that every optimal dual uses all three axes. In particular it tests the full positive sampler against the **eight-event** signed task, with the same eight responses. It does not compare the entire positive sampler with an optimized signed maximum over every B. The tests are certificates selected after inspection. In the second mixture the gap ratio exceeds 1797, largely because the reference excess is small. A comparison of total variances would include the much larger raw variance terms.

## FCJ3 · PROVED · A single calibration test from the joint constraint

For each of the eight events choose a minimizer of [FCS1](PRICE.md) at $\tau$. Write $\sigma_j$ for the corresponding minimized operator norm. These minimizers exist by compactness for any S capable of nominal success. They may be different rules, which is the reason for distinguishing the nominal decoder from the trial columns in (1). By the intrinsic-noise identity of FCS2, for each j
$$
 \sigma_j^2\ge \|f_j\|_p^2 + y_j^tJ^{-1}y_j-
                         \operatorname{Var}_{\rho_*}(M^*d_j).
$$
The last standard deviation is at most $.04+\tau$ by centering the ideal effect at half the identity and bounding the operator perturbation. Put
$$
 u_j=\left(\sqrt{\hat y_j^t W\hat y_j}-\frac{\sqrt8\,d_1}{.38}\right)_+^2 .
$$
These are lower bounds on the middle terms since $.38^2<.15$, by the reverse triangle inequality. Use directed roots at 12 places. Thus
$$
 \max_j \sigma_j^2\ \ge\ D+\tfrac18\sum_j u_j-(.04+\tau)^2. \tag{3}
$$
A single maximizing event exists before training for each fixed S. It can depend on S. The FCS1 separating direction then works against all its acceptable trial scores. The argument would fail if the observed word variance were substituted for the variance of conditional scores. The adversary acts on raw POVM amplitudes.

## FCJ4 · CONDITIONAL · Count and scope

For w equal to .88, the [receipt](experiments/laws.txt) puts the right side of (3) above .002990645. Use a symmetric pair in [FCO2](OVERLAP.md) at $s=.00004$, $t=.00045725$. Drift is at most .00049725 and $e+s=.00009\le\tau$. The threshold $[e(1+s)/(2t)]^2$ is between .002989560 and .002989561. The single-cut-per-cell version of this **calculated bound** is below .002988647 and misses the threshold. The combined bound exceeds it. Thus no shared rule can succeed on the pair. At 3,100,000 launches, [FCH1](PACKING.md) with smoothing .012, symmetric likelihood and equal weights gives overlap above .1018365, exceeding the allowed .10. This excludes that budget including feedback. Only the separation threshold was tuned to distinguish the two certificates. A different bound might succeed with a single cut.

**FCJ5 · NO-GO.** This calculation alone does not improve the common count. It transfers the simultaneous cost to a binary test, but the loss in averaging the eight variances leaves its exclusion far below the [spectral test](COHERENT.md). It gives no evidence that an additional message is necessary at the stipulated accuracy. A stronger transfer would have to preserve the expensive directions, for example through common restrictions on the training distributions of the emitted labels. No laboratory data enter this comparison.
