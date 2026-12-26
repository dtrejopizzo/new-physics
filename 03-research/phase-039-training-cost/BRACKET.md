# What finite games decide at an inclusive confidence floor

## Record check

13 December 2026. Revisited the [register](../../05-meta-and-planning/ROUTES-INDEX.md) through 039-131, [context](../../01-context/), [design](DESIGN.md), [criterion](CRITERION.md), [finite overlap](OVERLAP.md), [prior comparisons](bibliography/) and [sufficient schedule](SIGNED.md). Searched the record for attainment, strict loss, inclusive confidence, nested margins, posterior decisions and the integer branch in FCG1–2. Keep the original LF4 problem for FEV1–3. FEV4–5 use a different commuting example to test the role of equality. No change to the physical model is inferred from that example.

**CITED.** The primary minimax comparison is [Duanmu, Roy and Schrittesser, 2212.13250v1](https://arxiv.org/pdf/2212.13250v1#page=14), pp. 14–15, Condition RC and Theorems 4.8–4.9, (4.5), including their reference to Sion. It gives a least favorable countably additive prior for compact parameters and upper semicontinuous risks. It does not assert attainment by the learner. See also the compactness and finite game sources in FCG1–2. Targeted arXiv, journal and specialist index searches used “statistical decision minimax upper semicontinuous loss compact prior”, “zero sum compact games”, “computability semicontinuous maximum”, “randomized sample complexity strict confidence” and “attainment”. Historical ICM material, Weihrauch–Zheng on effective analysis and asymptotic stochastic games were index screens only. No full forward citation search, priority inference or new hardware proposal.

## FEV1 · PROVED · A least favorable prior inside the encoder choice

Write $O_N(e)$ for the supremum, over a single fixed encoder S and randomizations of learner trees, of worst-device success with loss strictly below e. Write $C_N(e)$ for the corresponding closed threshold. All path probabilities, loss suprema and private decoder coins are as in FCG1. For each fixed S and a finite positive measure $\lambda$ on the compact raw ball, define
$$
 B_0^S(\lambda)=\sup_K\int {\bf1}\{L(S,M,K)<e\}\,d\lambda(M),
 \qquad B_{j+1}^S(\lambda)=\max_\rho\sum_{i=1}^9 B_j^S(p_i(\rho,S,\cdot)\lambda).
$$
Here K is a permissible tuple of output kernels, $\rho$ a trusted qutrit probe, and $p_i$ the word probability. The unnormalized update includes the branch probability. Then
$$
 O_N(e)=\sup_S\min_{\pi} B_N^S(\pi)
$$
with $\pi$ ranging over countably additive probability measures on the raw ball. Preparations in the recursion can be pure. No common minimizing prior for different encoders is asserted.

Indeed, at fixed S the failure risk is upper semicontinuous in M by FCG1, bounded and affine under independent mixing of learner trees. Thus Condition RC and the cited minimax theorem apply. Equivalently the success of each deterministic tree is lower semicontinuous in M. Integrating this function gives a lower semicontinuous affine payoff on the weakly compact space of priors. For any level strictly below the minimum over priors of the supremum of those payoffs, finitely many trees suffice to exceed the level pointwise in the prior, by open covering. The joint payoff image in finite dimensions is convex. Its closure still misses the lower orthant at that level by compactness of priors and lower semicontinuity. Strict separation gives a nonnegative normal, hence a mixture of these trees beating the level for every prior, including point masses.

For a fixed prior, mixing cannot increase the supremum. Splitting deterministic trees by the first word proves the recursion even if a terminal supremum is not attained. Each $B_j^S$ is a supremum of linear integrals of functions in $[0,1]$, hence convex and Lipschitz in the total mass norm of signed differences. The probe objective is therefore continuous and convex in $\rho$, giving a pure maximizer by spectral decomposition. This argument only concerns the value, and leaves the outer supremum over S intact. Exchanging that supremum with the prior could reveal the prior before the encoder is fixed.

## FEV2 · PROVED · Two finite games per count and resolution

For $e>0$,
$$
 O_N(e)=\sup_{s<e} C_N(s),\qquad C_N(e)=\lim_{s\downarrow e}C_N(s).
$$
The first equality follows from the increasing open cover of the raw ball in FCG1 applied at any confidence strictly below the achieved worst success. For the second, the closed value is attained by upper semicontinuity and compactness in FCG1. Extract a common limiting encoder and randomized tree law along decreasing thresholds, first testing at any fixed larger threshold, then use continuity from above. This also proves right continuity at zero. Extend values by zero for negative thresholds.

At one resolution use FCG2's rational approximation error $\xi>0$, a rational upper bound $\tau$ on the lift error tending effectively to zero, device net of size J and a single closed binned threshold s. Let $G_N(s)$ be the maximum worst-net success with one common S and at most $1+J$ trees. The value at rational s is algebraic and comparisons to rational floors are decidable by the stated real-algebraic tests. For fixed S the dominated payoff vectors, obtained by lowering any coordinates of a finite tree's J-vector within $[0,1]$, form a compact set by upper semicontinuity. Their convex hull is compact, and Carathéodory reduction gives the support bound even for expected payoffs at equality. Write $r=3\xi+\tau$, $b=2N\xi$. Then
$$
 C_N(s-r)-b\le G_N(s)\le C_N(s+r)+b.
$$
Indeed transferring either way costs at most $2\xi$ for the raw measurement, $\xi$ for the binned target, at most $\tau$ to lift, and b in transcript TV by sequential coupling. In the first direction use binning and finite support reduction. In the reverse direction use the mixed conditional lift of FCG2. The same S is used throughout each transfer.

Define
$$
 l_N(e)=\max(0,G_N(e-2r)-b),\qquad
 u_N(e)=\min(1,G_N(e+r)+b).
$$
Then
$$
 C_N(e-3r)-2b\le l_N(e)\le O_N(e)\le C_N(e)
 \le u_N(e)\le C_N(e+2r)+2b .
$$
The lower game actually supplies a policy working at closed loss $e-r$. As resolutions tend to zero the bounds converge to $O_N(e)$ and $C_N(e)$ respectively. Running maxima of the lower bounds and running minima of the upper bounds make both approximations monotone. All learner randomization takes place **after** fixing S.

## FEV3 · PROVED · What the count bracket converges to

For the [fixed design](DESIGN.md) use $e=.00005$, $c=.95$ and the verified sufficient cap $H=2\,988\,000\,000$ of [FEH6](TRACE.md), whose confidence is strictly greater than c. At each resolution take the first N with $u_N(e)\ge c$ and the first N with $l_N(e)>c$, using H if the latter has not yet been certified. Using the running bounds, these are increasing and decreasing integer bounds, respectively, on the exact minimum. They stabilize after some finite resolution at
$$
 N_-=\min\{N:C_N(e)\ge c\},
 \qquad N_+=\min\{N:O_N(e)>c\}.
$$
Indeed the list through H is finite and every strict comparison eventually resolves. There is no effective stopping test from stability alone. A common value certifies the answer. At any N the only remaining case is $O_N(e)\le c\le C_N(e)$. If $O_N(e)<c$, that count fails. If $O_N(e)=c$, it works exactly when the open success value is attained. The original simultaneous sequence in FCG1–2 still handles this logical distinction.

There is a quantitative convergence statement even without a bound on the slopes of these value functions. For any fixed finite cap and unit square of thresholds and confidences, give counts beyond the cap the sentinel value $H+1$. Without assuming a sufficient schedule elsewhere in the square, use the same sentinel for both empty tests. For a fixed N the unresolved area is bounded by
$$
 \int_0^1 (u_N(e)-l_N(e))\,de\le 5r+8N\xi.
$$
Indeed translate the two integrals of $C_N$ by $2r$ and $-3r$ and cancel the common part, using $0\le C_N\le1$. The area where any count up to H is unresolved is at most $5(H+1)r+4H(H+1)\xi$, capped at one. For each fixed confidence other than finitely many ties at a fixed e, the count resolves if none of the finitely many $C_N$ jumps there. Each monotone $C_N$ has only countably many jumps. Neither the area bound nor this exceptional-set argument removes a specified rational pair from the exceptional set.

## FEV4 · PROVED · A commuting calibration control with an exact tie

Here is a control for the quantifiers. It changes the POVM, requests and device set. It preserves qutrit probes, arbitrary adaptive classical feedback, a common alphabet with dedicated rejection, positive readout kernels, open $e=.00005$, inclusive $c=.95$ and a stationary device. It is **not** a counterexample on LF4.

Take $Z=\operatorname{diag}(-1,0,1)$, $u=.02$, $t\in[-1,1]$ and
$$
 P_t=(1/2+bt)I+u Z .
$$
The bright effect is $P_t$, split uniformly over 8625 cells. The rejection effect is $I-P_t$. Any bright encoder gives only a parameter-independent random refinement of the bright bit. Its conditional distribution given brightness is independent even of the probe. Conversely every encoder preserves the bit. The device set is a segment within TV .0005 of $P_0$ for the b chosen below. All effects are positive.

Put $H_0=10\,000\,000$. For fixed b let $A_n(b)$ be the optimal fair-prior accuracy of testing $t=\pm1$ with n probes. At $b=.0001$ the conditional midpoint bright probability p belongs to $[.48,.52]$. Its endpoint affinity satisfies
$$
 \sqrt{p^2-b^2}+\sqrt{(1-p)^2-b^2}
 \ge1-b^2(1/p+1/(1-p))>1-4.3\cdot10^{-8}.
$$
Thus even adaptively the full affinity exceeds .57 by backward conditioning and Bernoulli's inequality. Cauchy–Schwarz on the difference and sum of square roots bounds TV by the square root of one minus squared affinity, below .9. Hence $A_{H_0}(.0001)<.95$. At $b=.0005$ use $p=.5$ repeatedly and majority vote. For either endpoint the error is at most $\exp(-2H_0b^2)=e^{-5}$ by the bounded-variable argument in [FCL2](LEARNING.md).

The value is continuous in b by sequential coupling with discrepancy at most $n|\Delta b|$. The deterministic optimum is achieved among finite trees using only Z eigenstates, since at fixed other nodes the objective is affine in the probe at each node. Thus $A_n$ is the maximum of finitely many rational polynomials. Take b to be the first root of $A_{H_0}(b)=.95$ in this interval, an algebraic number strictly between the endpoints. Let n be the first count at that b with accuracy .95, which exists by padding. The optimum can be equalized by mixing it equally with its reflection, swapping the two extreme eigenstates, complementing observed bits and reversing the final sign. Each endpoint then has conditional accuracy .95.

Fix the target bright effect $T=I/2+RuZ$ where $R=e/b\in(.1,.5)$. This is .08 times $I/2+(Ru/.08) Z$ plus .92 times its mixed-state law. One can use the same binary marginal on each requested axis, or spread its two bins according to fixed known densities on disjoint intervals, preserving the decision by binning and conditional sampling. The two delayed requests can share the bit. There are no claims about canonical targets in this control.

At any leaf the probability of reporting the target bin is an affine function of the bright probability, with slope d and midpoint $1/2+v$ for some v. Thus the worst-state bin error is
$$
 |v+d b t|+u|d-R|.
$$
The larger endpoint error is at least $|d|b+u|d-R|\ge Rb=e$ since $u>b$. No action passes at both endpoints. Consequently a learner succeeding at both endpoints with confidence c gives a test with accuracy at least c, by labeling the action with its unique successful endpoint whenever there is one. Fewer than n calls are impossible. With closed loss e the choice $d=R,v=0$ succeeds everywhere with no training.

## FEV5 · PROVED · Exact feasibility can require infinite support and arbitrarily small margins

Use the equalized endpoint test at n, producing a sign B. Before the decoder is fixed take a further independent learner coin $\varepsilon$ uniform on $(0,h)$ with $h=.05/(H_0 b)<1$. Set
$$
 d=R,\qquad v=-B e\varepsilon .
$$
The two conditional bin probabilities $1/2+v\pm R/2$ lie in $[0,1]$. This coin is scored as learner randomization. The bin error is $e|t-B\varepsilon|$. At either endpoint the correct sign alone passes. At $0<|t|<1$ the matching sign always passes and the opposite sign passes if $\varepsilon<\delta=1-|t|$. The probability of the opposite sign is at most $.05+n b\delta$ by coupling with the nearer endpoint. Thus failure is zero for $\delta\ge h$, including the center, and otherwise at most
$$
 (.05+nb\delta)(1-\delta/h)\le .05 .
$$
The count n is therefore exact. Replacing the uniform coin by $h 2^{-k}$ with $k=\min\{j\ge 1:h2^{-j}<\varepsilon\}$ preserves the success guarantee and gives countable support.

Suppose instead that the learner used finitely many trees at this count. Any reachable leaf incapable of passing at either endpoint would give a strict improvement over .95 in the endpoint test by guessing randomly on that leaf. All bright and rejection probabilities are positive, and a null refined word is null on the whole segment. Thus every positive-probability leaf must pass at one endpoint. Its error at the opposite endpoint is strictly greater than e, since the sum of its two bin errors is at least $2e$. There are finitely many such leaves, so for some $\eta<1$ sufficiently close to one their labels still identify every success at $t=\pm\eta$. The resulting test would achieve accuracy at least .95 for this closer pair.

This is impossible. Simulate the closer pair from the endpoints by independently replacing each observation with probability $1-\eta$ by a draw from the nominal law at the chosen probe. This identity uses affinity of $P_t$ in t and survives feedback. Conditional on any replacement mask the accuracy cannot exceed the optimum endpoint accuracy .95, and conditional on all replacements it is exactly .5 under the fair prior. The average is bounded by $.95-.45(1-\eta)^n$. This proves the finite-support obstruction.

Even with arbitrary support, any uniform smaller threshold $s<e$ is impossible at c. At $\eta<1$ close enough to one the larger bin error for the pair $\pm\eta$ is at least $R b\eta>s$, again forcing a forbidden test. Thus $O_n(e)=.95$ is attained, $C_n(e)=1$, and every closed smaller threshold gives value strictly below .95. In particular an equality decision based only on finite support or one fixed margin would reject a feasible case. The example does not prove that the integer-sequence quantifier is logically indispensable in every equivalent criterion.

## Limits

The fixed-S prior formula, finite interval tests and control supply neither a numerical resolution of the LF4 bracket nor a proof of undecidability. An LF4-specific argument must separate the closed and open decision boundaries from the prescribed point, or handle any residual equality directly. A nearby confidence, a change of drift set and an almost-everywhere result cannot settle that question.
