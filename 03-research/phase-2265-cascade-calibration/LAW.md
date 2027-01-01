# Identifying the reference library from its own throughput
## Record check
[Design](DESIGN.md), [search](bibliography/), [SC2264C–G](../phase-2264-stampless-calibration/LAW.md), [JC2263C](../phase-2263-jitter-calibration/LAW.md). The harmonic family, depth count and finite two-slope example are post-design. Distinguish total-count calibration from all uses of spatially resolved comparator outcomes.

## CC2265A · CONDITIONAL · Shared transfer contract
Retain SC2264A, including hidden random transaction types during scanning, independent inputs, known uniform reference injection, known attempt count, predictable comparator jitter and separate null reports. Replace the intended reference profiles by the unknown subdensities
    g_j(x)=a z(x)^j,   0≤x≤1,   a_min≤a≤1,   a_min>0.
Depth zero bypasses the stages. Every depth shares the same static throughput a and identical stage transmission z. A total hit means any non-null comparator label. This assumes no extra uncounted loss after profile generation and no waveform-dependent displacement. Counts use fresh preparations at each depth. No individual reference time is observed.
Let z lie in a fixed real finite-dimensional subspace V of smooth functions on [0,1], with 0≤z≤1 and z'≥λ>0. Assume each nonzero member has at most r distinct zeros there. This admissible set is compact by norm equivalence. The main example is the real trigonometric space of degree D≥1 in πx/2, including the constant. Multiplying by the Dth complex exponential reduces the zero count to a polynomial of degree 2D on an injective arc, so r=2D works. The model includes the sinusoidal coordinate of SC2264B for suitable λ. The frequency in a depth-j subdensity is bounded by jDπ/(2T) inside the aperture. This does not bound switching transients or supply a physical cascade.

## CC2265B · PROVED · Global stability of moments
Write μ_j(z)=∫₀¹ z(x)^j dx. For any two admissible profiles z,v,
    ||z−v||∞ ≤ C max_{1≤j≤r+1}|μ_j(z)−μ_j(v)|.
For distinct profiles list only the interior sign changes x_i of z−v, with count k≤r. Set s_i=z(x_i)=v(x_i). Choose the sign of P(t)=±∏(t−s_i) so that P at points strictly between z(x) and v(x) has the sign of z(x)−v(x). This works because both profiles increase and cross each common level at the same point. Each such t satisfies |t−s_i|≥λ|x−x_i|. With Q the primitive vanishing at zero,
    ∫[Q(z)−Q(v)] dx ≥ λ^k ∫|z−v| ∏|x−x_i| dx.
The coefficient sum in absolute value of Q is at most 2^k. The right integral divided by ||z−v||∞ is bounded away from zero uniformly: minimize over the compact sup-norm unit sphere in V and all lists in [0,1]^k, including collisions. A continuous nonzero function is nonzero on an interval, and finitely many factors cannot annihilate its integral there. Taking the worst of finitely many k proves the bound. It does not assert well-conditioned inversion as D grows.

## CC2265C · PROVED · Sharp depth for harmonic totals
At depths 0 through 2D+1, hit probabilities a μ_j identify a and z by B. In a harmonic class containing a strict interior profile, the consecutive depths through 2D do not suffice even for known a. In fact the derivative of (μ₁,...,μ_{2D+1}) is invertible at every admissible profile. A nonzero tangent f in V has at most 2D sign changes. Construct P as in B at levels z(x_i) for its sign changes, choosing the sign to match f. Then ∫f P(z)>0. This contradicts vanishing of every differential j∫f z^(j−1). Thus the square derivative has full rank. By the finite-dimensional inverse function theorem, near an interior point the last moment can vary with all earlier ones fixed. This proves necessity for the consecutive-depth total experiment only. Full comparator labels can contain additional information.

## CC2265D · PROVED · Paid calibration
Reserve a fixed positive fraction of N for equal-sized independent batches at depths 0,...,r+1. Only total hits are used in this block. Every empirical proportion has squared error expectation ≤1/(4n) for n attempts at that depth. Fit (â,ẑ) within N⁻¹ in maximum probability discrepancy of the best admissible fit, using a fixed countable dense list for measurability. The fitted probability error relative to truth is at most twice the empirical maximum error plus N⁻¹. Depth zero estimates a directly. Since μ_j≤1 and a≥a_min, the moment discrepancies are bounded by twice the probability discrepancy divided by a_min. Part B gives
    E[|â−a|²+||ẑ−z||∞²] ≤ C/N.
No comparator position is inferred from the calibration counts. The settings can be parked at a single allowed command for this block. Maximum required depth over the full protocol is max(M,r+1) for the onset hierarchy m≤M. The constants assume fixed M,r.

## CC2265E · PROVED · Transfer to phase estimation
Apply SC2264C–D on the remaining fixed fractions of the attempts. Use the fitted basis â ẑ^j and the actual hidden randomized depth j, j=0,...,m. In the target matrix integrate the fitted profiles over each true disturbed window. The empirical reference frequencies have conditional bias in each scaled entry at most
    1.5 (|â−a| + M ||ẑ−z||∞)
by telescoping. Conditional on the initial fit, all predictable-jitter martingale estimates still apply. Both the bound on the Taylor coefficient ball and the local inverse constant in SC2264D are uniform over the compact admissible class because derivatives through M+1 are bounded, ẑ'≥λ and â≥a_min. In particular one approximates the physical subdensity divided by â in the fitted coordinate. No input data are transformed by an unknown inverse clock.
Averaging the squared bias over the initial fit adds O(1/N) to the density risk. Thus the phase risk is bounded by
    C [J⁻² + J^(2m+2)/N + J^(2m)/N] + 4 Pr(order error).
Order calibration and placement fallback are as in JC2263C. This yields the sharp order max{N^(−2/(2m+4)), S⁻², ε²}, allowing one extra setting within S by adjusting fixed factors. For the lower bound fix the profiles, grant them to the reader and apply JC2263G. Hence a fixed unknown distortion within this class requires no externally shrinking amplitude tolerance. An arbitrary residual profile defect outside the class is not covered by this statement.

## CC2265F · NO-GO · Orientation and unrestricted shape
Without a known orientation, reflection x↦1−x preserves every total by substitution. Even with orientation fixed, no finite depth L identifies arbitrary smooth increasing transmissions from totals. Choose R the (L+1)st derivative of t^(L+1)(1−t)^(L+1) scaled by a nonzero constant. Integration by parts gives ∫t^j R=0 through L and a nonzero next moment. For small positive c the densities 1±cR on [0,1] are strictly positive and normalized. Their inverse cumulative functions map uniform time to these laws, have derivatives bounded away from zero, and yield identical totals through L but different profiles. This defeats the unrestricted total-count inversion, not all possible phase estimators. Independent depth-dependent efficiencies also confound totals: scale each efficiency by the ratio of old and perturbed moments, feasible for small perturbations at finitely many depths and efficiencies strictly inside (0,1).

## CC2265G · PROVED · A finite stress test
For affine z_s(x)=1/2+s(x−1/2) with s=.4 or .8, first moments coincide. Second moments equal 1/4+s²/12. Use 20000 attempts each at depths zero and two, common a≥.8. Select the larger slope if the depth-two frequency exceeds 17/60 times the bypass frequency. The mean signed margin is ≥.016. Hoeffding for the independent weighted Bernoulli averages bounds either error by exp(−2·20000·.016²/(1+(17/60)²)). This tests calibration only, not a phase reconstruction result at 40000 attempts.

## CC2265H · NUMERICAL · Checks
[Exact replay](checks/control.py) uses the reciprocal degree-80 positive exponential sum and shifted Legendre polynomials for F. [Output](experiments/control.txt) certifies classification error below .000077 and cancellation through depth eight. No full harmonic fit or physical experiment was executed. Independent literature priority and finite phase performance remain open.
