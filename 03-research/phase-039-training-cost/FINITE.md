# Finite decisions on two labeled LF4 paths

## Record check

13 December 2026. Rechecked [the register](../../05-meta-and-planning/ROUTES-INDEX.md) through 039-105, [context](../../01-context/), [earlier measurements](MEMORY.md), [FCY5](DESIGNS.md), [FCO1](OVERLAP.md) and [FCX1–4](WORDS.md). Searched prior records for Bayes risk, binary regression, posterior means, likelihood overlap, proper scoring and finite discrimination. The ideal detectors of 039-87 and 039-103–105 are replaced by the actual alphabet and two paths of 039-91. This is a decision about two known alternatives on a specified edge. Their separation in the training loss is unnecessary here.

**CITED.** See [the primary comparisons](bibliography/MEMORY-PRIORITY.md) including Sedlák–Ziman, Example 1, Datta et al., Theorem 3, and the general attainability claim of Das et al., Supplementary Material II, Theorem 4. Further targeted arXiv, APS and JMLR searches used “adaptive channel discrimination”, “classical feedback”, “Hellinger affinity”, “proper scoring” and “exponential loss”. [Reid and Williamson, JMLR 12 (2011)](https://www.jmlr.org/papers/volume12/reid11a/reid11a.pdf#page=30), p. 760 Table 2 and p. 794, connect Hellinger divergence, boosting loss and the half log odds. Compare [Salek et al., 2011.06569v3](https://arxiv.org/pdf/2011.06569v3#page=19), pp. 19–20, Theorem 14, on asymptotic discrimination exponents with feedback. Read selectively at locators. No full forward citation or priority search. No hardware change is claimed. Thresholds chosen after inspection.

## FDF1 · PROVED · Finite confidence risk

Fix edge $k=2$ or $5$ of FCX1 and use independent calls to the same unknown device. Write $B=-1$ for the center, $+1$ for the outer member. Each bare probe may depend on any prior classical history. Include all preparation labels and independent seeds. The comparison strategy uses the fixed FCX3 purification and a fresh two-level reference on each call, measured conditionally on the transmitted word and then discarded. Both sides know the two laws. The qubit readout is an additional resource.

Write $a=2t=.000393$, $r=.00089$. Midpoint probabilities q and slopes g per unit x give the two laws $q(1\pm z)$ with $z=ag/q$ on the support. Then $\mathbb E_q z=0$ and $|z|\le r$ by FCX3. The latter operator comparison also holds on a tensor product with identity after testing on any positive reference effect. Put $d=a^2 U$, $h=a^2 L$ using
$$
 (U,L)_2=(.545380,.545457),\qquad
 (U,L)_5=(.545490,.545556).
$$
Thus $\mathbb E_q z^2\le d$ for every bare choice and $\mathbb E_q z^2\ge h$ for the fixed reference readout. The reference lower certificate is a variational lower bound on the actual classical information.

For signed confidence $b\in\mathbb R$ use loss $\exp(-Bb)$. Given densities $P_\pm$ of the full record and prior $\pi=\Pr(B=+1)\in(0,1)$, minimizing the weighted loss pointwise gives half the posterior log odds. The risk is
$$
 2\sqrt{\pi(1-\pi)}\,A,\qquad A=\int\sqrt{P_+P_-}.
$$
For minimax risk take half the log likelihood ratio. Both conditional risks equal A, and the fair prior proves optimality. Null sets can be ignored since the supports coincide.

The one-call affinity $\mathbb E_q\sqrt{1-z^2}$ is at least $b_0=1-d/(1+\sqrt{1-r^2})$ for bare probes and at most $b_1=1-h/2$ for the reference. This follows by rationalizing the square root. At every common history the bare bound holds. Integrating the last conditional square root and iterating gives $A\ge b_0^N$ even with feedback. The fixed assisted choice gives $A\le b_1^N$ by independence. As $b_1<b_0$ on both edges this separates the risks for **every** positive finite N and every interior prior, and also separates the minimax risks. The actual half log likelihood ratio is bounded by $N\operatorname{atanh}r$.

## FDF2 · PROVED · Bounded confidence

Restrict both actions to $[-13,13]$. The bare lower bound persists. Clipping half the log likelihood ratio increases either conditional risk by at most $e^{-13}$, because only a correctly signed decision can become more expensive. The loss is bounded by $e^{13}$ and can be scaled to $[0,1]$ on both sides. For unscaled worst conditional risk at most $1/2$ the following budgets suffice for the assisted rule and fail for every bare strategy, respectively.

| Edge | Assisted sufficient | Bare insufficient |
| --- | ---: | ---: |
| 2 | 16,455,700 | 16,457,600 |
| 5 | 16,452,700 | 16,454,300 |

Indeed $\sqrt{1-r^2}>.9999996$ and $-\log b_0\le (1-b_0)/b_0<.5000003d$. At the bare counts $.5000003Nd<.693142$. At the assisted counts $Nh/2>.693157$, so $b_1^N+e^{-13}<1/2$. Here $.693147<\log2<.693148$ follows by summing $2\operatorname{atanh}(1/3)$ through degree 13 with geometric tail, and $e^{-13}<.000003$ follows from the positive exponential series through degree 20. This decision scores confidence. It does not assign unit loss to every wrong sign.

## FDF3 · PROVED · A two-sided overlap estimate with exponential normalization

An ordinary binary decision uses unit loss for a wrong label. The affinity upper bound alone can overestimate this risk. We need the full terminal factor from [FCO1](OVERLAP.md). The following two reductions concern **bounds only**. They do not supply an additional physical detector.

First increase the information available to the bare decision maker. At a given history let $s_0=\mathbb E_q z^2\le d$. Refine the next letter under q by replacing z, with probability $(d-s_0)/(r^2-s_0)$, by a draw from $\{-r,r\}$ of mean z. Otherwise keep z. Denote the result by Z. The refined midpoint law tilted by $1\pm Z$ recovers the original two laws upon forgetting the refinement, since $\mathbb E[Z\mid z]=z$. The new conditional second moment is exactly d. The policy ignores the refinement, so every original strategy is a coarsening of such a transcript. For the reference side decrease information by independently erasing the entire observation with probability $1-h/s_0$, where now $s_0\ge h$. Erasure has score zero and the retained observations have unchanged scores. The resulting conditional second moment is h. This uses only the known endpoint laws and can be done classically after collecting the data.

Write D for the resulting constant second moment d or h. At each step let the conditional midpoint be q and update the half log likelihood and weight as in FCO1 by
$$
 (y,w)\mapsto(y+\operatorname{atanh}Z,\ w\sqrt{1-Z^2}),\qquad (y_0,w_0)=(y,1).
$$
Then $\mathbb E w_j\le (1-D/2)^j\le e^{-jD/2}$. Let $F(v,y)=e^{-v/2}\mathbb E\exp(-|y+\sqrt v\,G|)$ with standard normal G. For $c>0$, $V=c+ND$, set
$$
 I_1=D/\sqrt c+2\sqrt V,\quad
 I_2=D/c+\log(V/c),\quad
 I_3=D/c^{3/2}+2/\sqrt c,
$$
$$
 \epsilon=e^{D/2}\left[
 r(1-r^2)^{-5/2}(.399r I_1+.0807 I_2)+.1 D(I_1+I_3)\right].
$$
Uniformly in the starting shift y,
$$
 \left|e^{V/2}\mathbb E[w_N F(c,y_N)]-e^{V/2}F(V,y)\right|\le\epsilon .
$$

Indeed in FCO1 the conditional Taylor quadratic term now equals $-DK(v,y_j)$ exactly. All third derivative and variance remainder bounds there can retain the factor $e^{-v/2}$ from the Gaussian kernel for $v=c+(N-j-1)D$. For the variance remainder this holds over the whole interval $[v,v+D]$. Thus both signs of the one-step error are bounded by
$$
 e^{-v/2}\big[rD(1-r^2)^{-5/2}(.399r/\sqrt v+.0807/v)
 +.1 D^2(v^{-1/2}+v^{-3/2})\big].
$$
Multiply by $w_j$, integrate, and telescope. The normalized factor is at most $e^{(V-v-jD)/2}=e^{D/2}$. The three decreasing power sums times D are bounded by the displayed first terms plus integrals. Keeping the exponential factors is essential in this regime.

For the terminal comparison,
$$
 F(c,y)\le e^{-|y|}\le \frac{e^{c/2}}{1-\sqrt c}F(c,y),\qquad 0<c<1 .
$$
The first inequality follows from $F_v\le0$ in FCO1. The second uses the triangle inequality and $\mathbb E\exp(-\sqrt c\,|G|)\ge1-\sqrt c$. Moreover $F(V,y)\le F(V,0)$ since the Gaussian mass of every interval of fixed length is maximal at zero, applied to the level sets of $e^{-|\cdot|}$. Direct integration gives
$$
 \sqrt{2/(\pi V)}(1-1/V)\le e^{V/2}F(V,0)\le\sqrt{2/(\pi V)}
$$
by bounding the Gaussian exponential between $1-z^2/(2V)$ and 1 inside the integral against $e^{-|z|}$.

## FDF4 · CONDITIONAL · A fixed count for zero–one loss on both paths

Under the stationary product model above, take $N=50\,000\,000\,000$ and fix either edge. Scale each probability of error by $2e^{Nd/2}$. Every adaptive bare strategy has scaled fair-prior error above **.0112**, hence also scaled worst conditional error above .0112. The repeated qubit readout allows scaled worst conditional error below **.0108**, hence also scaled fair-prior error below .0108.

For the bare lower bound use FDF3 with $y=0$, $D=d$, $c=.01$. Twice the optimal fair-prior error of the refined transcript is $\mathbb E[w_N e^{-|y_N|}]$ by the pointwise likelihood minimum. The scaled lower bound is
$$
 e^{-c/2}[\sqrt{2/(\pi V)}(1-1/V)-\epsilon].
$$
For the reference upper bound take $D=h$, $c=.0001$. A prior with odds $e^{2y}$ gives twice the optimal average error $\mathbb E[w_N e^{-|y_N|}]/\cosh y$. Thus the scaled upper bound for every prior is
$$
 e^{-N(h-d)/2}\frac{\sqrt{2/(\pi V)}+\epsilon}{1-\sqrt c}.
$$
The endpoint priors have zero Bayes risk. The bound for every prior guarantees a single randomized test with both errors at most that bound after scaling. Indeed the achievable error pairs form a compact convex set on the finite transcript space. If it missed the closed lower rectangle with this corner, strict separation would give a nonnegative separating normal, hence a prior contradicting the bound. Equivalently choose a likelihood threshold equalizing the errors, randomizing at a tie.

For both paths and choices of c,
$$
 4211<V<4214,\quad 64.88<\sqrt V<65,\quad D<8.43\cdot10^{-8},\quad N(h-d)/2>.254 .
$$
Consequently $I_1<130$. The pairs $(I_2,I_3)$ are bounded above componentwise by $(13.1,21)$ and $(18.1,201)$ respectively. For the logarithms use $e^{13}>421400$ and $e^{18}>42140000$ by summing through degree 39. The prefactor $e^{D/2}(1-r^2)^{-5/2}<1.00001$ gives $\epsilon<.001$ and $.00135$ respectively. With $.7978<\sqrt{2/\pi}<.7979$ and $e^{-.254}<.776$ by the cubic lower exponential sum, the two checks reduce to
$$
 .995[(.7978/65)(1-1/4211)-.001]>.0112,\qquad
 .776[(.7979/64.88)+.00135]/.99<.0108 .
$$

The absolute error levels here are extremely small, of order $10^{-917}$, and the count is a mathematical witness. They provide no practical five-percent threshold. The comparison presumes the exact endpoint laws, stationary independent calls, the full conditional reference readout and no leakage. No superiority follows for the unknown-device training criterion, for arbitrary paths or for an implementation with unbounded systematics.
