# Common signal reference under predictable drift

## Record check
[2305](../phase-2305-gain-ladder/LAW.md) priced preset count but trusted gains. Use [2304G](../phase-2304-shrinking-codes/LAW.md) for allocation, [2303D–F](../phase-2303-amplitude-threshold/LAW.md) for signed commands and [2302D](../phase-2302-clock-threshold/LAW.md) for attenuation. [Screen](bibliography/) remains preliminary. The reference allocation was chosen after bounding the trace of individual blocks.

## BG2306A · CONDITIONAL · Timing contract
Keep the positive pair, fixed energy B, transmission p≥1/2, independent negative-frequency rail seas, terminal bits and n matched blocks of 2305. Each block has a public preset and public dyadic shell pair i≤j, followed by private random measurement choices. Before those choices the two scalar drive multipliers g₁,g₂ and the terminal efficiencies η₁,η₂ may depend on all past data and the public allocation. They are fixed across signal and blank within the block. Assume known upper bounds on |g| and let λ=η₁η₂|g₁g₂|². Require the average λ within each public group to be at least a known constant λ₀>0 almost surely, allowing dropouts. No individual λ or average is supplied. Source preparations are identical and independent of the settings. Both backgrounds match within each block and remain independent across rails. No waveform distortion, role-dependent attenuation or additive clicks. The model includes nominal hardware as a subcase (take bounds admitting unit multipliers and efficiency). Private means independent of the current nuisance conditional on the past, not encryption.

## BG2306B · PROVED · A shared nonzero signal
Write R₀ for the unnormalized gated orbital density. On a fixed dyadic mesh of H intervals take the span of interior linear hats, with orthogonal projector P. For any H¹ function the piecewise linear interpolant at its true node values has L² error ≤C H^−1 ||f'||₂ by integrating the fundamental theorem on each cell. Zeroing its endpoint values adds at most C H^−1/2 ||f||_{H¹} by the trace bound of 2297B. Orthogonal projection is at least as accurate. By tensor telescoping, contraction and averaging squared errors over pure components,

    s = Tr[(P⊗P)R₀] ≥ p − C(1+B)/H ≥ 1/4

for a sufficiently large fixed H depending only on B. Also s≤1. This argument uses the squared norm of the rejected component, not the trace distance of normalized states. The quantity s is unknown and common to every group. Each member of a real orthonormal basis of the hat space is exactly piecewise linear on every sufficiently fine nested 2304G grid. Their products give s by summing diagonal entries. Constants may depend on H. Shrink the common drive prefactor to accommodate all these bounded profiles and the worst allowed gain, preserving the fixed signed code box and slew ceilings.

## BG2306C · PROVED · Randomized measurement primitive
Put J=n^(1/10). For a public group use the 2304G scale R and clock. A private query selects either a modified matrix entry as there, or the reference (uniformly choose one pair of basis vectors of B and multiply the diagonal score by (H−1)²). Write z for the desired entry or s. Use the 2303 signed replicas with threshold precision ceil(8 log₂ J), four-phase polarization for nondiagonal entries, and a random strength k uniform on 1,2,3. Implement finite linear combinations by drawing each term with equal probability and weighting by its coefficient divided by that probability. In particular use weights 3 times (3/2,−3/5,1/10) for the three strengths. Replay all commands for the blank. In 2303E divide by the nominal k⁴(γ/R)⁴ only, with no efficiency divisor.

Given the past and current gains the expected score equals λ z plus error bounded by C(R^−6+J^−8). Indeed the amplitude multiplier contributes |g|² per rail and multiplies its survival exponent by |g|². The third derivative bound of 2303E remains uniform since gains are bounded, and the three strengths see the same multipliers in conditional expectation. The zero-strength identity then factors the independent replicas. For the reference use the same replicated vector on the two sides of each desired projector with independent rounding seeds. Conditional second moments are at most C R⁴ by exclusion as in 2303F, with all finite weights absorbed. An independent randomization of query type is essential below.

## BG2306D · PROVED · Price of interleaving
Take dyadic i≤j with t=j i^(15/16)/J≤1, and M=floor(c n i^(−1/8) t^(1/4)) matched blocks as in 2301E. In each draw the reference with probability π=J⁶/(M√(ij)), otherwise draw one of d≤C i²j² matrix entries uniformly. The minimum M dominates J⁶ since t≥1/J and i≤J, so π≤1/2 eventually. These probabilities can be sampled exactly by successive fair binary digits and comparison to the algebraic threshold (or rounded up to a dyadic within a factor two, using the actual probability throughout). For any desired query average its score times its selection indicator divided by its probability over all M blocks. No random sample count denominator is used.

With λbar the realized public-group average, each matrix estimate differs from λbar z in mean square root by at most C[R²√(d/M)+R^−6+J^−8]. The reference estimate differs from λbar s by at most C[R²/√(Mπ)+R^−6+J^−8] in the same norm. Indeed subtract the conditional means at each step before summing. The resulting differences are martingale increments with second moments bounded by C R⁴ divided by selection probability, so cross terms vanish. Predictable nuisance sequences need not be independent of earlier outcomes. No conditioning on future gains is used.

All references come from the n matched blocks. Their expected count is ≤C J⁶ by the geometric sum of (ij)^−1/2. Thus O(n^(3/5)) expected reference blocks suffice. A deterministic cap of twice a fixed upper bound on this mean is also possible: on overflow return an arbitrary density. For independent role coins the count variance is at most its mean, so overflow costs O(J^−6) risk by Chebyshev. Use a deterministic schedule of public groups and independent coins for this implementation. This is not a lower bound on calibration cost.

## BG2306E · PROVED · Stable ratio and minimax order
Clip the real reference estimate from below at λ₀/4, and divide the matrix estimate by this clipped value. If Z is the true modified block and hats denote estimates, the trace error versus Z/s is bounded by

    C (||Zhat−λbar Z||₁ + ||Z||₁ |shat−λbar s|).

This is the difference of two fractions with denominators bounded below, using that clipping cannot increase reference error. Independence of the numerator and denominator is unnecessary. Modified shell amplitudes are O(1/i), O(1/j) in root mean square by 2302C since R≥j. Thus ||Z||₁≤C/(ij) by outer-product Cauchy-Schwarz. The matrix errors sum to O(1/J) exactly by 2304G, multiplying entry bounds by C i²j. For the extra reference term use R≤4J and R≥J^(53/93). Per block it is bounded in expectation by

    C [J^−1 (ij)^−3/4 + (J^(−318/93)+J^−8)/(ij)].

Both series sum to O(1/J). Modified strip bias and omitted tail are unchanged up to 1/s by 2304G. Thus the assembled matrix estimates R₀/s in expected trace norm O(1/J). Hermitize, take the positive part and normalize. Since Tr(R₀/s)=p/s≥1 this gives the desired normalized state with the same order. Nominal hardware is a submodel, so the 2301 lower power and 2305 preset necessity still hold. This proves the sharp order under A without estimating the absolute gain of any block.

## BG2306F · NO-GO · Leaked roles
If λ may be chosen after seeing the role, even an ideal unattenuated mean pair becomes λ_data Z and λ_ref s. Different ratios in different public groups are not removed by final scalar normalization. For instance all reference blocks may be erased, leaving data efficiency one and a public average above one half when the reference fraction is below half. More strongly a deterministic public pilot of fraction below half can always be erased with this average constraint. This refutes the calibration identity, not all conceivable methods under leakage. For an exact private-coin example with a pathwise floor take data λ=1 and reference λ=1/2 throughout, giving mismatched means despite average at least 1/2 on every history.

## BG2306G · NUMERICAL · Checks
The [exact controls](checks/control.py) enumerate a two-step history with adaptive attenuation and verify weighting, orthogonality of centered increments and a role leak. They check exponent bookkeeping, not hardware.

## BG2306H · OPEN · Boundary
Uniform scalar gain is much narrower than frequency-dependent transfer. Can a slowly varying unknown temporal gain profile be distinguished from the orbital coherence itself with only these observations? Determine the identifiable equivalence class before optimizing precision.
