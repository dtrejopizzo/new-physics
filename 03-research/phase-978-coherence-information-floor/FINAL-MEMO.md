# CLOSED · One mixed packet with zero real-count information floor

## Record check

[976](../phase-976-local-coherence-rank/) compares minimax rates using changing alternatives. [977](../phase-977-shrinking-phase-budget/) prices one design. Here the reference source is fixed before the policy, shot count or phase budget is chosen. [Design](DESIGN.md), [search](bibliography/), [arithmetic](checks/floor.py), [receipt](experiments/floor.txt). The quadratic budget law below was added after the fixed-state argument.

## CIF1 · PROVED · Comparison and conventions

Use the filled sea, ordered pulse pair a,b and positive band of SPB3, with capture floor 0.19 and RMS cap 10 on each prepared orbital. Permit probability mixtures including countable mixtures, freshly and independently drawn each trial. Let z=Im〈a,K b〉 for the excess one-body kernel. At a fixed source take the infimum of classical transcript Fisher information over trace-norm differentiable two-sided source paths through it with z'=1. Include differentiable nuisance paths for unknown stationary additive probability offsets shared between signal and blank at each setting, at nominal zero. Use only paths giving regular probabilities. No independent signal drift in this definition. Transfer and efficiency are known. This infimum measures worst local sensitivity to z after allowing nuisance directions. It need not control finite-radius error.

There exists one source, arbitrarily close to the centered pure cosine packet, for which every finite adaptive one-real-row-per-copy design has floor zero even with offsets known. At the same source the four-group phase design has floor at least 73728/5 for N=100000 including blanks. More generally with the LCR5 imaginary fraction cap β, the supremum of floors there is Θ(Nβ²) for 0<β≤1 and N divisible by four under SPB3 caps. The zero result even grants arbitrary real time rows of norm ≤1, without slew limits. No assertion about multiple simultaneous counters.

## CIF2 · PROVED · A single least favorable reference

Write G for the cosine projector of SPB4. For each j take r_j=2^(−j) and the normalized smooth positive-band h_j± of LCR4 approximating (a±i b)/M_j on the window within 2r_j/M_j. Ignore finitely many small j. The imaginary gap of their projectors has magnitude at least 1/M_j². Their local difference has operator norm at most C/M_j² and real quadratic forms bounded by C r_j ||w||²/M_j² by the conjugate expansion, for an absolute C.

Let F_j±=(1−λ_j)G+λ_j P_h_j± with a common λ_j>0 small enough for both signs. By the two-vector decomposition of LCR4 each is a mixture of admissible pure packets, since G has strict slack. Require also λ_j below any given positive tolerance. Put

    ρ₀ = Σ_j p_j (F_j+ + F_j−)/2,

where p_j are strictly positive normalized geometric weights. This fixes a single source within that tolerance in half trace distance of G. For each j put Δ_j=z(F_j+)−z(F_j−). The line

    ρ_j(t)=ρ₀+t (F_j+−F_j−)/Δ_j,   |t|<p_j |Δ_j|/2

just shifts two positive mixture weights. Its target slope is one and its local kernel derivative has norm bounded by C and real quadratic norm at most C r_j. This does not require a uniform path radius. All paths belong to a common continuously parametrized source model allowing variation of the mixture weights.

## CIF3 · PROVED · Adaptive upper bound

Choose the global phase of each row w=x+i y with real x,y and ||y||≤β√q where q=||w||²≤1. The derivative of any signal probability on path j is bounded by C₁ η q (r_j+β) by expanding the quadratic form. Blanks have zero derivative. For β≤1/4 the sea alone supplies probability at least ηq/8 by the reverse triangle estimate in LCR5. Also probability is at most ηq since the full covariance is a contraction and η=4/5. A zero row is uninformative. Bernoulli information is thus at most C₂(r_j+β)² uniformly. Conditional scores have mean zero so cross terms vanish on adaptive summation. Random seeds are parameter independent and can be retained. Differentiation is legitimate even with continuous random settings since for each fixed j probabilities are affine in t at fixed histories and the nonzero score ratios are uniformly bounded. Taking j to infinity after bounding the entire N-shot information proves the upper bound including zero at β=0.

For β>1/4 take just one fixed j. Even observing the component label per trial gives finite information 4/(p_j Δ_j²) at zero by differentiating the two weights. Conditional on that label the preparation and detector do not depend on t, so conditional expectation of the label score bounds transcript information by its second moment times N. This is O(Nβ²) on the remaining interval.

## CIF4 · PROVED · Calibrated lower bound and operational meaning

Use the two rows of SPB1 with q=η=4/5 and sin(θ/2)=min(β,1/√2). The piecewise constant phases do not affect the SPB3 drive bounds. For each phase measure signal and blank N/4 times each. The signed contrast of means divided by D=2ηq sin θ is unbiased for z along every admitted path, because offsets cancel. Its variance is at most 4/(ND²) by four Bernoulli variances. At nominal zero all probabilities are interior by nonzero negative-frequency weight of compact window rows and η<1. Differentiating the finite transcript expectation gives covariance with the path score equal to one. Cauchy–Schwarz gives information at least ND²/4 along every path, proving the claimed order.

For the original angle sin θ=3/5, β=1/√10, D=96/125. The variance ceiling is 5/73728 at 100000 shots and standard deviation below 0.0083. In contrast no finite-variance real-policy estimator at ρ₀ can have derivative one on every path above. Indeed the same covariance bound forces its expectation derivatives along j to tend to zero. The score differentiation for an integrable estimator follows from bounded likelihood ratios and derivatives at fixed finite N on these real-row paths. This statement permits a biased real estimator to do well on a specified finite range.

## CIF5 · NO-GO · Unrestricted drift

If each signal probability can move independently within a fixed positive tolerance, the preceding positive floor fails. Along any one of the displayed paths offset the signal change by its negative at each setting, leaving blanks alone. The uniform derivative bound and sufficiently small |t| keep all corrections within tolerance. The transcript is then constant. For the four-group contrast, conditional errors of magnitude 0.0001 still imply absolute predictable bias at most 1/1920 by SPB3. A bounded systematic error and positive local information under unrestricted drift are different guarantees.

## Limits

The constructed mixture uses arbitrarily rare components. Its path radii can vanish, so zero information floor does not establish a macroscopic finite-risk gap. The comparison concerns one terminal row and a fixed local observable, not all marginal or signal-subspace strategies. Check finite-radius alternatives and whether a physically priced two-counter real receiver can synthesize the missing phase via sea correlations. Priority and independent review remain open.
