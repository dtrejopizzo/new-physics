# CLOSED · Independent site errors and the value of repeated occupancy

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Use the [CL1347D](../phase-1347-clock-composition/FINAL-MEMO.md) random walk with uniform initial angle and independent site errors of density 1+2κ cos(2ξ) against normalized uniform measure, now with unknown κ in [1/3,1/2]. Take the same stationary reference σ with diagonal 1/3, fixed gap-four entry h=1/32 and gap-two vector z of norm l in [1/16,3/32]. The target for auxiliary measurements is x=l², equivalent to purity since tr σ²=1/3+2(h²+x).

At site j, launch b_j independent copies in distinct rails rotated by the same angle θ_j+ξ_j. The θ_j belong to one walk. Each particle independently survives with probability η_j, with flags observed before pairing. Schedule and transmissions are parameter independent. No additional observation of ξ_j is supplied. This auxiliary experiment is separate from the n signals and m oriented pilots of [EB1346](../phase-1346-exchange-budget/FINAL-MEMO.md). Its extra cost is the sum of the b_j, including lost particles.

## SH1348A · PROVED · Joint states on distinct sites

Condition on the entire base path θ and survivor counts K_j. At each occupied site the conditional state is the ξ-average of the K_j-fold tensor power of the rotated density. Conditional site states multiply by independence of the site errors. When K_j=1 the average keeps the diagonal, multiplies gap two by κ and erases gap four. Consequently the alternatives

(z,κ) and ((1+u)z,κ/(1+u)),   l=1/16, κ=3/8, 0<u≤1/8

have identical full singleton states even given the base path. Averaging over the path preserves equality. No collective measurement, including coherent storage followed by arbitrary readout, distinguishes these alternatives from any finite collection with one surviving particle per site. The conclusion also holds for any other common parameter-independent base process. It requires independent local errors and independent input copies.

## SH1348B · PROVED · Effective budget under loss

Let Q=Σ_j floor(K_j/2) count disjoint pairs after routing. With independent binomial survival, put

B=E Q=Σ_j {b_j η_j/2 − (1−(1−2η_j)^{b_j})/4}.

This follows by subtracting odd parity before halving and evaluating the binomial generating function at −1. The minimax squared risk for x is of order 1/(1+B), uniformly in the finite schedule.

For sufficiency use [EB1346A](../phase-1346-exchange-budget/FINAL-MEMO.md) on disjoint same-site pairs. Each signed gap-two statistic is bounded by one and has conditional mean 2x for every realized angle. The outcomes are independent conditional on phases and flags. Averaging, halving and clipping yields conditional risk ≤1/(4Q) when Q>0. Use a fixed admissible value otherwise.

To control random Q, the variance of a function of independent flags is bounded by the sum of expected single-flag conditional variances with all others fixed. Indeed decompose into successive conditional expectation differences and bound each squared difference in expectation by Jensen over the remaining flags, using the same remaining flags for both values. For each contributing site of width b and transmission η, toggling one flag changes the pair count by one only if the other count is odd. Hence

Var Q ≤ Σ bη(1−η) Pr{Bin(b−1,η) odd} ≤ Σ bη(1−(1−η)^(b−1)) ≤ 3B.

The middle sum equals the expected number of survivors on sites with at least two, between 2B and 3B by integer rounding. Chebyshev gives Pr{Q<B/2}≤12/B, proving the upper order including B≤1 by bounded loss.

For necessity use SH1348A and reveal the base path and flags. Singleton sites cost zero distinguishability. At sites with K≥2 use a purification with classical amplitude equal to the square root of the local error density and quantum amplitude the tensor product of K vectorized square roots of the corresponding rotated states. Conditional measurements are recovered by acting on the left factors. Both clock densities are bounded below by 1/4, and their square-root squared distance is O(u²). The one-copy density matrices differ in Hilbert–Schmidt norm by O(u) and have eigenvalues ≥1/8 by [CG1345B](../phase-1345-calibration-geometry/FINAL-MEMO.md). The square-root bound of RO1342B thus gives squared vector distance O(u²) at fixed angle. Root overlaps are nonnegative, so one minus their product is bounded by the sum of individual deficits. Integrating gives site squared distance ≤C(1+K)u². Summing and averaging over the shared path and flags costs ≤C' B u² because 1+K≤4 floor(K/2) for K≥2. The purifications may depend on the alternatives and flags, as only an upper bound on total variation is needed. Choose u=δ/√(1+B) with small fixed δ so TV≤1/2. Nearest testing yields the claimed lower bound for all joint POVMs.

## SH1348C · PROVED · Consequence for continuous covariance and resource allocation

Put H=(1+m+B)^(−1/2). The signed covariance minimax risk is between

C₁(1/n + H/√n + exp(−C₂m)) and C₃(1/n + H/√n + exp(−C₄m))

with positive schedule-independent constants. For the upper bound convert the x estimate to l by clipped square root on its positive range. Use this or the pilot norm according to the larger budget B or m, giving scale MSE O(H²). Apply the radial and linear fit and orientation medians of CG1345B. For necessity the auxiliary state is identical under z↦−z by shifting the common uniform initial angle by π/2. Thus the pilot sign and oracle floors of EB1346B remain. When H≥1/√n take u=δH, a=δ/(nH²)^(1/4) and compare c=a on the enlarged reference to c=a(1+u) on the original. By CG1345C and SH1348B total squared purification distance is at most C(n a⁴u²+(m+B)u²). Small δ gives the H/√n testing lower bound. For smaller H the oracle floor suffices.

For equal-width b≥2, common transmission η and L launches divisible by b, B is of order Lη min(1,(b−1)η). Indeed the middle sum in SH1348B equals Lη(1−(1−η)^(b−1)), using the union bound above and 1−exp(−s)≥(1−exp(−1))min(1,s) below. Thus fixed two-rail launches give Lη²/2 while groups of order 1/η can reach order Lη. This requires flags and flexible routing within each group. Counting all overlapping pairs as independent would incorrectly predict superlinear information at high occupancy.

## SH1348D · NO-GO · Simultaneous arrival without a common local error

If each rail takes an independent draw of ξ even at one site, every conditional state factors into the singleton averages of SH1348A. The ambiguity is then exact for every width and transmission. Arrival labels alone cannot certify common phase noise. This is a statistical restriction on the auxiliary states, not a fundamental ban on learning the clock with a different input or sensor.

## Continuum embedding and limits

For an ideal positive-energy single-particle space per rail, take three disjoint equal-width bands of width W<2 centered at E₀+d with E₀>W/2 and d=0,2,4. For site j use normalized constant band amplitudes multiplied by exp(−2πi j(E−E₀−d)/W). Distinct sites are orthogonal by integrating the exponential, levels by disjoint support. Wedge one occupied mode per distinct site and rail in fixed order. The determinant inner product reduces to the tensor product on those sectors. A bandwise phase exp(−idθ) implements the assumed rotation and rail splitters act identically across bands. These are prescribed spectral phases, not generic continuous time delays. The temporal envelopes have infinite tails. Flags, site-resolved sorting, storage, energy resolution and simultaneous exposure to a common phase are ideal resources. The [check](checks/local.py) verifies finite binomial examples and the collision parameter range.

## OPEN

Determine how to certify a common local phase from independent controls without presuming the very coherence being calibrated. No device validation, priority certification or grand gate closure follows.
