# A summable training budget for all occupied scales
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [SB2467](../phase-2467-scale-balance/LAW.md) by separating marginal learning from random-row training. Keep [RR2465](../phase-2465-random-rows/LAW.md)'s notation.

## BT2468A · CONDITIONAL · Experiment
Use SB2467A with three preassigned-within-batch electronic schedules. The second may depend on the first and the third on both. Keep D=ceil(A N^(1/p)), p=max(4s+3/2,2s+2), ε=D^(−2s), m comparable to √D, known visibility bounded below and unit efficiency. Only the clique pair bound h*Th≤C(1/L+|h*x|²) for unit decomposable h remains beyond the particle cap and shell assumptions. We target the earlier two-batch power.

## BT2468B · PROVED · Trace budget
In batch one use SB2467B's fit of the clique marginal to error 1/m. Use eigenvalue bins below 4/m and [4·2^j/m,8·2^j/m) for j≥0. Label nonempty bands in descending order by i, projections P_i and ranks k_i. Set b_i to the upper edge plus 1/m. On success the true occupation on band i and all lower bands is at most b_i in operator norm. Furthermore
    Σ k_i b_i ≤ 5+3 tr(fitted marginal) ≤11,     Σ 1/(m b_i) ≤1/5+1/2.
The high-bin upper bound including the offset is at most three times every fitted eigenvalue there. The second inequality sums a geometric series even with gaps. The fit has trace at most two.

Let F_i be the squared pairing mass of edges whose higher-occupation endpoint is in band i, assigning within-band edges once. These are defined in the fitted orbital basis, with conjugation as in RR2465. The edge sets partition the clique, so some band has F_i≥r k_i b_i/11 for r=‖x‖². The procedure need not know this band.

## BT2468C · PROVED · Second batch rows
In every band draw four independent complex Haar centers within it. For a center a use only partners in its own and lower bands orthogonal to a. Ignore a zero-dimensional partner space, which implies F_i=0. Let R_a be the squared pairing mass of this row. Its mean is between F_i/k_i and 2F_i/k_i. Indeed contraction against the uniform center counts each within-band edge twice and each edge to a lower band once. The projection away from a changes nothing by antisymmetry. The contraction norm is a positive quadratic form on the conjugated center.

In the good band of B put Z=max R_a/(r b_i) over its four centers. Then Pr(Z<t)≤C t⁴ for 0<t≤1 by the normalized Haar quadratic lower tail in RR2465B applied independently (a one-dimensional center has deterministic mass). Thus E(1/Z)≤C uniformly. All assertions condition on the first fit. At r=0 no direction is needed.

## BT2468D · PROVED · Uniform precision
Allocate floor(c N/(m b_i)) trials per center with fixed sufficiently small c. By B this is a fixed fraction of the budget. The partner dimension n≤m. RR2465C's quadratic score variance bound is O(n b_i): the row pair trace is at most the center occupation, and split contributions use that same occupation and partner trace at most two. Use the median net with 32m blocks instead of 32n, so even small rows have exponentially small failure in m. There are enough trials since b_i is bounded, N grows faster than m⁴, and integer rounding costs a constant. Fit a positive rank-at-most-one row product. The operator error is at most
    C √(n b_i m² b_i/N) ≤ C b_i √(m³/N) ≤ C' b_i ε.
The net has at most 81^m entries, so the CP2419F union bound over all O(log m) bands and four rows leaves exponentially small failure. No trial within batch two depends on other outcomes from that batch.

## BT2468E · PROVED · Select one reference
Choose the largest fitted leading eigenvalue divided by its band b_i. Use the corresponding fitted line and center to form one unit wedge h. Let b be its band ceiling and A_h=|h*x|². On the good fits,
    A_h/b ≥ r Z−2C' ε.
Indeed the best true normalized mass loses at most C' ε in its fitted eigenvalue and the selected fitted line loses at most C' ε in true Rayleigh quotient. If r Z≤4C' ε charge r≤4C' ε/Z in analysis. Otherwise A_h≥b r Z/2.

In batch three use RR2465D's full clique exchange column against h. The raw coincidence probability averages at most C(A_h+1/L+b/m) since both reference orbitals are in the selected and lower bands. As b≥1/m, the expected missed mass conditional on the successful selection is at most
    C D²/N [1+1/(m r Z)] ≤ C'' ε
by D²/N≤C min(ε,m ε²). Integrate the small-mass charge using C. This prices a single lift without a logarithmic factor.

## BT2468F · PROVED · Combined risk and limits
Run RL2464's first compression in batch one and its column estimates in batch two on separate fixed fractions. Validate their span jointly with the selected clique column by independent batch-three measurements as in RR2465E. These settings do not depend on the new column since projections are computed after acquisition. The cross cost O(D^(3/4)/√N) is O(ε). All budgets fit by constant splits. Clip the final result to the unit ball. Total squared risk is O(ε), including truncation and exceptional events.

At s=1/4 this removes SB2467's logarithm with one additional decision and matches even the sequential converse. Below that threshold SB2467 already matched with two batches. For s>1/4 the construction reaches the two-batch lower-bound power using three batches. FD2460's three-batch converse is weaker, so neither two-batch logarithm necessity nor three-batch optimality follows. A neutral pair unrelated to the pairing direction may still violate the assumed bound.

## BT2468G · NUMERICAL · Controls
[Checks](checks/control.py) test finite band accounting, endpoint counting, selection and exponents. No Monte Carlo evidence is used.
