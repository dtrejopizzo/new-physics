# CLOSED · A stable independence law for a shared phase standard

## Record check

[877](../phase-877-joint-error-resources/FINAL-MEMO.md) JERC3 uses a product of N means that can vanish exponentially fast. Replace it by products of normalized block sums. [876](../phase-876-branching-phase-memory/FINAL-MEMO.md) separates charge span from dimension. Here a single nondegenerate ladder suffices between arrivals. See [search limits](bibliography/). After design the smooth taper was replaced by a hard threshold selected in a low-mass boundary layer, to avoid retaining a coherent path label. [Finite check](checks/suffix.py) and [receipt](experiments/suffix.txt) verify the streaming probabilities for three-level tokens through seven steps. The general proof is analytic.

## AIEV1 · PROVED · Statement and robust converse

Use the independent uniform phase experiment of 877. Fix D≥2 and 0<s<C_D=cos(π/(D+1)). Let P be the joint law of the unit error phasors Z_i, Q the product of **their own** marginals and TV the supremum over events. Require |E Z_i|≥s for every i and TV(P,Q)≤δ. For 0<δ≤1/4 the minimum initial charge span obeys

    Θ_(s,D)( min{ N, √(N log(1/δ)) } ).

The same order holds for minimum peak carried charge span including the initial standard. Constants are independent of N and δ. This is a claim about charge width in the integer representation, not thermodynamic work or the number of charge levels simultaneously occupied by an external supply. The lower bound allows arbitrary invariant readout, degeneracy and delay. The upper bound uses immediate reports. At δ=0 use JERC3.

For a reference supported on an interval of integer span B, any bounded measurable function F of the errors transforming under common rotation by the kth character has E_P F=0 for integer k>B. Indeed reveal relative input angles as in JERC1. For fixed relative angles and outcome the function is a constant times exp(−ikt), with t the common angle. The likelihood as a function of t has no Fourier order above B by rotating the common angle into the reference. This also applies to arbitrary mixtures with invariant additional supplies. No regularity of F beyond measurability is needed.

Rotate each phasor by a fixed offset to make its mean real and positive. Partition into k≤N almost equal blocks. In a block of size b let U be the mean of the rotated variables and a=E_Q U≥s. Use U/|U| with zero at zero. Its real expectation under Q is at least 1−2r/b for r=(1−s²)/s². Indeed the variance of U is at most (1−s²)/b by product independence and the distance from the normalized phasor to one is at most 2|U−a|/a. At zero use directly 1≤2|U−a|²/a² for the real deficit. For b≥4r this gives at least exp(−4r/b) by log(1−x)≥−2x on [0,1/2]. Otherwise take the first rotated phasor alone. The resulting block function has degree one, modulus at most one and modulus of its mean at least exp(−c/b), c=4r max(1,log(1/s)).

Multiply the k block functions. Since b≥N/(2k), the product has modulus of its mean under Q at least exp(−2ck²/N). For B<N take k=B+1. The P expectation vanishes. A bounded unit-disk test has expectation difference at most 2 TV, giving

    B+1 ≥ √(N log(1/(2δ))/(2c)) whenever B<N.

Also B≥1 by the nonzero mean. This proves the stated lower order including the saturation regime.

## AIEV2 · PROVED · A narrow reference with stable marginals

Choose an odd constant m=2d+1≥3 with C_D C_m>s. Use m-level sine tokens indexed by j=−d,...,d (physical charge j+d). In the ideal independent product preparation their squared amplitudes define iid centered variables X_i. Define

    A=max_(1≤i≤N) |X_i+...+X_N|.

For integer R≥2d√N put τ=2 exp(−R²/(8Nd²)). Then Pr(A≥R/2)≤τ by the bounded-increment exponential maximal inequality of [871](../phase-871-soft-ladder-reset/FINAL-MEMO.md) applied in reverse order (range 2d). Assume τ≤1/2. Choose a deterministic integer T from R through 2R−1 with

    Pr(|A−T|≤2d) ≤ (4d+1)τ/R.

For this display take R≥4d as well. Sum over candidate T: each trajectory contributes at most 4d+1 times and only if A≥R−2d≥R/2. The choice uses the known token distribution, not observed signals.

Use the normalized pure product amplitudes restricted to A≤T. This defines the prepared state, not postselection of experimental records. Its trace distance from the ideal product is at most √τ by pure-state overlap. More importantly the trace distance of **each** reduced token from its ideal pure state is at most

    e = (4d+1)τ/[R(1−τ)].

To see this, fix every other coordinate when tracing them out. If every value of the chosen coordinate passes, the corresponding normalized vector is the original token. If none pass its weight is zero. Otherwise changing that coordinate changes A by at most 2d, so every completion falls in the displayed boundary layer. The total normalized weight of these exceptional vectors is at most e. Convexity of trace distance proves the assertion even though the joint state is entangled.

## AIEV3 · PROVED · Controlling the product of the actual marginals

Use the 868 sector Fourier readout independently on each signal-token pair, with an independent uniformly offset grid in each sector. Replace each reported angle independently by uniform noise with fixed probability η in (0,1) chosen so s₀=(1−η)C_D C_m>s. Before replacement the continuous angle density relative to normalized Haar measure is given by a direct sum of rank-one Fourier effects of norm at most m, since each fixed total sector has length at most m. Thus the ideal product output has marginal densities p_i≥η, and the actual marginal densities q_i differ by at most 2m e pointwise by trace duality. Also |E_P Z_i|≥s₀−2e. These statements hold for every input phase vector since translating the signal phases translates the reported angles and leaves the errors unchanged.

The joint output is within √τ of the ideal product by trace contraction. Each squared L² distance between square-root densities is at most 4m² e²/η by rationalizing the difference. For products these squared distances are subadditive by multiplying affinities, and TV is at most the square-root-density L² distance by Cauchy–Schwarz. Consequently

    TV(P,Q) ≤ √τ + 2m √(N/η) e.

This step matters because closeness to some product alone does not give the same tolerance to the product of the actual marginals. Choose R=ceil(K d √(N log(1/δ))) with fixed K sufficiently large depending only on s,D. Indeed K≥4 ensures both size constraints and τ≤2δ^(K²/8); moreover √N e≤2(4d+1)τ/d. Increasing K makes the displayed TV bound at most δ and 2e≤s₀−s uniformly on 0<δ≤1/4.

## AIEV4 · PROVED · Streaming implementation

A wide virtual token tensor product is not required. For a suffix of n tokens define p_n(k) as its ideal probability of total centered charge k and all internal suffix sums bounded by T. Then p₀(0)=1, other entries zero, and

    p_n(k)=1_(|k|≤T) sum_j Pr(X=j) p_(n−1)(k−j).

Initialize a single ladder indexed by −T,...,T with amplitudes proportional to √p_N(k). At each step with n tokens remaining apply

    |k> → sum_j √[Pr(X=j) p_(n−1)(k−j)/p_n(k)] |j> |k−j>.

Only occupied inputs are prescribed. Distinct k have orthogonal images and normalization follows from the recursion. In physical units the memory index is k+T. Supply a blank token of charge d, so j+d plus k−j+T preserves total charge. Complete the map unitarily inside each sector. Multiplying the amplitudes telescopes to the normalized restricted product state. Measuring each emitted token immediately and discarding it gives the same joint statistics because later emissions act on the remaining ladder only. No outcome conditions acceptance. The carried memory has span 2T with no persistent multiplicity. Temporary token and signal widths are constant for fixed s,D. The independent charge supplies cost Nd units over the run. The recursion and preparation require exact coefficient control.

If the prescribed T is larger than Nd use the untruncated product with ladder span 2Nd instead. This proves the matching upper order and also exact independence at linear cost. For fixed nonzero tolerance the scaling is square root, whereas δ=exp(−aN) with fixed a>0 forces linear span. This distinction uses the full error law, not just vanishing pairwise covariance.

## OPEN

The result assumes exact charge-sector operations and invariant fresh supplies. Bound the impact of finite precision, drive latency and nonideal energy references. The standard is prepared specifically for the horizon. A single apparatus with unknown stopping time needs a separate analysis. Compare prior work on approximate cloning, shared coherence and information-theoretic compression. All gates and priority remain open.
