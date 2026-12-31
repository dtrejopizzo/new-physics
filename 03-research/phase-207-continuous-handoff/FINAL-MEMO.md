# CLOSED · Local carryover control on one persistent register

## Record check

[Row stability](../phase-206-overlapping-couplers/FINAL-MEMO.md), [braking](../phase-205-braked-loading/FINAL-MEMO.md), [correlated test](../phase-202-finite-slew-test/FINAL-MEMO.md), [sources](bibliography/). Route 206-1 reopens with a finite, imperfect handoff. Priority OPEN.

## CHO1 · PROVED · A local bound independent of run length

Keep the two loading levels throughout. Each block uses the two BRK2 windows followed by a half-window for transfer. Commands rest at zero outside their own windows, leaving 1.5 ns rest per level. Use the OCP2 positive smooth transfer continuously, including rest. Supply a fresh pair of isolated analyzer levels in an independent gauge-invariant quasifree state each block. The nominal positive-part model has exactly zero port coupling during transfer. There is no incoming field reset.

Swap each loader into its corresponding analyzer level by simultaneous resonant hopping, in matched rotating frames. Use duration τ=0.5 ns and angular amplitude (π/τ) sin²(πt/τ), zero outside, on each bond. The integrated generator is π/2 times the two-level exchange matrix on each disjoint pair, giving an exact swap up to phase. The peak is 2π per ns and slope at most 4π² per ns². Matching requires the isolated partner to share its loader's energy during transfer. After transfer it is detuned independently for analysis. Allow an additional integrable Hermitian one-body control error of integrated operator norm at most 0.003 per block, including swap mismatch. Once released, analyzer levels never couple back. The gate and settings are applied only to released levels.

Regard one block as a four-level passive map on the two actual starting loader rows, two fresh analyzer rows and its incident window. Its nominal map has the same pole parameters and detunings but uses the clamp and ideal swap. OCP1 bounds the terminal map difference by

    d = (3/2) √5 · 0.0028 + 0.003

because two port components differ by at most 0.0028 over 2.5 time units. No state independence is needed for this row estimate. In particular the actual remaining loader rows at the end differ in operator norm by at most d from the fresh analyzer input rows up to known phases: the nominal remaining output depends only on that fresh input. This comparison starts each block with the actual incoming rows, so errors are not accumulated.

More explicitly the incoming row embedding into the global one-body space is an isometry by passivity and the orthogonality of future inputs to past coordinates. Correlation of their occupations does not change this fact. The released rows differ by at most d from nominal release using the actual incoming loader. Replacing this incoming loader by the preceding fresh analyzer pair adds at most ρ d, since the nominal release depends on old levels with diagonal amplitude modulus exp(−action/2)≤ρ=0.023 by BRK2. For the first block use independent initial loader levels. Thus each output row differs from a fresh-input nominal comparison by at most (1+ρ)d, uniformly over block count. This proof concerns row norms, not independence of released records.

## CHO2 · CONDITIONAL · Joint power

Assume external parameter errors independent of all inputs, controls fixed before measurement and no feedback from previous analysis. Operations on released levels can then be postponed mathematically. All released pairs before gates form a joint gauge-invariant quasifree family by passive evolution on the one thermal stream and independent initial registers. Nominal comparison rows involve only the present incident interval and an independent register, so BRK3 bounds their defect probabilities by 0.012028. Apply OCP1's square-root estimate on the full input covariance, including correlations between successive incident windows.

The [check](checks/handoff.py) certifies a per-mode defect below 0.014970. With generating argument 1.6 the union tail at 250 defects per type is bounded by 2[(1+0.6p)^40/1.6]^250 for the certified p. The [receipt](experiments/handoff.txt) propagates this through the FST3 coherent compression inequality. For 10000 trials the false issue and miss bounds remain below 0.000004 and 0.000041 respectively under the TDA3 assumptions, including 0.96 analyzer transmission and 0.01 radian charge-gate error.

Loading and transfer occupy 25 microseconds before extra analysis and reset time. No indefinitely isolated electronic memory, calibrated transfer Hamiltonian, fresh analyzer supply or local random-setting apparatus is demonstrated here. The diagnostic is compatible with a stored near-filled and near-empty reference independent of the sea. Next audit which observations can attribute any advantage to the occupied line itself.
