# CLOSED · Sharp adaptive reading order under partial monitoring
## Record check
[Screen](bibliography/). Reopen [1680 C](../phase-1680-virtual-cuts/FINAL-MEMO.md). The exact refinement, constants and rare-outcome control were selected during analysis. Priority OPEN.

Retain the balanced two-spin model of [1678](../phase-1678-partial-monitor/FINAL-MEMO.md) and all active slots, predictable rotations and binary partial instruments of [1679](../phase-1679-adaptive-bath/FINAL-MEMO.md). Use n signal slots and proportional independent gain pilots as in 1674. No extra coherent link. Let 0<δ≤1. For necessity take gain one, y=0 and |x|≤.09. Use the block convention of 1680 including terminal readout. All refinements below are local proof devices. Actual controls never see the extra labels.

## TC1681A · PROVED · Exact refinement with contracting first moment
Call a block long at k≥ceil(16/δ) complete triples. Conditional on departing history sampled as in 1680, let E be the joint channel at the evaluation point. By 1680 A its second singular value on traceless Hermitian matrices is at most ε=exp(−δk/2). Dephase the output in an eigenbasis of a leading left singular observable to form F. In Hilbert–Schmidt operator norm E−F has norm ≤ε, also on complex matrices by complexification and unitality. F has 16 rank-at-most-one Kraus matrices B_j by diagonalizing each of the four input effects and preparing the corresponding output basis state.

Use the normalized Choi matrix J of E, namely E applied on one half of a normalized maximally entangled vector projector, and likewise H for F. Then ‖J−H‖_F≤ε by tensoring the Hilbert–Schmidt map with identity. In the two eigenbases with eigenvalues a_i,b_j and overlap matrix U,
    ‖√J−√H‖_F² = Σ |U_ij|²(√a_i−√b_j)² ≤ Σ |U_ij|² |a_i−b_j| ≤ 4‖J−H‖_F
by Cauchy. The matrix of vectorized B_j columns divided by two is √H times a unitary by singular decomposition, extending at zeros. Use the same unitary with √J to obtain Kraus matrices K_j of E. Thus Σ‖K_j−B_j‖_F²≤16ε. This changes no channel.

For normalized pure input ψ with horizontal tangent v (〈ψ,v〉=0), freeze K. Outcome j has probability ‖K_jψ‖². Its normalized horizontal tangent is the projection of K_jv perpendicular to K_jψ divided by ‖K_jψ‖. Its probability-weighted norm is the area ‖K_jψ ∧ K_jv‖. Since B_jψ ∧ B_jv=0, subtract this wedge by changing one factor at a time. Cauchy over j and completeness of both Kraus lists bound the summed area by
    2(Σ‖K_j−B_j‖_F²)^(1/2) ‖v‖ ≤ 8 exp(−δk/4) ‖v‖ ≤ ‖v‖/2.
For any frozen instrument refined to individual Kraus labels the same first moment is at most ‖v‖ by Cauchy without subtraction.

## TC1681B · NO-GO · Squared contraction for an arbitrary close refinement
Take K₁=diag(e,1), K₂=diag(√(1−e²),0), 0<e<1, close to the two basis projections. At ψ=|0〉, v=|1〉, the first branch has probability e² and tangent norm 1/e. The second has zero tangent. The second moment stays one however small e is. This refutes automatic strict squared contraction for such lists, without excluding other refinements.

## TC1681C · PROVED · A bounded tangent injection
For a varying long channel keep the very same nominal K_j. With r=√δ/1000 the analytic bound in 1680 A applies also to J by tensoring the complexified map with identity in Hilbert–Schmidt norm. Each rank-one Choi test has analytic modulus ≤2 on the stated disks. Cauchy and the real Taylor step r√p of 1679 give |p'|≤3√p/r. The symmetric score L of J therefore satisfies tr(JL²)≤16·9/r² by its rank-one spectral measurement. The kernel block of J' vanishes by two-sided positivity, so the score equation holds even at deficient rank.

Take vectorized K'_j=L vec(K_j)/2. The resulting Choi derivative is exactly (LJ+JL)/2=J', and Σ‖K'_j‖_F²=tr(JL²)≤D² with D=12/r. These are valid local instrument derivatives: trace preservation gives Σ(K'_j* K_j+K_j* K'_j)=0. Right-normalize the list K_j+tK'_j by the inverse square root of its summed Gram matrix I+O(t²). The nominal channel and first derivative match, which suffices by the product rule. Zero-probability paths have zero first derivative and may be omitted. The refined labels need not match any physical environmental monitoring.

## TC1681D · PROVED · Uniform converse and attainment
Split the transcript derivative into short-only and long-only parts at fixed x as in 1680. The short-only experiment uses at most M(3 ceil(16/δ)+4) varying signals. The binary mixture argument of 1674 A bounds its Fisher information by this count divided by 1−.09².

In the long-only experiment refine the fixed initial state into a pure ensemble, all instruments to single Kraus labels and long channels by A,C. Retain all labels for the bound. At a history with horizontal tangent v put s=‖v‖. For unnormalized branch vector w_j=K_jψ its derivative is z_j=K_jv+K'_jψ up to an irrelevant common phase. The conditional classical Fisher increment divided by four plus the expected squared outgoing horizontal tangent is at most Σ‖z_j‖²: parallel real components pay for probability derivatives and perpendicular components for the tangent. This is ≤s²+2Ds+D² at a long block and ≤s² for a frozen step. Meanwhile the expected outgoing tangent norm at a long block is ≤s/2+D by A and Cauchy on Σ‖w_j‖‖K'_jψ‖. Frozen steps do not increase that expectation.

Index by successive long occurrences. The unconditional mean incoming s on histories reaching occurrence j (zero on absent branches) is at most 2D by induction starting at zero. Indeed frozen steps up to the next occurrence preserve the upper bound by conditional expectation, stopping on a bounded tree and discarding nonnegative contributions from terminated paths. The departing record deciding block length is sampled before that channel and carries no score. Thus summing squared inequalities and using the classical Fisher chain rule costs at most 5MD² in quarter-information. Discarding labels cannot increase it. These estimates also hold with randomized controls by conditioning on independent seeds.

Both derivative parts have the same nominal transcript measure. The triangle inequality for scores gives full transcript Fisher information O(M/δ), uniformly including vanishing positive δ. The cosine prior of 1674 A then requires Ω(nδ) readings for uniform O(1/n) summed squared risk. Combine the [silent-line floor](../phase-1672-calibrated-register/FINAL-MEMO.md) with [1678 C](../phase-1678-partial-monitor/FINAL-MEMO.md) for the matching echo, including δ=0:
    M = Θ(log n + nδ).
Hence logarithmic order is possible exactly for δ=O(log n/n). This is an order theorem, not a claim about optimal constants. It removes the extra logarithm of 1680 without replacing the actual experiment by a nearby one.

[Controls](experiments/local.txt) check only constants, rare branches and the normalized recurrence. The theorem assumes a balanced rotated spin and trusted ideal controls. Next test whether a continuum bath admits a dimension-independent substitute for the Choi and area estimates, or a coherent sector defeats transfer. All four gates OPEN.
