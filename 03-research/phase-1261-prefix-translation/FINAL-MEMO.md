# CLOSED · A conditional translation test for causal phase receivers

## Record check

[Design](DESIGN.md), [screen](bibliography/), [FR1260](../phase-1260-flat-reset-converse/FINAL-MEMO.md), [harmonic contraction](../phase-1258-reset-width-converse/FINAL-MEMO.md). Keep the same invariant resource and uniform chord loss. Allow arbitrary causal instruments with classical phase-sensitive feedback. Only records irreversibly classical by the cut are tested. No bitwise classical representation of symmetric states is required.

## PT1261A · PROVED · Prefix translation

Condition on flags and independent seed along any sequence with n survivors tending to infinity, d/√n→D in (0,∞), and excess uniform risk o(1/n) over the unrestricted optimum. At m=floor(αn), 0<α<1, let B be any fixed-dimensional tight real statistic of the prefix record, possibly scaled with n. Use the following auxiliary experiment.

* Draw l uniformly from the d reference sites starting at zero, ignoring the known translation, and use the corresponding basis input. Set Q=l/√n.
* Draw independent fair binomial weights k,h of lengths m,n−m. Feed a normalized symmetric weight-k prefix and let X=(k−m/2)/√n, H=(h−(n−m)/2)/√n. H is independent of the prefix.
* Take any weak subsequential limit of (Q,X,H,B). Then Q is uniform on [0,D], X,H are independent centered normals of variances α/4,(1−α)/4 independent of Q by the binomial CLT. In this limit

    Law(B | Q=q,X=x) = K(x+αq,·)

for one probability kernel K almost everywhere. This concerns limiting disintegration, without claiming pointwise convergence of finite conditional laws.

Proof. Put T=Q+X+H. Conditional on l and J=k+h, the prefix record has exactly the same law as for the full symmetric weight-J signal. Indeed its Schmidt expansion over prefix weights has squared coefficients choose(m,k) choose(n−m,J−k)/choose(n,J). Orthogonal suffix weights remove cross terms before feedback on later probes. This uses causality.

Write P(l,J) for that law. The harmonic bound applies to any such irreversible record by Cauchy-Schwarz on the two branch vectors, including all later decoding. On every compact interior Q interval and bounded T interval each edge weight is ≥c/n by the sine and central binomial estimates of FR1260B. Hence the sum of squared root distances over these edges is o(1). For each lattice T, compare every interior l with a common central site at that T. By telescoping, squared TV is at most d times the sum of the squared root distances on that line (enlarge the interior interval to include the central site). Averaged over lattice T with mesh 1/√n this is o(1). Thus in bounded test integrals one may replace all these kernels by the central one: each T has mass O(1/√n), and Cauchy-Schwarz bounds the integrated error.

On compact T intervals the conditional weights of l given T are proportional to the fair binomial mass at J=n/2+√n(T−Q). By Stirling's formula these are uniformly proportional to exp(−2(T−Q)²)(1+o(1)). Riemann sums therefore give a continuous limiting conditional average for each continuous Q test. Removing endpoint strips costs at most their uniform prior mass, and T tails vanish uniformly by bounded second moments. Testing products of bounded continuous functions of Q,T,B gives B independent of Q given T in the limit.

For any bounded continuous test of B let g(q,x) be its conditional mean given Q,X. Gaussian conditioning gives

    E[test | Q=q,T=t] = (g(q,·) * φ_v)(α(t−q)),    v=α(1−α)/4,

where φ_v is the centered normal density of variance v. The left side depends only on t. Hence the functions s ↦ g(q,s−αq) have identical Gaussian convolutions for almost every q, first almost everywhere in the argument and then everywhere by continuity. Convolution is injective on bounded functions: multiply the difference by exp(−s²/(2v)). The resulting finite signed measure has entire bilateral Laplace transform by Gaussian domination, zero on the real line by convolution, hence zero Fourier transform and zero measure. A countable determining family of tests gives the stated kernel (equivalently take the conditional law given X+αQ).

## PT1261B · PROVED · Residual width and a charge-only obstruction

Suppose W/√n→w finite, reference offset divided by √n tends to a, and Y is cumulative irreversible net outgoing charge through m. Set B=(Y−m/2)/√n. Conservation gives 0≤a+Q+X−B≤w in the limit and ensures tightness. For S=X+αQ the conditional density of Q given S is positive throughout (0,D). Since B is conditionally independent of Q given S,

    a+S+(1−α)D−w ≤ B ≤ a+S    almost surely.

Thus the retained charge conditional on S,B must accommodate the entire translated span (1−α)D. A receiver whose limiting discharge law depends only on Q+X cannot saturate. Indeed a conditional probability test would then satisfy F(z)=G(z−(1−α)q) for almost every z,q in R × (0,D). Overlapping intervals force G essentially constant (use a dense countable set of good z), hence the same fixed B law for all S. The displayed moving bounded interval makes this impossible since S has full support. This exclusion allows nonmonotone responses. The charge-only assumption here concerns the entire prefix output law, not each individual gate.

If a device with typical flags and seeds in the FR1260 regime saturates, their nonnegative conditional excess times n tends to zero in probability by Markov's inequality. The test therefore applies along selected good sequences. A uniform exclusion follows for classes whose every convergent subsequence obeys the charge-only restriction, by compactness and contradiction.

## OPEN · Consistency across cuts

The support condition alone does not rule out finite w≥D. At a single cut B=a+S satisfies it and conditional independence given T follows by Gaussian regression. This is a statistical example only. Implementing it by learning the initial charge could destroy phase coherence. Next test whether the translated kernels at multiple cuts admit a common causal instrument preserving the adjacent coherences. See the [exact finite checks](checks/prefix.py) and [receipt](experiments/prefix.txt). Priority remains open.
