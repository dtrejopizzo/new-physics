# CLOSED · A sharp local storage law and a finite-noise converse

## Record check

[Design](DESIGN.md), [screen](bibliography/), [shared reference](../phase-1241-shared-reference-risk/FINAL-MEMO.md), [recycled upper bound](../phase-1244-recycled-stream/FINAL-MEMO.md). Use N independent equatorial launches, common phase θ, independent flagged survival p>0, and squared chord risk. The only asymmetric auxiliary is one independent d-level reference available after the last kick, free of noise here. Every intermediate instrument is covariant for simultaneous second-rail phase rotations, with invariant initial memory and neutral classical outcomes. Every retained quantum system carries its representation of the same rotation by ξ_t after launch t including erasures. Kicks are unobserved independent centered Gaussian variables of variance a. Invariant final POVMs and arbitrarily large memory are allowed. A noiseless charged bypass, correlated side probe or earlier reference interaction changes the experiment.

## SD1245A · PROVED · Exact noiseless slope of optimal risk

For fixed kicks, push each memory rotation backwards through its preceding covariant instrument. It rotates the input memory and incoming probe together. Iterating leaves the initial state invariant and replaces the phase at surviving launch i by

    θ + Σ_{t≥i} ξ_t.

This holds branchwise for adaptive instruments because outcome labels are neutral. Thus every strategy is a postprocessing by an invariant POVM of these virtual noisy probes and the late reference. Conversely storing each surviving probe unchanged realizes exactly this experiment under the common rotations. This converse construction uses unrestricted storage. Integrating the kicks gives a finite-dimensional signal state. By SR1241A the minimax risk is 2−2c times the signal harmonic norm in the sense R=2−2cA, with c=cos(π/(d+1)) and A the norm averaged over flags. The optimal sine reference achieves this. Fixed inferior references can only increase risk.

Conditional on the flags, write n for survivor count, k_t for number received by time t, and P_j=binom(n,j)/2^n. In adjacent weight sectors j,j+1 let X_t,Y_t be prefix counts of two independent uniform strings of the respective weights. The normalized block has entries

    B_xy(a)=exp(−a Σ_t (X_t(x)−Y_t(y))²/2) / √(binom(n,j) binom(n,j+1)).

Then A is the flag average of Σ_j √(P_j P_{j+1}) ||B(a)||₁ because the harmonic blocks have orthogonal domains and ranges. Empty sums are zero.

At zero B is the outer product of the two normalized constant vectors. Its trace norm right derivative is the constant-to-constant entry of B' plus the nuclear norm of B' projected off both constants. Indeed the dual maximizers at zero map the right constant onto the left one, with an arbitrary contractive complementary block by norm saturation. The directional derivative maximizes the real pairing with B' over these maximizers: the lower bound uses any fixed maximizer, and for the upper bound take a convergent subsequence of maximizers at positive arguments approaching zero. The constant entry is −Σ E(X_t−Y_t)²/2. The complementary matrix is UV* where columns are centered prefix counts divided by the square root of the respective string count.

For n≥2 the Gram U*U equals j(n−j)G with

    G_tu = min(k_t,k_u) [n−max(k_t,k_u)] / [n²(n−1)].

Indeed distinct bits have covariance minus the individual variance divided by n−1 by fixed total. V has the same Gram form with j replaced by j+1. By polar decomposition the nonzero singular values of UV* are those of G times √[j(n−j)(j+1)(n−j−1)], also valid for zero product. Hence the exact right derivative R'(0+) equals c times the flag average of

    Σ_j √(P_j P_{j+1}) [ Σ_t (k_t/n)²
        + (√(j(n−j))−√((j+1)(n−j−1)))² Tr G ].

At n=1 omit the covariance term, and at n=0 use zero. This derivative optimizes over measurements at each noise level. Any fixed protocol attaining the noiseless optimum has at least this lower right slope by pointwise comparison.

Conditional on n≥1, uniform spacing of survival times gives mean first sum (N+1)(2n+1)/(6n) and for n≥2 mean Tr G=(N+1)/(6n), by summing k² and k(n−k) with expected duration (N+1)/(n+1) after each survivor. The squared root difference is at most |2j+1−n|. Its affinity-weighted sum is at most √(n+1) by replacing each affinity by the arithmetic mean and using the binomial second moment on each shifted term. The sum of affinities tends to one by SR1241B. Since n tends to infinity in probability for fixed p and the normalized expressions are bounded, for fixed d

    lim R'(0+)/N = c/3.

RC1244A obtains c/2 asymptotically with streaming. Thus linear order is necessary at optimal noiseless risk for d≥2. This is a derivative before the large-N limit, not a uniform linear approximation at fixed positive noise. A protocol ignoring all probes has zero slope and risk two.

## SD1245B · PROVED · Finite-noise obstruction

For a>0, first grant a perfect phase standard for the virtual signal alone. Average over uniform θ and unwrapped Gaussian ξ. Apply the directional derivative ∂θ + Σ h_t ∂ξ_t to the joint density of parameters, flags and outcomes. The squared score expectation is bounded by

    J(h)=Σ h_t²/a + p Σ_i (1+Σ_{t≥i}h_t)².

The prior score has the first variance and zero cross term by conditional score centering. For each surviving pure product the measurement score variance is at most four times the squared norm of the state derivative orthogonal to the state: apply Cauchy-Schwarz to each effect and sum, dropping the imaginary parallel term. Orthogonal single-site derivatives add in squared norm with factors (1+Σ h_t)²/4. This also covers arbitrary POVMs by using their trace measure in finite dimension. Averaging flags gives the second term.

Integration by parts against sin(estimate−θ) gives mean cosine equal to its correlation with the joint score, by periodicity and Gaussian decay. Thus (1−R/2)²≤JR and R≥1/(1+J) for uniform risk, hence also minimax. Restore the independent finite reference by SR1241A. With r=2−2c the lower bound becomes r+(1−r/2)/(1+J).

For N=100000, p=4/5, d=1391 choose a=2·10⁻¹³ and h_t=−apt. Substitution gives J=pN−ap²Σ t²+a²p³Σ_i(Σ_{t≥i} t)². The [rational calculation](checks/bound.py) bounds r below by x²−x⁴/12 with x=3.14159/1392 using the [Machin enclosure](../phase-1241-shared-reference-risk/FINAL-MEMO.md). The bound increases with r. The [receipt](experiments/bound.txt) gives risk at least 0.000017600025, above the benchmark. Larger noise is also excluded by adding independent random prefix rotations to the virtual experiment, a covariant degradation. Together with RC1244B the critical variance lies between 1.1·10⁻¹³ and 2·10⁻¹³ inclusive. This is a comparison across all allowed storage protocols, not just the recycled decoder.

## OPEN

Can a sequential device close the coefficient gap from 1/2 to 1/3? More fundamentally, admitting the reference during acquisition invalidates the pullback unless its transformation and noise are also tracked. Test that resource boundary before extending the lower bound to physical instruments. Priority and device implementation remain open.
