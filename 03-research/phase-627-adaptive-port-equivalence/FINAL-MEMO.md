# CLOSED · Adaptive and complementary occupation information

## Record check

[626-1](../phase-626-thermal-aperture/FINAL-MEMO.md) reopens under adaptive phase feedback or the second count. [623](../phase-623-occupied-bell-capture/FINAL-MEMO.md) gives the local table. [Search limits](bibliography/README.md). The envelope reduction, reflection argument and budget were selected after design. [Arithmetic check](checks/ports.py) and [receipt](experiments/ports.txt) verify constants and sample identities. No priority claim.

## APE1 · PROVED · Exact resource identity

Use THA1 with a common normalized scalar gate on both rails and perfect A tag available before choosing the B axis. Let L=ηr, U=η(r+q), d=U−L, a=U(1−L), b=L(1−U), w=a+b. Assume identical independent gauge-invariant quasifree baths. For a single balanced gate the click probability p=L+d(1+cos t)/2 depends on the difference t between the unknown conditional phase and the recorded axis. Its pointwise Fisher supremum over axes is

    H=(√a−√b)².

Indeed the information is (p−L)(U−p)/[p(1−p)]. Subtracting the numerator from H p(1−p) gives

    [√(LU)(1−p)−√((1−L)(1−U))p]².

For 0<L<U<1 equality holds at the unique root in the open interval (its odds are the geometric mean of endpoint odds). For one dark endpoint take the interior limit, not the zero-probability point. For L=0,U=1 every interior point works. A constant gate has zero information.

Now count both complementary outputs in a balanced basis. The empty and double probabilities are (1−L)(1−U) and LU. The two single probabilities are (w±d cos t)/2 by OBC1. Label rotation or unbalanced axes cannot increase the contrast beyond d. Uniform angle averaging gives

    w G(d/w)=w−√(w²−d²)=H

by JCO1, with zero for w=0. It is the fixed-design maximin phase information: the circular mean upper bounds the minimum for every randomized design and uniform rotation equalizes it. The phase score is orthogonal to smooth endpoint nuisances by reflection. The fair-tag β projection gives H/4 for collision phase in this common design. Conversely the β direction with coefficient 1/2 bounds any fixed tag-dependent design by the same value after averaging over both phases.

This equality compares adaptive one-port and nonadaptive matched complementary ports only. If the pair can also track quadrature it gives d²/w locally, strictly above H for 0<b<a. Independently recording two arbitrary temporal modes need not implement this table.

## APE2 · PROVED · Envelope and feedback optimization

Any normalized two-component single gate from THA1 defines a trace-one temporal matrix σ=Σ |g_j⟩⟨g_j|. Its q,r and derivative energy are linear in σ. There is a pure profile with identical q,r and no greater energy. Indeed in its at most two-dimensional support, if rank two choose a nonzero Hermitian perturbation preserving trace, q and r (four real dimensions, at most three constraints). Choose sign for nonincreasing derivative energy, and continue until the first eigenvalue vanishes. The trace-zero direction is indefinite, so the endpoint is finite and positive semidefinite. Thus no extra bandwidth is needed to replace the gate by a balanced common profile. At any fixed q,r an unbalanced sinusoid has a smaller slope squared at each reachable p. Hence max H over common profiles bounds every single-count policy per conditional phase, even with feedback. Conditional log scores are martingale differences, so the collision information with the β nuisance removed is at most N max H/4 by the same half-direction. The complementary matched design attains this per-attempt bound without feedback, choosing the best profile for the specified bath by compactness as in THA1.

For a fixed profile with regular unknown endpoints, an asymptotically vanishing pilot fraction suffices. Use m→∞ and m/N→0 random uniform axes. The conditional sign 2 click−1 has mean U+L−1+d cos t. Its zeroth and first harmonics consistently estimate the sum, d and phase in each tag. For d>0 use clipped consistent endpoint estimates to compute the maximizing offset in APE1. Choose its two reflected versions about the learned phase with equal probability. The conditional information tends in probability and expectation to H by continuity and boundedness. For a known dark boundary approach it slowly, for instance with phase offset m^(−1/4) from the dark setting versus O_P(m^−1/2) pilot error.

More explicitly, use the modulus of the first harmonic for d, and use a fresh uniform phase if its argument is undefined. The entire pilot distribution reflected about the true phase in each tag leaves the endpoint estimates fixed and reflects the fitted direction. In the score calculation the realized controls are fixed given the past. Conditional phase versus amplitude cross terms are odd under this reflection, so vanish in expectation, including the pilot. The two phase informations are equal by rotation and tag symmetry. Thus eliminating unknown regular amplitudes and β preserves the limiting H/4. This concerns expected Fisher information of the sequential record. Choosing an optimal envelope for an unknown bath is a separate learning problem.

## APE3 · PROVED · Charged finite comparison

Use the THA3 common taper with ℓ=7/93312, η=0.95, d≥d₀=η(1−ℓ) and L≤ℓ. The complementary record retains H≥d₀−2√(ℓ(1−d₀))>0.945 of the ideal collision value at all temperatures. For one port take N=100000 tagged attempts with m=8000 pilots as above. For each tag estimate its phasor by the mean over all m attempts of four times the tag indicator times the sign times exp(i axis). Expectation is d times the unit phasor and expected squared error ≤8/m. The event of angular error greater than 0.2 has probability at most

    B=8/(m d₀² sin²(0.2))

by the tangent disk and Markov's inequality. Use both offsets ±0.55 around the fitted dark direction equiprobably on subsequent attempts. No thermal fitting is required. On good alignment the click probability is L+d x with x between sin²(0.175)>0.03 and sin²(0.375)≤9/64. The phase information is bounded below by

    d² x(1−x)/[(L+d x)(1−L−d x)]
    ≥ d₀(1−9/64)/(1−d₀·9/64)/(1+ℓ/(0.03 d₀)) = J₀,

by dropping L in the second factor and monotonicity. Bad alignments still give nonnegative information. The reflection argument applies exactly here. With THA3 the full-record retained fraction exceeds

    0.08·0.767 + 0.92(1−B)J₀ > 0.89.

These are design information guarantees, not confidence statements for an estimator. The fixed binary ceiling below 0.777 is therefore beaten at the same exposure. The two-port option spends a second detector. The single-port option requires classical memory and tag-dependent axis control. Both assume calibrated relative phases, independent fresh thermal channels and the complete swap. No GHz switching or latency bound is inferred.

## OPEN

Does the equality diagnose independent thermal occupations? For a correlated residual pair the double probability changes while the one-port sinusoid can stay fixed. Determine how the discrepancy constrains connected correlations and whether it excludes plausible classical controls.
