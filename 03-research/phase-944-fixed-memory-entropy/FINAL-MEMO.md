# CLOSED · From two predictions to a common recovery

## Record check

[943-2](../phase-943-extension-recovery/FINAL-MEMO.md) erased a varying marginal. Now fix it. Use [942 spectral calculation](../phase-942-two-axis-recovery-frontier/FINAL-MEMO.md), [071 recovery](../phase-071-recovery-risk/FINAL-MEMO.md), [source audit](bibliography/) and [design](DESIGN.md). Analytic results only. Priority unresolved.

## FME1 · PROVED · Exact worst-case entropy loss

Let N ⊂ M be a unital von Neumann inclusion. All normal states ρ in a family share marginals τ=I/2 on a trusted qubit and faithful σ on M. Write D_M and D_N for Araki relative entropy to τ tensor σ before and after restriction of the memory. Use natural logs. With the two axes and weights of 942 write t for the optimal delayed prediction bias on N, h=a·b and q=λ²+μ². For θ in [0,π] put

    x²,y² = q + 2λμ(h cos θ ± √(1−h²) sin θ),   x,y ≥ 0,
    Z_θ(s) = (cosh(sx)+cosh(sy))/2,
    K(s) = max_θ log Z_θ(s),    J(t) = sup_{s≥0} (st−K(s)).

Then

    D_N ≥ J(t),       0 ≤ D_M−D_N ≤ log 4 − J(t).

Both outer bounds are attained at every t when varying the inclusion and faithful marginal. No claim of attainment for each prescribed σ.

Proof. D_M ≤ log 4 since averaging the four qubit Pauli conjugates gives τ tensor σ ≥ ρ/4. Here we use the standard Araki order bound (in standard form the relative modular quadratic form on xξ_ρ is the reference evaluated on x supp(ρ) x*, hence dominates one quarter of the self-reference form. Take negative log by operator monotonicity with positive regularization and spectral limits on ξ_ρ, a unit eigenvector at one for self-reference). Restriction decreases D. Measure S from TQRF2 on N. Classical exponential tilting of the reference outcome law gives D_N ≥ st − log (τ tensor σ)(exp(sS)) by data processing, equivalently by finite spectral partitions and uniform approximation. The normalized qubit trace of exp(sS) is Z_θ(s) in the functional calculus of UV by TQRF2, with θ the unsigned spectral angle. This proves the inequalities even without a trace on M.

### Attainment

Realize each θ by Pauli symmetries U,V on a second qubit with axes at angle θ. The real correlation coefficient matrix of S admits a signed singular value decomposition by proper rotations (absorb reflections into diagonal signs). Qubit rotations implement these by exponentiating Pauli matrices. Thus S is locally Bell diagonal since the three matched Pauli products commute with common Bell eigenbasis. Its four eigenvalues are ±x, ±y by TQRF2. The normalized Gibbs state proportional to exp(sS) has both marginals tracial, score for these chosen signs ∂s log Z_θ and entropy to the product equal to s times this score minus log Z_θ.

For 0<t<1 a maximizing s is finite and positive. Indeed K'(0)=0 by uniform Taylor expansion and K(s)≥s−log 4 by choosing cos θ=h. The left and right derivatives of the convex maximum K are the smallest and largest slopes of active branches. To see this, bound difference quotients by a branch active at the base and one active at the displaced point, then use compactness and continuity of derivatives along converging subsequences. Mix at most two active Gibbs states with a visible classical flag to realize t between these slopes. Drop zero weights. Entropy averages over flags and equals J(t). The optimal score cannot exceed the chosen score because the bound at this same positive s would strictly increase. At zero take the product state.

At one, exp(−s) max Z_θ tends to m/4 with m=1 for nonparallel axes and 2 otherwise. Indeed x=1 requires cos θ=h and then y²=1−4λμ(1−h²). Along any maximizing subsequence compactness forces x→1, and each positive exponential contributes at most 1/4 after scaling. The matching lower bound follows at cos θ=h. Thus J(1)=log(4/m) by the same lower bound on Z for every s. Use the uniform top eigenspace state there.

Finally expose the Bell eigenstate index as an additional classical memory label in M, hidden in N. Conditional on both flags the state is maximally entangled so D_M=log 4 by direct block calculation. The memory marginal is faithful on the direct sum of positive-weight blocks, each with tracial second qubit. N repeats the second-qubit algebra across hidden indices within each visible flag. Tensoring with a common faithful type III spectator preserves both entropies by data processing in both directions and preserves the score by slicing. This is a sharpness construction, not an assumption of classical memory in the upper bound.

## FME2 · PROVED · Common recovery

There is one normal memory channel from N to M depending only on σ and the inclusion such that for every family member the squared fidelity of recovered and original joint states is at least

    exp(J(t))/4.

Apply [071 RR1](../phase-071-recovery-risk/FINAL-MEMO.md) and the [cited Theorem 2](../phase-071-recovery-risk/bibliography/) to the amplified inclusion with product reference. The reference GNS isometry factors as identity on qubit Hilbert–Schmidt space tensor the memory isometry. Both modular conjugations factor, cancelling on the qubit, and tracial modular rotations there are trivial. Thus every rotated map and its average act identically on the qubit. The theorem gives squared fidelity at least exp(−(D_M−D_N)), yielding the claim. In particular perfect prediction for two nonparallel axes forces exact common recovery. No knowledge of the particular correlations is required. Neither physical access to this channel nor optimality at intermediate scores follows.

## FME3 · PROVED · Orthogonal axes and endpoint controls

For h=0, x²+y² is fixed. Each even power sum x^(2n)+y^(2n) for n≥1 increases weakly with the split by convexity, so θ=π/2 maximizes Z. Hence K=log cosh(λs)+log cosh(μs). At equal weights set p=(1+t)/2. Solving t=tanh(s/2) gives

    log 4 − J(t) = 2[−p log p − (1−p) log(1−p)]

with continuous endpoint convention. For parallel axes K=log cosh s and perfect prediction guarantees only 1/2 squared fidelity.

The latter guarantee is tight. On a uniformly random hidden bit assign the two Bell vectors Φ± in either order, with visible second qubit and trusted Z queries. The restrictions coincide and memory marginals coincide. The two full supports are orthogonal, so any common output has worst squared fidelity at most 1/2 by support testing. At t=0 use four Bell vectors on four uniform hidden labels with four cyclic assignments to obtain 1/4 by the same argument. These counterfamilies survive a common type III spectator.

Next determine the sharp common squared fidelity at intermediate scores, where the entropy theorem need not be tight. Keep separate from full tomography, calibration and the physical control gates.
