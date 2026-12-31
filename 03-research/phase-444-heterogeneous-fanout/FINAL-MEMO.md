# CLOSED · Unknown branch gains

## Record check

[443-1](../phase-443-balanced-fanout/FINAL-MEMO.md) reopens with heterogeneous efficiencies. [Search](bibliography/). Priority OPEN. The arithmetic design used 20 branches first, then 14 to reduce detector count. No minimality claim.

## HFO1 · PROVED · A mask changes gain but preserves ideal contrasts

Keep BFO geometry and flags, replacing the loss model. Route uniformly to B=14 branches at each of seven ports. On every gate sample a fresh potential efficiency mask independent of routing, current physical pair, command and history given the public setting. The binary availability variables from efficiency alone may be correlated within the gate. For each distinct physical edge every branch pair has unknown joint efficiency in [g,1], g=.64, stable within setting. Independent efficiencies ≥.8 are one example. A click requires a routed particle, efficiency and readiness. Only an actual click drives the one-slot dead time. Presample label error independently of efficiency and routing given raw physical data, with BFO's error budget. Assume correct physical flags, no dark counts and no optical feedback.

For an isolated attempt use BFO1 thinning q/w with q=1−2/B. The effective pair gain conditional on the past after factoring out q is the average G of the fixed efficiency table over the ready rectangle. The all-live average G₀ therefore satisfies

    |G−G₀| ≤ (1−w)(1−g) ≤ δ = (2/B)(1−g)

on every edge. In general equality of averages fails, for example if one row has efficiency .64 and all others one, deleting that row increases the average. Hence iid thinning cannot simply be assumed. But in the ideal full-line law the signed mark mean conditional on each physical edge of a given distance is identical by [PCT1](../phase-437-pure-contrasts/FINAL-MEMO.md). Arbitrary predictable edge weights cancel there.

## HFO2 · PROVED · Uniform drift through the distortion budget

Work per public setting. Let k range over distances one and three, c_k=x,y the PCT weights, t_k the ideal means with perturbed overlaps before skew, |t_k|≤m. Use the finite measure of raw distinct pairs on physical edge, assigned distance and command before efficiency. Its difference from the ideal measure has one-norm ≤L=2e+l by the full-line skew and label TV bounds and gate deletion. Keep the physical edge as a coordinate throughout, assigning its true distance in the ideal law. Write L_k for the one-norm on assigned distance k, so Σ L_k≤L. Let Z_k(G) and μ_k(G) be the mass and signed conditional mean after weighting by G without q. By PCT4, Z_k(G)≥z_k for every admissible G.

The centered numerator R_k(G)=Z_k(G)(μ_k(G)−t_k) vanishes on the ideal measure even with edge weights. Thus |R_k(G₀)|≤(1+m)L_k and |R_k(G)−R_k(G₀)|≤δ(1+m)L_k. Also |Z_k(G)−Z_k(G₀)|≤(δ/g) Z_k(G) by pointwise comparison. Subtracting the two ratios gives

    Σ c_k sup_G |μ_k(G)−μ_k(G₀)| ≤ 2(δ/g) K(1+m)L = s,
    K=max_k c_k/z_k.

Here δ≤δ/g and each L_k is fixed independently of the history. This remains valid with different selected histories for each distance. Gain uncertainty enters this error through the distortion, rather than as an additive order-one bias.

## HFO3 · PROVED · Adaptive marks and the coherent suffix

Use the first 465 and 665 useful marks respectively with zero padding. On each isolated trial, for each unfilled quota, multiply its distance indicator by the signed mark minus μ_k(G) for the current predictable gain and by c_k divided by quota. The sum is a martingale difference because q cancels in the conditional mean. Distances are disjoint and conditional mark variance is at most one. Hence the terminal sum M has mean zero and second moment at most V=Σ c_k²/n_k by orthogonality and the pathwise caps on selected counts.

On quota success the difference error equals M plus the fixed all-live bias (bounded by PCT4's b) plus a history term bounded by s. On failure define an auxiliary error by this same formula with the history term set to zero. Its unconditional L² norm is at most √(V+b²)+s by the triangle inequality. This avoids conditioning a martingale on success. Each count probability is at least q z_k given the past, so the [PDM1](../phase-441-predictable-detector/FINAL-MEMO.md) tail argument applies. Using the auxiliary errors in the PCT4 matrix bound on success and charging diameter squared on failure gives

    risk ≤ 4(√(V+b²)+s)² + 36 exp(−12).

For the coherent train, couple the same potential efficiencies and routing in each fresh suffix gate of [BFO2](../phase-443-balanced-fanout/FINAL-MEMO.md). Disagreement can survive only on a struck branch, with conditional probability ≤2/B. Thus the multiplier is 2+2/(1−2/B). The backward comparison otherwise carries over unchanged, including the arbitrary overloaded edit.

The [check](checks/) bounds the square root in the cross term by 1/6. The [receipt](experiments/hetero.txt) lists R then variance, fixed bias and isolated risk in millionths, followed by periods with surcharge and total upper bounds in millionths. At 630T total risk ≤.124766 with 98 counters and 99990 electrons. At 540T this certificate is inconclusive. This uses a known gain floor, not individual gain estimates.

## OPEN

The joint floor needs independent justification. Temperature drift, uncertain readiness flags, analog timing, the resource cost of 98 detectors and a fair benchmark under those same resources remain unresolved.
