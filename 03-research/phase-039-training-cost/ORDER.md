# One fixed reference for every prior and finite horizon

## Record check

13 December 2026. See [design](DESIGN.md), [register through 039-105](../../05-meta-and-planning/ROUTES-INDEX.md), [context](../../01-context/), [FCM3](MEMORY.md), [FCX2–4](WORDS.md), [the two endpoints](FEEDBACK.md) and [ID6–8](../phase-009-information-disturbance/EQUIVALENCE.md). The search on Fisher comparison, less noisy channels, chi-squared order, posterior risk and binary adaptive experiments is logged in the [bibliography](bibliography/). **CITED.** [Makur and Polyanskiy](../../00-references/measurement-equivalence/1609.06877v3.pdf), preprint v3, p. 7, Theorem 1, and [Hirche](../../00-references/measurement-equivalence/2610.03706v1.pdf), preprint v1, pp. 7–8, Proposition 2.1 and p. 10, Theorem 3.2, are comparison points for channel ordering and estimation. The analytic ingredients below are derived here. Priority remains undecided.

## FDO1 · NUMERICAL · Uniform comparison along each edge

Use the stationary family $E_j(z)$ of FDB1, $z\in[-1,1]$. Choose the fixed joint amplitude PURIFY and the spectral readout of the **transpose** of each matrix READOUT in [words.py](checks/words.py) after receiving its word. Keep the word and the outcome. Each call uses an independent copy with a fresh accessible qubit. This choice works on both edges. Each complete one-call output y has probability $p_y(z)=e_y+az h_y$. Define
$$
 f(z)=\sum_y h_y^2/p_y(z)
$$
on its constant support. This is Fisher information in the physical tilt coordinate x of FCX1, with orientation fixed as in FDB1. Information in z is $a^2 f(z)$. Denote the fixed experiment by R and any bare probe by B.

The [payoffs checker](checks/payoffs.py) repeats the upper test FCX2 for all bare inputs at the two extreme outer points and their common center. The comparator uses $K=H+iY$ with Hermitian Y from SKEW, row 2, and the listed word bounds on E. The fixed readout lower bound is the sum of $2 h_y t_y-p_y t_y^2$ over readout eigenvalues $t_y$, equivalently the trace expression of FCM3. The [receipt](experiments/payoffs.txt) gives outward bounds before transfer, in millionths.

| Position along 120 degrees | Bare upper | Fixed lower |
|---|---:|---:|
| $-2a$ | 545520 | 545615 |
| 0 | 545420 | 545516 |
| $2a$ | 545310 | 545418 |

Apply FDB2, or allow $10^{-5}$ per side as in FCX3. For each fixed readout the law and slope differences control the information by $2(2.26)\sum|\delta h|+2.26^2\sum|\delta p|$ since the ratios along interpolation are bounded by 2.26. The variational expression uses 1.7 in place of 2.26. For each bare input f is convex in z, and the variational lower bound for R is affine. Chord interpolation on each half therefore gives
$$
 f_R(z)-f_B(z)\ge\epsilon=.00007 .
$$
No direction or readout is reoptimized at an interior point. The auxiliary test Xsum in the same code also majorizes every assisted information at the rational endpoints by .5506 via the square in FCM3. This bound uses only positivity of the individual effects and the input metric. Exact normalization is unnecessary for the algebraic inequality. Transfer and convexity give $f_R,f_B<.551$ throughout.

## FDO2 · PROVED · A posterior identity and an information bound

Let Z be a fixed unknown coordinate with any prior supported on the segment. Let U be correlated with Z and the experiment conditionally independent of U given Z. For finite second moment of scalar U, writing $m=\mathbb E Z$ gives
$$
 \mathbb E[U\mid y]-\mathbb E U=a\,\mathrm{Cov}(U,Z)h_y/p_y(m).
$$
Indeed multiply by the predictive probability and expand the affine likelihood. Thus the reduction of Bayes mean squared error is $a^2\mathrm{Cov}(U,Z)^2 f(m)$. Subtract the two reductions using FDO1. This holds for the usual posterior mean without an unbiasedness constraint.

For mutual information use natural logarithms. The negative output entropy $F(z)=\sum_y p_y(z)\log p_y(z)$ has $F''=a^2 f$. With $M=\mathbb E[Z\mid U]$, the information about U is $\mathbb E F(M)-F(m)$ by the same affine dependence. Apply Jensen to $F_R-F_B-a^2\epsilon z^2/2$ to get
$$
 I(U;R)-I(U;B)\ge \tfrac12 a^2\epsilon\,\mathrm{Var}(M).
$$
These inequalities can be zero for an uninformative target U. Both are strict for $U=Z$ with a nonconstant prior.

## FDO3 · PROVED · Every finite number of adaptive queries

Take any bare policy with N positive finite calls. Reveal its independent seeds. Compare hybrids with the first j calls of this policy and $N-j$ independent fixed R calls. Replace the **last** remaining bare call. The common data C are the earlier bare history, all seeds and the subsequent R results. Their law is independent of which version occupies the replaced slot. Conditional on Z and the earlier history, the suffix uses fresh systems and ignores that slot. Conditioning also on the suffix therefore leaves the slot likelihood unchanged. Apply FDO2 at the posterior given C, then integrate. No such step would be justified for a suffix still adapting to the replaced result.

Summing proves weak domination in both criteria for any target as above. For Z itself the summed improvements are at least
$$
 a^2\epsilon\sum_j\mathbb E[\mathrm{Var}(Z\mid C_j)^2],
 \qquad \tfrac12 a^2\epsilon\sum_j\mathbb E[\mathrm{Var}(Z\mid C_j)] .
$$
The first is a decrease in squared risk and the second an increase in nats. The bounds are uniform over bare policies for any fixed nondegenerate prior. Each one-call likelihood relative to its value at zero lies in $[1-r,1+r]$, $r=.00089$, by FDB2. Relative to the prior the posterior density is therefore at least $[(1-r)/(1+r)]^{N-1}$. Taking the infimum over constants in the definition of variance gives the same fraction of prior variance. The conclusion holds also against a supremum without assuming its attainment.

## FDO4 · CONDITIONAL · Quantitative and minimax consequences

On the two known endpoints with equal priors the preceding uniform estimate can be improved. Each conditional affinity is at least
$$
 b_*=1-4.26\cdot 10^{-8}
 \ \le\ 1-\frac{.551a^2}{1+\sqrt{1-r^2}}
$$
by rationalizing $\sqrt{1-(ah/e)^2}$ and using FDO1 at the midpoint. Integrating the last observation first gives affinity at least $b_*^{N-1}$ for each common record. With endpoint laws P and Q of that record the mean posterior variance of Z is $\int 2PQ/(P+Q)$, at least squared affinity by Cauchy–Schwarz. Jensen in FDO3 gives respective gaps at least
$$
 Na^2\epsilon b_*^{4(N-1)},\qquad Na^2\epsilon b_*^{2(N-1)}/2 .
$$
At five million calls the squared-risk gap exceeds .00002 for the dimensionless endpoint labels $-1,+1$. For example bound the power below by $(1-10^6(1-b_*))^{20}$ by Bernoulli's inequality. This scale differs from physical tilt squared by a factor $a^2$.

The assisted strategy also has strictly lower **minimax squared risk** for the two endpoints than the whole adaptive bare class. Its Bayes risk as a function of the outer prior is continuous, positive inside and zero at either end, since the two finite transcript laws have common support. At an interior maximizer its derivative equals the difference of the conditional risks of its posterior mean. Differentiate the finite sum, where the terms differentiating the minimizing predictions vanish. Hence that rule equalizes its conditional risks and attains the maximum Bayes risk as a worst-case value. At this same prior every bare policy incurs a uniformly larger Bayes risk by FDO3, a lower bound on its worst case.

The [one-call guessing reversal](FEEDBACK.md) precludes a general simulation of all bare data from this fixed experiment. [Exponential and binary losses](FINITE.md) give other comparisons at specified counts. Classical feedback is allowed, a coherent record spanning launches is excluded, and the known-edge promise is essential. The original unknown-reader task in [phase 039](README.md) requires simultaneous positive output laws. None of these risk comparisons changes its resource counts.
