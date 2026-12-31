# CLOSED · Finite dispersion with positive failure counts

## Record check

[596-1](../phase-596-coherent-rank-test/FINAL-MEMO.md) reopens for positive error rates. [Search limits](bibliography/README.md). Allocations, thresholds and spectral deviation budgets chosen after design. The two designs below are alternatives to be chosen before observations.

## LRA1 · PROVED · Length on the real unit sphere

Use CRT2 with true rank failure q≤0.00028, each signed real coordinate ≥r=0.165 and sum of absolute imaginary coordinates ≤0.181. Then H≤3q and the loop angle Δ≥π−0.181/r>2. Keep the edge distances d and their weighted sum of squares X from CRT2.

In each sector follow the three hidden unit vectors with cumulative rephasings. A chord d has angular length 2 asin(d/2) on the unit sphere with real inner product. This angle is a metric: decomposing two unit vectors parallel and perpendicular to a third bounds their inner product below by the cosine of the summed angles when that sum is ≤π, and larger sums give the triangle inequality directly. Hence the sum of angles bounds the circular distance of the endpoint phase from zero. Adding sectors bounds Δ from above by the sum of all six angles.

If one angle exceeds π/2 then X≥2r. Otherwise squared chord 2−2cos t is increasing convex on [0,π/2]. Jensen gives X≥24r sin²(Δ/12). In both cases X≥24r(1/6−(1/6)³/6)². Substitution in CRT2 yields a summed deficit L>0.004 by the [exact check](checks/loss.py). The stronger angle argument permits larger hidden amplitudes than a single endpoint chord.

## LRA2 · PROVED · Finite-band rank readout

Let P be the designated success ports and U₀ an energy-independent CFN1 unitary with one success ray per sector and no action on hidden modes. For the normalized triple launch ψ, √q=‖(1−P)U₀ψ‖. Assume actual unitary U differs from U₀ on this input by at most d in vector norm, allowing an output unitary commuting with P to be removed first. The actual failure probability q' then satisfies

    (√q−d)₊² ≤ q' ≤ (√q+d)².

A sufficient continuum condition is an energy-diagonal analyzer with center value U₀ after removal of common delay, operator derivative norm ≤D on |E−E₀|≤W and incoming spectral mass outside this band ≤λ. Integration gives d²≤D²W²+4λ by the fundamental theorem of calculus and the contraction bound on each unitary. For a matched network with rail delays and no other dispersion one may take D equal to the maximum residual delay divided by ℏ by differentiating the diagonal phases. This condition must cover unknown inputs too, or be enforced by a separately priced source guarantee. Finite time clipping requires its own detector bound.

Count clicks in the **failure ports** per launch, without dividing by total clicks. Require the probability of this event between ηq' and q'+b, e.g. apparatus effect bounded below by η(1−P) and above by (1−P)+bI after the analyzer. This permits selective losses within the floor. At ideal q=0 and the tabulated d, b≤v−d² suffices for the benchmark alarm rate v. More generally require (√q_clean+d)²+b≤v.

## LRA3 · CONDITIONAL · Fixed shot tests

Draw a single independent triangle as in CRT3. Use the following two alternative schedules. N is launches per pair and quadrature, T triple launches, k maximum allowed failure clicks and v benchmark failure click probability ceiling.

| η | N | T | k | d | v | b allowed at q_clean=0 |
|---|---:|---:|---:|---:|---:|---:|
| 0.80 | 9300 | 44200 | 1 | 0.0008 | 0.000001 | 0.00000036 |
| 0.90 | 8250 | 50500 | 2 | 0.0010 | 0.000003 | 0.000002 |

Each uses 6N+T=100000 launches. No retries. Keep CRT3 independent repetitions, common branch states and stable settings. For each fringe batch require at least n=7200 valid clicks, otherwise do not certify. Use the first n valid scores. Assume iid trials with validity probability ≥η and conditional valid-score bias ≤0.001 per sector coordinate relative to the unfiltered target. Independent erasure with ideal scores suffices. For example with ideal port probabilities and efficiencies in a positive interval [l,u], conditioning changes any bounded score mean by at most (u−l)/l, since the normalized weight differs from one by at most this amount. Any other phase or dispersion errors must share the same bias budget. For unitary vector error δ the unfiltered score shift is ≤2δ by telescoping. For benchmark power also require valid signed real variance ≤0.46. The conditional score law given the entire validity pattern is the independent product on valid indices by iid sampling. This justifies the fixed n analysis.

Require empirical signed real coordinates ≥0.208 and summed absolute imaginary scores ≤0.102, and at most k failure clicks among T. For any triangle failing LRA1, fix one violated condition. The fringe bounds from CRT3 become exp(−n·0.042²/2) or exp(−n·0.073²/6). For excessive q the rank click probability exceeds p=0.00020 or 0.00022 respectively by LRA2. Binomial monotonicity and bounding binomial coefficients by T^j/j! give an acceptance ceiling

    exp(−Tp) Σ_{j=0}^k (Tp/(1−p))^j / j!.

The maximum of these three errors plus 0.002 is below 0.003747. As in CRT3, if more than 0.002 of triangles are good, the population deficit J exceeds 0.002·0.004/8=0.000001. Thus this is the false declaration bound for that threshold, not the larger CRT3 threshold.

On the CFN2 benchmark the shortage probability costs ≤6 exp(−2(ηN−n)²/N) by the bounded Bernoulli exponential bound. CRT3 Bernstein and signed-sum bounds use deviations 0.036 and 0.096 respectively. Exceeding k costs at most (Tv)^(k+1)/(k+1)! by a union over subsets. The [receipt](experiments/loss.txt) bounds total miss below 0.002400 and 0.002006 respectively. These are conditional predictions with no estimation of detector floors from the witness data.

## LRA4 · NO-GO · Mean efficiency does not control the scores

Consider a real fringe score with equal sector populations and four signed-sector port probabilities (3/8,1/8,3/8,1/8), ordering each sector by its corrected sign. This is the balanced CFN2 distribution. Keep every positive port and only one fifth of each negative port. Overall retention is 0.80 yet each conditional signed mean is (3/8−1/40)/0.80=0.4375 instead of 0.25. Independently a detector blind to failure ports but perfect on success has efficiency one on the ideal triple and cannot distinguish any q by failure clicks. Both examples violate the respective response contracts. The launch count does not include separate instrument characterization.

## OPEN

Can randomized port permutations after state preparation remove efficiency selection without precision matching? Determine which switching errors or detector memory can defeat the randomization and price a calibration protocol.
