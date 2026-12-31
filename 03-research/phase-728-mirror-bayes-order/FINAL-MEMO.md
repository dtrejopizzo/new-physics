# CLOSED · Finite-sample mirror order beyond a pulse menu

## Record check

[727-1](../phase-727-continuous-command-comparison/FINAL-MEMO.md) gives a general conditional Fisher comparison. Route 039-113 concerns posterior variance and FDF1 uses a different loss. Searches for multilinear extension and variance ordering did not find a corresponding record in context or research. [Priority limits](bibliography/README.md). The original test conditions on other observations. The pointwise estimator transfer, quantitative minimax step and one-standard correction below emerged during analysis. No claim of novelty.

## MBO1 · PROVED · Pointwise transfer of arbitrary estimators

Take the [LCD1](../phase-720-low-carrier-disk/FINAL-MEMO.md) disk. Compare resonant measurements with carrier mirrors at detuning 10 in reflected coordinates (conjugate the disk). For each of N shots permit any common feasible nonnegative magnitude w on [0,1] of weight q=∫w²≤0.30. The feasible schedule set may impose coupled timing, slew, amplitude, reset and deterministic filter memory constraints. It must admit the same magnitudes on both sides and the carrier change must be available without changing them. Schedules may be randomized independently of the state before observations. Assume independent fresh inputs and conditionally independent Bernoulli records given the schedule and external instrument path. Allow unequal known slopes η_i in [0.9,1] and arbitrary fixed intercepts d_i in [0,0.001] with d_i+η_i≤1. The intercepts need not be known. Source and physical transfer are known. No feedback from observed clicks to settings or instrument path.

Write p_i(z)=a_i+b_i·z for a resonant click, z a real coordinate pair. By [MIR1](../phase-723-mirror-detuning/FINAL-MEMO.md) the reflected click probability is p_i−η_i δ_i where δ_i is the spectral mass of w on [0,10] with unitary angular Fourier convention. With M=∫w and B=||b_i|| the [CCM2](../phase-727-continuous-command-comparison/FINAL-MEMO.md) bounds give

    0≤δ_i≤q/2,    δ_i≥M²/4,    B≤η_i M².

Also B≤η_i q/4 because the two positive-band overlap squares sum to at most q/2 by reality, and their product in modulus is at most half their squared sum. Both click probabilities are at most 0.301. Consequently with V_i=p_i(1−p_i), a reflected click Y_i corrected to Z_i=Y_i+η_i δ_i has mean p_i and variance U_i satisfying

    V_i−U_i = η_i δ_i (1−2p_i+η_i δ_i) ≥ 0.398 η_i δ_i ≥ 0.09 B.

For any disk-valued resonant estimator conditional on the design seed, form its unique multi-affine extension F from the binary cube. Explicitly weight each vertex value by the product of x_i at its ones and 1−x_i at its zeros. Evaluate F(Z) and project onto the closed disk, undoing reflection at output. Additional private randomness can be included in the seed. The corrected inputs can exceed one. Evaluation is algebraic, not a simulation with probability weights.

Before projection both estimators have exactly the same mean F(p) by independence. To see the full risk ordering, expand

    F(x)=Σ_{S⊆{1,…,N}} c_S ∏_{i∈S}(x_i−p_i)

at the true p, only for analysis. Distinct monomials are orthogonal in mean square under either product law because a centered singleton remains. The drop in squared risk before projection is therefore

    Δ(z)=Σ_{S nonempty} ||c_S||² (∏_{i∈S} V_i − ∏_{i∈S} U_i) ≥ 0.

Projection cannot increase loss. This is an exact finite-sample quadratic comparison for any nonlinear estimator. An equivalent one-step proof conditions on all other inputs and uses affinity in the remaining coordinate. The product expansion will also control strictness. Computational evaluation of a general vertex table may be exponential.

## MBO2 · PROVED · Strict order after waveform and estimator optimization

For the same instrument path and seed compare means at z and z' in the disk. Write W_S for the variance product difference in MBO1. It is at least ∏_{i∈S}(V_i−U_i) by expansion of V_i=U_i+(V_i−U_i). Terms with b_i=0 in S vanish from the mean difference. Weighted Cauchy–Schwarz thus yields

    ||F(p(z'))−F(p(z))||²
       ≤ Δ(z) [∏_i (1+4||b_i||/0.09)−1]
       ≤ Δ(z) (5^N−1).

Indeed the squared shift of coordinate i is at most 4||b_i||² and ||b_i||≤0.075. No lower bound on the load or likelihood is required. Average over private seeds using Jensen. For any z take an antipodal pair of unit targets as possible z'. If the resonant rule has worst squared risk R<1, each of the two mean estimates lies within √R of its target. The means are separated by at least 2(1−√R), hence one lies at distance at least 1−√R from the mean at z. This argument is pathwise for a common fixed external nuisance sequence in the worst case, or after averaging a common exogenous law. Therefore for optimized worst risks

    R_mirror ≤ R_res − (1−√R_res)²/(5^N−1)   whenever R_res<1.

Take a sequence approaching the resonant infimum and use continuity. Neither an attained optimal pulse nor an assumed least favorable prior is needed. The bound applies to every finite N but can be extremely small. It does not certify a macroscopic gain.

For example with known response and the full admissible rested control class, R_res<1 for every N≥1 when random schedules are allowed. Select either LCD2 pulse with probability one half on the first shot. Let C be the two-row click slope matrix, invertible by LCD2 and positive readout slope. For selected j use 2 C⁻¹ e_j times the click minus its known center (the scalar difference multiplies the vector). This is unbiased with uniformly bounded second moment K≥1. Scaling by 1/K and projecting gives worst risk at most 1−1/K. Ignore later shots. This verifies strictness for a class including arbitrary independent timing and duration satisfying the common caps. No assertion is made that every degenerate control class identifies both coordinates.

## MBO3 · PROVED · Unknown gain at a separately charged cost

If gain is unknown, give each shifted observation one independent trusted calibration trial through the same readout slope and intercept. Choose empty or occupied with a fair private bit. Set L_i=1 on correct readout and −1 otherwise. Then E L_i=η_i and Var L_i=1−η_i²≤0.19. With Z_i=Y_i+δ_i L_i the means still match and the variance penalty is at most 0.19 δ_i². Since δ_i≤0.15 and η_i≥0.9,

    V_i−Var Z_i ≥ (0.398−0.19·0.15/0.9) η_i δ_i ≥ 0.09 ||b_i||.

The previous transfer and strict inequality thus compare 2N shifted trials against N resonant trials without gain displays, provided the calibration trials do not disturb the scheduled envelopes. This cannot establish an equal 100000-shot comparison with unknown readout for general schedules. At most 50000 resonant shots can be covered by this transfer within that budget.

## MBO4 · NO-GO · Stronger simulation and feedback shortcuts

For a single informative shot with fixed nuisance, a stochastic binary postprocessing mapping p−ηδ to p on a nontrivial parameter interval would have slope one and positive intercept. Slope one forces the identity channel, a contradiction. The quadratic order therefore cannot be read as universal decision dominance. In feedback designs the next envelope depends on the actual earlier outcome. Conditioning on the selected sequence need not preserve independent Bernoulli laws. The proof gives no adaptive ordering beyond earlier restricted menus.

## Next dependency

Seek an adaptive comparison without conditioning on future choices, or lower the calibration overhead without losing the variance order. The matched signal-plane and macro-gain gates remain open.
