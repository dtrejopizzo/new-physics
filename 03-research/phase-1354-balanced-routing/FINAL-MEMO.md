# CLOSED · Balancing three dispersive rails before capture

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Retain the nine chiral lines of [AE1353](../phase-1353-aperture-exchange/FINAL-MEMO.md), with three logical label lines in each rail. Unlike the [four-level storage echo](../phase-193-smooth-rail-echo/FINAL-MEMO.md), only static spatial permutations are used here. Parameter choices for the tolerance test follow the analytic bounds.

## BR1354A · PROVED · Minimum number of permutation segments

Let u in [0,1] measure normalized propagation distance. In a fixed block the phase in physical rail j, label d and frequency ω accrues at real rate f_{jd}(u,ω) per unit u. Assume uncoupled forward propagation between boundaries, no frequency conversion or reflection, and identical routing for all labels. Each boundary permutes the three rails without splitting. At a fixed frequency the one-particle propagation is therefore a permutation times diagonal phases, by solving the scalar propagation equations along paths. Real unwrapped phases are used. A final relabelling is free. The many-electron lift preserves CAR and exchanging whole rails introduces no observable relative sign when the routing is common to all labels and the net permutation is identity.

For input rail i use physical rail i+z modulo three with successive z equal to 0,1,2,1,0. The boundaries including endpoints are 0,1/6,1/3,2/3,5/6,1. Put Z_z for the region assigned shift z. Each region has length 1/3 and centroid 1/2. Consequently every affine profile f_{jd}=a_{jd}+b_{jd}u contributes the same total phase to all input rails at fixed d,ω. The equality holds pointwise across the band. In particular no unknown constant label offset or linear gradient in this path model requires a pilot. Arbitrary frequency dependence of the common accumulated phase can still distort capture.

For necessity allow arbitrary permutations per segment and test any one input against rates supported on one physical rail and one label. Equal output differential phases for every independent affine coefficient force equal zeroth and first moments of each physical rail's occupancy across inputs, by continuity even modulo 2π. Summing over inputs fixes length 1/3 and first moment 1/6. For any one input, a rail visited in just one contiguous interval must occupy the central third. At most one physical rail can do so. Each of the other two requires at least two intervals. Thus at least five segments are necessary in this permutation-only class.

## BR1354B · PROVED · Sharp curvature bound for this sequence

At the band center fix an informative label edge d,e and define F_j=f_{jd}−f_{je}. Assume |F_j''|≤K in normalized distance with absolutely continuous first derivatives. The differential phase difference between two input rails is a sum over physical rails of integrals of F_j against differences of two zone indicators. For each such pair, let the farther zone from u=1/2 be first. Its integral of every convex function is at least the nearer zone's: the sum of values at 1/2±s is nondecreasing in s by convexity, and the zones have equal mass. Apply this to K(u−1/2)²/2 ± F_j. Each difference is bounded in absolute value by K/2 times the difference of the centered second moments.

These moments are 19/324, 7/324 and 1/324, respectively. For distinct inputs the three comparisons use each unordered pair of zones once. Their absolute differences sum to 2(19−1)/324. The resulting phase discrepancy is at most K/18. Choosing F_j independently as signed K(u−1/2)²/2 with signs matching the zone order attains the unwrapped bound for the chosen rail pair. This is not an optimality claim over all five-segment paths.

## BR1354C · PROVED · Propagation through the aperture certificate

Use K≤1. Require that for each actual path and label the accumulated phase after nominal delay compensation differs from its own carrier value by at most w=0.01 radian throughout the prepared band. The carrier values themselves need not be small. For example, residual group delay Δt and quadratic phase coefficient β/2 suffice if b|Δt|+b²|β|/2≤w for half-bandwidth b. All four permutation stations have flat power transmission at least 1999/2000 on each path, with independent vacuum loss ports and no additional differential phases. Common phases can be included in the path model if they meet the same bounds. This is an explicit performance assumption on the stations, not a measured loss.

Keep the finite gate of AE1353 with η=0.998, bT=1000, τ=(2π)⁴/(3·1000⁴). Filtering a dispersed packet into its stored mode averages unit phasors in an arc of half-width w with positive spectral weights. Relative to the carrier the average has argument at most w and modulus at least 1−w²/2. Each squared stored amplitude is at least

s=η(1−τ)(1−w²/2)²(1999/2000)⁴.

This uses flat attenuation and otherwise empty orthogonal in-band modes. Vacuum loss only increases the normalized residual denominator, so the outside-band thermal replacement still costs at most 9τ/(1−η) in total variation under AE1353 assumptions. The phase of a four-amplitude exchange term has magnitude modulo 2π at most θ=1/18+4w. Each term therefore keeps at least the fraction g=s³(1−θ²/2) including the third rail survival. This uses BR1354B directly in place of the within-rail alignment assumption of AE1353B. Large common label phases cancel. The absolute second-moment estimate of AE1353B is unchanged.

Use 66666 independent blocks with zero scores on wrong total charge. As in AE1353C set x_max=9/1024, B=(1−g)x_max, ε=9τ/(1−η)+10⁻⁵ including stored-network error. With V=(1/9+2 x_max(2/3+1/32)/4)/3 the mean lies in [x−B−ε,x+ε] and variance is bounded by V+x_max²+ε. At midpoint m and half-width d=5/2048 use threshold m−B/2 and report m±(d−t)/2 with t=0.00240. Outside the central t interval the wrong side requires a one-sided deviation of at least u₀=t−B/2−ε. Inside it both reports meet radius (d+t)/2. The [exact check](checks/local.py) gives g≥0.983258 and verifies

exp(66666 u₀²/(2(V+x_max²+ε+2u₀/3))) > 100.

Thus the same radius 6197/2560000 has unconditional coverage above 99 percent, with no alignment pilots under these promises. The exponent is only between 4.616 and 4.617 using the rational π upper bound. The check tests moments and finite inequalities, not a physical scattering matrix.

## BR1354D · NO-GO · Offsets after balancing

A phase π applied to the middle label of just one input after the final permutation, with otherwise equal amplitudes, leaves transmission unchanged and reverses two of three exchange contributions by AE1353D. No upstream fixed permutation cancels an arbitrary independent terminal phase: varying it changes the relative phase of that rail alone. Likewise the spatial curvature bound does not cover arbitrary temporal drift during loading or feedback. It applies to a common static profile during each propagation, potentially different across independent blocks.

## OPEN

This removes internal affine alignment pilots by imposing balanced spatial exposure, not by certifying that the apparatus obeys the model. Test the fixed station transmission, reflections, uncompensated terminal phase and exposure to time-varying fields. Quantify whether the calibration result can leave resources for actual signal estimation. All grand gates and novelty remain open.
