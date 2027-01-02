# Paid coherence threshold with repulsive shared preparation

## Record check
[Screen](bibliography/), [2734 A–D](../phase-2734-shared-sea/LAW.md), [2733 E](../phase-2733-relative-reference/LAW.md), [2763 F](../phase-2763-shared-tangents/LAW.md) and [2764](../phase-2764-sector-frame/LAW.md). Replace the independent-arm latent shift by a two-point rotation channel acting on the entire correlated state.

## ID2765A · CONDITIONAL · Interface
Fix the SS2734 square and four compact positive-band columns U, using the equalized finite aperture P of ST2763F, P*U=cI with norm error ≤10⁻⁹. The construction works by taking the restriction Gram above c²I and completing with orthogonal interval columns. Each of n rounds costs two accepted additions, a fixed reference and a private choice between target and any known standard on the square. Fresh common backgrounds may depend on past data before the choice, with joint vacancy ≥1/64. Use SS2734A relative phase and local gain model with real conditional harmonic ≥γ in (0,1], and subsequent offsets bounded by δ radians per arm, possibly depending on latent phase and target versus standard. No phase log or success side channel. Compare squared Euclidean minimax risk on the continuous square. Allow arbitrary processing of the four captured modes after the noise, including the random-axis counts. The lower instances are static in bath, with independent phase draws. The conclusion applies to any intermediate class containing those instances and obeying the upper assumptions.

## ID2765B · PROVED · Interacting continuum instance
On the four incident modes take Gibbs weights 2^(−m(m−1)/2) per occupation string of weight m. This is a repulsive pair Hamiltonian with βH=(log 2) sum over i<j of n_i n_j. It is bounded on the continuum CAR algebra and invariant under rotations of U. It is a separable orbital interaction, not a spatially local Coulomb model. The partition sum is 545/64. Thus v=64/545. Each slot mean is 185/545 and each pair mean 49/545 by summing strings. Their connected difference is nonzero with diagonal one-body matrix, excluding gauge-invariant Wick factorization. In the four orthogonal columns (P−cU)/sqrt(1−c²) use vacuum and take an independent even exterior state on the remaining line. The finite interval need not capture U exactly. This construction imposes no positive-energy restriction on the readout columns.

For any orthogonal added pair the success probability is (1+2+1/2)/Z by rotation invariance. Hence even after normalization the full captured state depends affinely on x. A rotation of the incident signal spinor about Z by angle θ acts on the captured state by the same rotation on the two signal slots: rotate U and the four vacuum partners in parallel, commute through the initial state and transform the two creations. The span of P transforms by that same matrix, so restriction intertwines the rotations. This proves covariance for all count sectors and coherences, including any reference correlations.

## ID2765C · PROVED · Sampling obstruction
Use ideal gains and relative rotations 0 and π on arm one with probabilities (1±γ)/2, arm two unchanged. By B the complete averaged state at x equals the unrotated state at γx. For targets (±t,0) this is simulable by a classical sign with mean ±γt followed by preparing the corresponding X eigenstate output (the affine injection extends to the disk). Standards are simulated independently using known coordinates. Giving n independent signs suffices even for adaptive selection and joint processing, since unused signs can be discarded. Put t=min(1/10,1/(2γ√n)). The product affinity is (1−γ²t²)^(n/2), so total variation is at most sqrt(1−(1−γ²t²)^n)≤1/2 by Cauchy–Schwarz on square roots and Bernoulli's inequality. Nearest-target testing gives worst squared risk ≥t²/4.

## ID2765D · PROVED · Drift obstruction
Take a=min(δ,γ/2). Shift the zero branch by +a and the π branch by −a on target trials in one world, reversing both signs in the other. Standards are unchanged. The effective complex multipliers are γ cos a ± i sin a. Let β be the positive or zero argument of the plus multiplier. Choose targets of radius 1/10 at angles ∓β. Both give identical averaged captured states by B. Every adaptive transcript is identical by induction including retained quantum outputs. The midpoint identity forces worst risk at least sin²β/100. Since tan β=tan(a)/γ≥a/γ and a/γ≤1/2, this is at least min(1,δ²/γ²)/500. This adversary requires label-dependent offsets correlated with the latent rotation. It does not establish the same floor for an independent fixed offset.

## ID2765E · PROVED · Matching rate
SS2734C–D uses only the aperture norm error, valid here, and a fair private calibration coin, charging every standard. With κ=0.01γ its projected feedback has risk at most 256(δ²+1/(n+1))/κ² after n rounds. The zero estimator also bounds risk by one. Combining C and D by max ≥ half the sum yields

    (1/1000) min(1,(1/n+δ²)/γ²) ≤ risk ≤ 2560000 min(1,(1/n+δ²)/γ²).

Hence uniform consistency along sequences is equivalent to √n γ tending to infinity and δ/γ tending to zero. This is an order result with loose constants. The adversary uses a continuum of allowed target states even though each lower bound needs only a pair.

## ID2765F · PROVED · Relation to the static comparison
At ideal readout the same bath also meets the faithfulness requirement of SF2764. Full occupation after addition has positive weight, is a separate total-number block and yields under vacuum attenuation independent occupations c² strictly between zero and one. Thus the static collective comparison and the moving minimax class share an interacting instance. A local cost improvement cannot defeat D because the two worlds vary the channel with the label, outside the static common frame. Neither conclusion optimizes over aperture designs or proves an effect of local transport.

## ID2765G · NUMERICAL · Controls
[Exact enumeration](checks/control.py) checks the Gibbs integer counts, success and lower constants. No simulated data or novelty claim.
