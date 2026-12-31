# CLOSED · A bounded score for every cross-arm coincidence

## Record check

[424-2](../phase-424-exchange-inversion/FINAL-MEMO.md) reopens with explicit readout and conditioning. [Search](bibliography/). Priority OPEN. Conditioning on the energy band, offset demodulation and the oscillatory tail estimate were developed after design. The numbers are analytic guarantees, not laboratory measurements.

## XSC1 · PROVED · No division by a rare population

Use EXI1–2 at d=9/4, β=4/9. Write x=ρ₀₁, y=ρ₁₂, w=ρ₀₂, S=x+y. Condition first on a split and on the energy band k of nonzero probability p_k. The time density is D/2 independently of k, since integration over the band kills the exchange term. For Fourier transform with kernel exp(−2πifu), put

    V(f) = exp(−2πifu),   U = exp(2πide),   δ=β/2.
    G = i exp(2πide₀)/π.

The following ideal per-event scores have the indicated conditional expectations:

    s = 2 V(1)/(1+exp(−2πid))                  → S
    v = 2 V(2+δ)                              → w
    h_j = −2 U V(j+δ)/G,  j=1,−1             → [H_k]_j / p_k.

Indeed the transform of |F|² is the triangle (1−|f|/β)₊ by overlap of the flat bands. The shifted slot multiplies the transform by exp(−2πifd). At f=2+δ this phase is one, and only the second harmonic contributes. For the last line, integrating EXI2 against U cancels the direct term and the opposite exchange term (one and two full cycles), leaving −conjugate(F(u))F(u−d)H_k/(2p_k). The envelope product has transform supported on [−β,β]. At δ it equals

    β⁻¹ ∫ from e₀ to e₀+β−δ exp(2πide) de = G

by pairing first-band frequencies separated by δ. The translates of this support by distinct integer harmonics are disjoint. This explains why the side offset matters: the zero-offset overlap is zero by orthogonality.

Set A=(h₁+i conjugate(h₋₁))/2 and B=(h₁−i conjugate(h₋₁))/(2i). By EXI4 return the following upper entries in order 01,12,02:

| k | 01 | 12 | 02 |
|---|---|---|---|
| 0 | A | s−A | v |
| 1 | A | B | v |
| 2 | s−B | B | v |

Each row has conditional mean (x,y,w). For example in band two the row product for B is p₂ y, so the probability normalization supplies the division automatically. Zero populations never require a formula evaluation on a zero-probability event. Use the one-hot band vector for the diagonal and complete by Hermitian symmetry. This is an unbiased linear reconstruction from two-copy statistics in the ideal experiment.

## XSC2 · PROVED · Finite cells and detector envelope

Keep the same fixed source and phase reference for independent attempts. Use independent uniform loss with unknown efficiencies ≥.8 on each arm. First add independent centered time error in units T with RMS ≤j=.002, independent of the record. Retain reported times in [−R,d+R] for integer R≥2 and use midpoint cells of width 1/12. This assumes reported-time gating with no previous analog clipping. Divide each energy band into eight equal cells. Assume correct band and allow arbitrary within-band cell errors of conditional probability ≤.001 given band and retention. The response law is stationary across trials. Other timing offsets and the spectral origin are calibrated. These are input tolerances, not inferred from the same observations.

Use the recorded cell centers in all scores. Divide each V(f) by sinc(πf/12) and each U by sinc(π/8). Before clipping and misclassification these corrections exactly implement the corresponding expectations for the jittered distribution. For energy the step exponential has mean zero against the constant and opposite harmonic by the eight-root sum, and its product with the inverse exponential averages to sinc(π/8). For time, the midpoint exponential divided by the continuous exponential is periodic with period 1/12, with constant coefficient sinc(πf/12). All other replicas have frequencies f+12m outside [−2−β,2+β] for m≠0. Both relevant densities have this support in Fourier space, unchanged by independent jitter convolution. To justify averaging, convolve the periodic ratio with the normalized squared geometric sum of length n on a period. This nonnegative kernel has integral one by orthogonality and vanishing mass outside any neighborhood of zero by the geometric sum bound. These finite Fourier averages converge at continuity points and stay bounded by one. Cell boundaries have probability zero. Dominated convergence gives the assertion.

Here is a tail bound independent of ρ. Put L=R−1. For either slot outside its own radius L the density is sin²(πβu)P(u)/(βπ²u²) in slot coordinates. The numerator has constant coefficient 1/2, coefficient absolute sum ≤3 by a pure-state expansion and Cauchy followed by mixing, and nonzero frequencies of magnitude ≥β. Integration by parts bounds each oscillating integral on one tail by 1/(πβL²). The two tails together and Chebyshev for jitter exceeding one give

    τ = [1/L + 5/(πβ L²)]/(βπ²) + j².

This controls rejection conditional on any band. Since the time density D/2 does not depend on k, band frequencies among accepted observations still estimate p exactly.

## XSC3 · PROVED · Finite cost

For components s,v,A or B respectively use (frequency magnitude bound f, ideal amplitude bound b) equal to (1,√2), (2+δ,2), (1+δ,2π). Let I=1 for exchange components A,B and zero otherwise. A valid magnitude bound after digitization is

    C = b / [(1−(πf/12)²/6)(1−(π/8)²/6)^I].

Use the triangle inequality for the two half-weight exchange terms. The mean error conditional on a retained band is bounded by

    D_b = [τ(C+1)+2bπ²f²j²]/(1−τ) + .002 I C.

Indeed Taylor with zero mean bounds the characteristic function error by 2π²f²j² before clipping. Removing the tail costs τC and renormalizing the ideal mean costs at most τ since the used means have magnitude ≤1. Cell corruption can change the exchange score by at most 2C. For n retained samples set r_b=√(C²/n+D_b²).

Average the matrices, then project in Hilbert–Schmidt norm onto densities. For a fixed k the two adjacent entries have conditional second moments bounded by C_A² and (C_A+C_s)² in some order, or both by C_A². Their conditional squared biases obey the same sum bound with D replacing C. Mixing over k preserves the second moment sum and Jensen bounds the squared unconditional bias. Using variance ≤ second moment, Minkowski for the two-component vectors (C/√n,D), diagonal multinomial variance ≤1/n and nonexpansive projection, squared HS risk is at most

    1/n + 2[r_A²+(r_A+r_s)²+r_v²].

This bounds absolute density loss in the calibrated frame and hence orbit loss. Use the first n=15000 retained coincidences among 50000 attempts or report I/3 if insufficient. The first n marks conditional on success are iid from the retained law by conditioning on the indicator sequence. The mean count is at least μ=50000·.8²(1−τ)/2. For μ>n a lower-tail bound is exp(−(μ−n)²/(2μ)): multiply Bernoulli negative exponential moments, use 1+x≤exp x and exp(−t)≤1−t+t²/2 with t=1−n/μ. The [check](checks/scores.py) verifies exponent >12 and adds 2/(2.7)^12 for failure. It checks the row identities on exact fixtures, not a simulated detector or an end-to-end score implementation.

| R | Time cells | Squared risk upper |
|---|---:|---:|
| 20 | 507 | .100156 |
| 24 | 603 | .072196 |
| 32 | 795 | .046847 |
| 64 | 1563 | .024464 |

See [receipt](experiments/scores.txt). R=24 consumes a reported aperture 50.25T and 24 energy cells across the three bands. The 100000 electrons are used in isolated independent pairs. Phase 423's marginal floor does not apply to this changed preparation. Neither practical shot cadence nor signal-control superiority is implied.

## OPEN

The score depends on calibrated delay and spectral registration. Can nuisance shifts be estimated from the same record, and how much precision is lost when a real gate precedes time digitization?
