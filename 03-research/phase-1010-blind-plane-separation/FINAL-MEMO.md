# CLOSED · Continuous coherence visible only in coincidences under a marginal constraint

## Record check

[1009](../phase-1009-occupied-plane-order/FINAL-MEMO.md) route 1009-2 reopens for simultaneous counts. [752](../phase-752-sea-loss-order/FINAL-MEMO.md) bounds overlap under blindness without this plane comparison. [Design](DESIGN.md), [search](bibliography/), [certificate](checks/edge.py), [receipt](experiments/edge.txt). The selected sideband amplitude, row scaling and threshold follow exploratory overlap calculations. Priority and independent review pending.

## BPS1 · PROVED · The exchange test

Use the duration-12 centered aperture, carrier 2, [999](../phase-999-aperture-phase-ceiling/FINAL-MEMO.md) continuous one-electron mixture θ∈[−1,1], and a full stationary negative-frequency sea independent of the excitation. Assume exact timing and nominal controls. Let w₁,w₂ be the incoming components of two orthonormal detector modes with vacuum completion. Write B for the compressed sea covariance and S for the compressed injected one-electron density, using entries 〈w_i,C w_j〉. Before efficiency loss the two means are B_ii+S_ii and

    p₁₁ = det B + B₁₁ S₂₂ + B₂₂ S₁₁ − 2 Re(conj(B₁₂) S₁₂).

Indeed at each pure endpoint the sea plus orthogonal occupied orbital is a Slater state. Antisymmetrizing the two occupied contractions gives the determinant of the compressed sum, whose rank-one signal determinant vanishes. Average the two endpoint laws, not their determinants after averaging. Independent detection of efficiency η multiplies p₁₁ by η². These three numbers determine all four cells.

Call each count blind if its mean is independent of θ. Put u_i=〈w_i,u〉 and v_i=〈w_i,v〉 for the normalized orbitals. Blindness means Im(conj(u_i)v_i)=0. Rephase each row so both overlaps are real, allowing zeros. Set J=u₁v₂−u₂v₁. Then S₁₂ has derivative −iJ/2 and the measured double slope is η² J Im B₁₂ in this convention. Thus nonzero determinant and nonreal background overlap together are necessary and sufficient for identifiability by the fixed pair at positive efficiency with known response. The derivative of connected coincidence is identical since both means are fixed.

## BPS2 · NO-GO · All blind rows in a common even plane

Allow arbitrary complex combinations of u,v after multiplying both by one common real even gate on the aperture. In the carrier frame these two templates are real even. If their real overlap matrix against u,v is singular then J=0. Otherwise the rephasing in BPS1 forces both coefficient vectors to be real by inversion. Their centered Fourier transforms are real. Compression of any real spectral occupation multiplier therefore has real off-diagonal entry in that gauge. The slope vanishes. This includes arbitrary gate choices per trial and both tapered and untapered planes, with vacuum loss. For the filled sea every adaptive protocol whose two rows satisfy this condition at every history has a θ-independent transcript by conditioning. Independent calibration cannot help. Its minimax absolute loss is one by the endpoint triangle inequality. This statement excludes nonblind planes such as the winning receiver of [1008](../phase-1008-matched-plane-order/FINAL-MEMO.md).

## BPS3 · PROVED · A continuum counter-design outside that plane

Write y=t/6, a=(1−y²)³, b=12y²a and l=0.23. Use the following baseband rows times exp(2it), zero outside the window:

    w₁ envelope = l a (1+cos(2t)),
    w₂ envelope = l (b ± a sin(2t)).

All signal overlaps are real by parity, and changing the sign leaves them unchanged. The two rows are simultaneous: split the field equally with an empty input rail, then capture √2 times each row on its own rail. The linked integrals bound unscaled envelope squared norms in y by 1.1 and 1.5, so each arm has loading below 12 l²·1.5<1. In fact the loading is below 0.953. The inverse coupling in [1003](../phase-1003-physical-transfer-envelope/FINAL-MEMO.md) is bounded with two bounded derivatives since the envelopes vanish to order three at both ends and the survival denominator squared exceeds 0.047. The first-order command therefore has finite amplitude and slew. This does not assert the old numerical caps at this loading. Identical finite caps sufficient for these arms can be granted to all BPS2 rivals since that obstruction has no amplitude limit.

The certificate uses the MPO2 transforms U,V. The unnormalized determinant of their integrals against a(1+cos(12y)), b exceeds 44. Normalization gives J>36 l²·44/(2π·222)>0.060. For verification, Taylor truncations through degrees 39 for U,V and 111 for cosines through argument 24 have uniform errors below 10⁻¹² by the factorial bounds. The transform magnitudes are at most 2 and 310 and the template magnitudes at most 12. Thus each overlap error is below 10⁻⁸ and determinant error below 0.001 by the product rule. The norm estimates expand the trigonometric squares by double angles with error below 10⁻⁸.

Let A be the unitary Fourier transform of a(t/6) on the window, A_j(ω)=A(ω−j). In negative frequencies the first spectrum divided by l is A₂+(A₀+A₄)/2. The imaginary part of the second divided by l is ∓(A₀−A₄)/2. The b contribution is real. Put S=∫a²dy and e=∫|a''(y)|²dy/(32·6⁴). On the negative half-line A₀ has squared norm 6S/2 and A₂,A₄ each have squared norm at most 6e by evenness and the fourth spectral moment. Cauchy–Schwarz therefore gives

    |Im B₁₂| ≥ 6 l² [(S/2−e)/4 − √e(√(S/2)+√e)/2] > 0.024.

The imaginary overlap reverses sign, with unchanged diagonal and real part. Thus p₁₁ for the two settings has a common intercept and opposite slopes of magnitude above 0.0009 at η≥0.8. This holds for all θ. Removing the sea makes the entire pair law constant. A spectrum even about the carrier also cancels the imaginary integral. The effect uses spectral asymmetry as well as the odd envelope.

## BPS4 · PROVED · Operational scope

At known nonzero slope magnitude g and known sign convention, difference the two empirical coincidence frequencies and divide by 2g with the appropriate sign. With N even balanced independent trials this is unbiased before clipping, with variance ≤1/(4Ng²). Hence the continuous parameter is consistently estimable. At N=100000 the certified bound using only 0.0009 exceeds one and does not certify useful absolute precision. The sign difference cancels the intercept but does not calibrate g. The four cells themselves admit classical joint sampling, so this is not a contextuality witness. The effect is a strict separation for individually blind counters, not a win against unrestricted plane strategies. Next optimize the slope-to-noise ratio with paid calibration or bound it against nonblind plane access.
