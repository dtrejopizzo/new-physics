# CLOSED · Identifiability and calibration with dispersive propagation
## Record check
[Coverage](bibliography/). DERIVED. Reopen [1561](../phase-1561-dispersive-link/FINAL-MEMO.md) at B=400. Choices of pilot count, product estimator, delay grid and refined polynomial bound are post-design. Assume independent thermal rail inputs, identical emission profiles, common port intensities, fixed unknown phase per rail and fixed residual envelope displacement per rail after nominal delay. Include carrier shift in the unknown phase. Keep 1560 assumptions except for a scheduled change of emitter preparation. No other phase reference enters the receiver.

## PP1562A · NO-GO · A hidden rotation
Let a single-electron rail amplitude gain exp(iφ_j). Write w=exp(i(φ₁+φ₂−φ₃−φ₄)). The ideal 1553 AB entry z/4 is rotated to wz/4, while all diagonal words are invariant. This confounding also holds for the full fixed-source cascade: rotate every emitter on a given rail index across source, bath and unused input by the same phase. The passive same-index port intertwines this rotation. Independent thermal lines, empty memories and diagonal bath words are invariant, and filtering and delays commute with constant rail phases. Thus an opposite shift of link phases cancels the source rotation for the full joint output, including reference positions. Take perfect source loading for this exact symmetry test, or phase-covariant loading. The two boundary points ±1 with compensating phases give identical laws. Their mean squared loss averaged over the pair is at least one for any estimate, attained in worst case by zero. This applies to the unmodified disk train with fixed source frame and no coherent probes. In the ideal experiment an independent phase jump between calibration and science restores the ambiguity.

## PP1562B · PROVED · A charged reference in the ideal transfer experiment
Dedicate M=4000 of N=100000 slots to two bath electrons, one balanced coherent superposition on 13 and one on 24, with all other emitter modes empty. Use known phase-zero preparation, passive mixing and perfect charge readout on the collected signal ports. These settings require a stable common convention with the disk source and decoder. The ideal loss through the port is included: each pair survives with probability b in [.889,.891]. Use M/2 slots for each Pauli X,Y setting on both pairs with signs chosen to read the complex off-diagonal, scoring zero on loss. The two even pair measurements are independent because the state is a product on disjoint pairs and so is the port. Let Z_j be the complex sample means for pair j. Then E Z_j=b w_j for the corresponding relative phase w_j and E|Z_j−b w_j|²≤4/M. For Y=Z₁Z₂/b₀², b₀=.890,

    E Y=βw,   β=(b/b₀)²,
    Var Y ≤ (8b²/M+16/M²)/b₀⁴.

The other n=96000 slots implement [1557 B–C](../phase-1557-fixed-charge-flag/FINAL-MEMO.md) on wz. Total nominal supplied electrons are 2M+5n=488000. The projected science estimate S has risk ≤Q=.043055 N/n: the variance scales by N/n, bias is unchanged and the shortage exponent n(p−.58)² still exceeds 32. Project conjugate(Y) S onto the disk. By ideal block independence and |S|≤1 its risk is bounded by

    Q + Var Y + 2√Q |β−1| + |β−1|².

This follows by separating the centered pilot error before bounding the deterministic gain error. No empirical phase division is needed. The smaller receiver may know all phases, intensities and true delays. In the ideal experiment the pilots carry no disk information. Even supplying 100000 science copies gives the 1557 floor .098307 for that comparison.

## PP1562C · CONDITIONAL · Unknown timing in the complete cascade
Under [1561 A–C](../phase-1561-dispersive-link/FINAL-MEMO.md), multiply H(iν/B) by exp(iδν) with |δ|≤q for each rail, leaving the constant phase in the ideal experiment. Compression of the linear term iδν vanishes by the derivative calculation in 1561 B. The quadratic remainder costs at most q²μ₂/2. The mixed term (exp(iδν)−1)(H−1) obeys a weighted Cauchy–Schwarz estimate. Indeed the exponential Taylor expansion through degree three, |D|≥1 and matching through degree two give

    |H(ix)−1| ≤ |c₃| |x|³ + (1+a⁴/24)|x|⁴ ≤ .4|x|³+3|x|⁴.

Use 2|ν|⁵≤20ν⁴+ν⁶/20. Thus increase the 1561 overlap remainder R by at most

    q²μ₂/2 + q[.4μ₄/B³+3(20μ₄+μ₆/20)/(2B⁴)].

All powers here act on the entire aperture synthesis. Taking the maximum over rail blocks preserves the bound. Factoring the fixed phases for comparison requires no inverse in the receiver. Apply the polar and thermal penalties of 1561 C once over all N slots, including pilot-to-science spill. Independence is used only in the ideal comparison.

## PP1562D · NUMERICAL · Decision
[Certificate](experiments/local.txt). The initial coarse bound 7|x|³ failed to separate risks at q=.000005 (penalty about .05422). Retaining the signed cubic difference resolves this. At that q resolved risk ≤.061040 and smaller risk ≥.085643. At q=.000002 the reduction exceeds 45 percent. These are sufficient fractional timing tolerances, not an algorithm for clock acquisition. The proof tolerates arbitrary constant phases but still requires stable pilot preparation and receiver axes. Next test interleaved references under drift and price timing acquisition. Priority and all four gates OPEN.
