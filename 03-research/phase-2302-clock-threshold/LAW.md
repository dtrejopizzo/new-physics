# Clock threshold for one-level digital capture

## Record check
[2301 C–H](../phase-2301-digital-slew/LAW.md) provide the corrected strip allocation and Haar converse. [Screen](bibliography/) is preliminary. Three amplitude scales and the polynomial degree in the strengthened converse were selected analytically. No priority claim.

## CT2302A · CONDITIONAL · Receiver
Keep the complete 2301A contract including fixed B, η, peak, slew and action ceilings, matched blank subtraction and one terminal bit per rail. Require both drives in every block to be piecewise linear on the same predetermined uniform grid with L intervals per aperture. Nodal values may change adaptively between blocks. This is a sampling clock, not a strict spectral cutoff. Count n matched blocks including every amplitude setting (2n windows).

## CT2302B · PROVED · Threshold
Write J=n^(1/10). The sharp O(1/J) expected half trace risk of 2301 is achievable with L=ceil(J) and O(log n) bits per real nodal value. Any schedule attaining that order must have L=Ω(J), even with exact analog nodal values. Thus T/J is the order of the largest uniform update period compatible with that rate. Constants may depend on the target risk constant. No lower bound on bit depth is asserted.

## CT2302C · PROVED · Boundary-safe grid approximation
Let h=1/L and φ_l the standard nodal hats on [0,1]. For L≥4 let A f be the linear interpolant of h^−1∫φ_l f at interior nodes, copying the nearest interior value to each endpoint. By Jensen and bounded overlap ||A||≤C on L²: each value squared is bounded by the corresponding weighted mean square and integrated interpolation assigns weight at most 2h to each interior average. At t every contributing sample lies within 2h. The fundamental theorem and Cauchy-Schwarz bound squared pointwise error by 2h times the integral of |f'|² within 2h, so ||Af−f||₂≤√8 h ||f'||₂. These estimates hold for vector-valued inputs.

For a zero-endpoint test g of bounded amplitude and Lipschitz constant O(R), A* g is a linear combination of interior hats with coefficients h^−1∫φ_l g plus the endpoint hat integrals divided by h at the two adjacent nodes. Adjacent interior averages differ by O(Rh) by translation. Endpoint corrections and first and last interior coefficients are O(Rh) by vanishing traces. Thus A* g is zero at both endpoints with bounded amplitude and slope O(R) uniformly in L.

Apply A* to each corrected probe of 2301C. The resulting analysis through 2j indices is still bounded in norm, and its H¹ error relative to cosine analysis is O(1/R+h) by adding the original analysis error and applying the bounded modified map to (A−I)f. Tensor and telescope as in 2301C. For the corrected common strip choice R=J i^(−3/4)≤J the error is O(1/R), so the entire strip bias remains O(B/(iR)). In particular the edge hats have not imposed a zero boundary condition on the physical input.

## CT2302D · PROVED · Cancel the nonlinear capture envelope
For a polarization setting let w be the sum of the two grid probes with the prescribed relative phase on one rail. Program the coupling b=√s γ conjugate(w)/R for s=1,2,3 with γ fixed small for strict slack. Use the same s on both rails. The actual row is √s γ w/R times exp(−s H(t)), where H(t)=γ²∫_t^1 |w|²/(2R²)≤C/R². Divide the matched product by η² s² γ⁴/R⁴. Its expectation is then the two-rail quadratic form of the gated unnormalized density on the two attenuated probes, by 2300C. Call this F(s). The third derivative is bounded by C R^−6 on [0,3]: distribute the derivatives over the four vectors, each differentiation inserting a bounded multiplication by H, and use density trace at most one. Thus

    3F(1)−3F(2)+F(3) = F(0)+O(R^−6)

by Taylor through degree two. This cancels attenuation in the mean without access to a zero-strength signal. Combining the three disjoint groups and polarization costs only fixed factors. The row norms are O(1/R), so the standard deviation bound after rescaling remains O(R²/√m) for m total repeats per setting by the exclusion argument of 2301D.

Round the actual complex coupling nodes to dyadic spacing at most J^−6, keeping endpoints zero. Linear interpolation then adds O(J^−6) sup error and O(L J^−6) slope. By the forward exponential formula this adds O(R J^−6) bias after rescaling, and does not change the variance order. The stated precision needs at most ceil(6 log₂ J) fractional bits plus a fixed allowance for amplitude and rounding. The commands are assumed to reach that tolerance.

## CT2302E · PROVED · Total upper cost
Keep dyadic i≤j with t=j i^(15/16)/J≤1, common R=J i^(−3/4), and floor(c n i^(−1/8)t^(1/4)) blocks per matrix block as in corrected 2301E. Split them evenly over the polarization and strength settings with integer rounding. The number is at most C i²j² and the minimum repeats diverge because i,j≤J and t≥1/J. The summed statistical error is O(1/J) by the i^(−5/16)t^(15/8) bound there. The omitted blocks and common-strip errors have the same order by C and 2301E.

Per retained block the extra deterministic error is at most C i²j (R^−6+R J^−6) by the entry-to-trace estimate. Here i≤J^(16/31) and i²j≤J i^(17/16)≤J^(48/31), while R≥J^(19/31). Thus the first term is at most C J^(−66/31), the second at most C J^(48/31−5). Even summed over O(log² J) blocks this is o(1/J). Positive normalization uses the same transmission floor as 2301. This proves sufficiency without increasing the number of levels, peak, action or slew.

## CT2302F · PROVED · A common blind subspace up to curvature
Choose an integer m≥L. Subdivide the fixed grid cells into ceil(m/L) equal pieces apiece, giving between m and 2m intervals. A capture row v on each is a linear function times the exponential of a cubic, from the exact terminal survival formula. Its second derivative on every open subinterval is uniformly bounded in terms of the fixed peak and slew alone: differentiating the exponential introduces |b|²/2 and then Re(b' conjugate(b)), with b'' zero. Piecewise affine Taylor approximation therefore has L² error at most C m^−2. Kinks at grid nodes are allowed. This is a common approximation space of dimension at most 4m for all possible adaptive settings.

Repeat 2301F with 16m disjoint positive bands of width 100, giving at least 8m concentrated directions by the outside trace bound of 2300E. Require aperture orthogonality to the common space and orthogonality to g on the line and in the gate. At least 8m−4m−2≥m directions remain. Their line derivative bound is 1600m. Choose the same unitary family with α=1/(4000m), so joint derivative norm ≤10+√2·1600/4000<√200. Transmission and gated separation remain as in 2301F. Bessel now bounds each rail overlap vector by C m^−2, uniformly in the chosen row.

## CT2302G · PROVED · Necessity
Using the last overlap bound on both rails in 2301G gives per-block Fisher trace ≤C α² m^−8/m ≤C m^−11. The common-grid subspace does not depend on the history. Therefore 2301H gives

    m E⟨V,U⟩ ≤ √(C n m^−11 m).

For m=ceil(max(L,K n^(1/14))) with sufficiently large fixed K, the right side is at most m²/2, forcing risk at least c/m. Combining with 2301 gives a lower bound of order at least

    max(n^(−1/10), 1/max(L,n^(1/14))).

If risk is at most C' n^(−1/10), then max(L,n^(1/14))≥c' n^(1/10). Eventually only L can supply this. This proves necessity without claiming a sharp rate below threshold.

## CT2302H · PROVED · Fixed clocks exclude every positive power
For any fixed integer d≥1 use piecewise degree d instead. All derivatives through order d+1 are bounded inside a cell by constants depending on d and the same ceilings, by repeated differentiation of the cubic exponential. Use 8(d+2)m bands to absorb at most 2(d+1)m constraints and choose α=1/[4000(d+2)m] to retain the energy and separation orders for fixed d. Overlap is O_d(m^(−d−1)), so Fisher trace is O_d(m^(−4d−7)). The same integration gives a lower bound c_d/max(L,n^(1/(4d+10))). At fixed L any proposed positive polynomial decay is contradicted by a sufficiently large fixed d. This does not imply a nonzero risk floor with continuous amplitudes.

## CT2302I · OPEN · Remaining resources
[Checks](checks/control.py) verify moment cancellation and exponent arithmetic. Fixed finite bit depth together with a fixed clock gives a finite menu, but the continuous-amplitude fixed-clock rate remains unresolved. Determine how much digital amplitude precision is actually necessary on the threshold grid. Neither a universal bandwidth law nor a feasible shot budget follows.
