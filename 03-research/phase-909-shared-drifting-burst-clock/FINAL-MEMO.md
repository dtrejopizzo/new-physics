# CLOSED · A shared reference and invisible clock drift

## Record check

[908](../phase-908-public-phase-routing/FINAL-MEMO.md) VPR2 prices one use. [874](../phase-874-adaptive-charge-instruments/FINAL-MEMO.md) concerns capped memory and [870](../phase-870-sequential-reference-cost/FINAL-MEMO.md) constructs Fourier sum updates. Here separate initial coherence, storage and hidden collective rotations. [Search](bibliography/), [check](checks/drift.py), [receipt](experiments/drift.txt). Schedule, drift and buffer examples selected after design.

## SDRC1 · PROVED · Causal first harmonic law

Use the deterministic unswapped four-rail encoder of [907](../phase-907-burst-phase-broadcast/FINAL-MEMO.md), M splits, keeping exactly one endpoint per available trial. The endpoint schedule is fixed independently of the phases and clock noise and disclosed on arrival. Fresh phases are independent Haar. No pilots, timestamps, kinetic coherence or other asymmetric inputs. A single synchronized K-level consecutive clock is supplied initially. All instruments are charge covariant with invariant classical records and immediate reports. Additional finite integer-charge storage of arbitrary size starts invariant. Before trial i all retained quantum systems jointly undergo a rotation exp(i ξ_i Q_total). Increments have known joint law independent of preparations, endpoint choices and erasures, with arbitrary temporal correlations. Set Φ_i=sum through i of ξ and g_i=|E exp(iΦ_i)|. No exempt phase memory.

Write σ_i(θ) for the selected normalized received state, and h_i for the trace norm of its first Fourier coefficient X_i=∫ exp(−iθ)σ_i(θ)dθ in normalized Haar measure. In this encoding X_i has only positive consecutive raising entries (allow zeros), so h_i is their sum. Set h_i=0 on a miss. Conditional on any fixed availability and endpoint schedule, the simultaneously attainable optimal prior cosine at every trial is

    s_i = h_i cos(π/(K+1)) g_i.

For a converse include the invariant classical history in the memory and average out all previous input phases, not their unknown errors. Each averaged input commutes with charge. Therefore the entire history-resolved memory conditional on a drift path is the no-drift memory rotated by Φ_i: induction commutes earlier rotations through each covariant update on the averaged input. The probabilities of the records themselves are independent of the path. This rules out learning even a persistent hidden offset from these unlabelled trials.

For integer charges let mode q retain only blocks with output minus input charge q. Averaging paths scales the trace norm of mode −1 by g_i. In the no-drift experiment that norm cannot increase under the history-inclusive channel, since the mode commutes with covariant maps and trace norm contracts even for non-Hermitian inputs by dilation and partial trace. Initially it is at most cos(π/(K+1)) by positivity of adjacent entries and the path Rayleigh quotient, unchanged by invariant auxiliaries. Invariance of the report contracts X_i only against mode −1. The angle first moment has operator norm at most one, proving the bound by the trace norm of the tensor product.

For attainment initialize the sine clock. For received energy x and memory level l use the angle Kraus density |l,x〉 ↦ exp(−ixα)|l+x〉 relative to Haar measure. This preserves total charge, and integration gives completeness by Fourier orthogonality. The first reported harmonic is h_i times the adjacent clock sum with the appropriate orientation. In the no-drift experiment averaging over past reports and Haar phases translates the clock by a classical energy increment at each step, preserving that sum exactly. Under drift it acquires the common first characteristic factor. Rotate the classical estimate by its cancelling phase, using either angle if the factor vanishes. No future record is needed. For N trials K+N(M+1) levels suffice before centering. This result is about marginal expected cosines, not independent errors.

## SDRC2 · PROVED · Smaller storage with quantified deficit

Take M=10, K=6, N=100000. Use levels 0 through 17045 and embed the six initial amplitudes at 8520 through 8525. On each arrival subtract from the output index the change in the floor of cumulative expected received charge (under the known endpoint laws). This integer between 0 and 11 goes to a stationary sink. A guard before each transfer requires l in [11,17034]. Abort with uniform reports on failure. The centered independent increments have range length 11 and the cumulative rounding remainder is less than one. If every centered partial sum has magnitude below 8500, all initial adjacent pairs survive. The two-sided exponential stopping bound of [893](../phase-893-causal-clock-harvest/FINAL-MEMO.md) gives

    failure ≤ 2 exp(−2·8500²/(121 N)) < 1/70000.

The guard acts on the positive no-drift adjacent entries by killing edges, so every s_i retains at least fraction 1−1/70000, including after path averaging. This is a sufficient buffer, not the minimum. It uses six initially coherent levels and 17046 accessible levels, not repeated restoration of a six-level memory.

## SDRC3 · PROVED · Same per-step spread, different verdicts

Let ξ_i individually have centered Gaussian law with rms σ=0.00015 radians per attempt. Count every attempt including losses. The phase characteristic function follows by differentiating the Gaussian integral and integrating by parts. For independent increments g_i=exp(−i σ²/2), where i in this real exponent is the trial number. The mean factor is at least 1−(N+1)σ²/4. The VPR2 per-attempt lower bound including availability exceeds 0.480379. Even after the guard penalty the overall mean therefore exceeds 0.48.

For a single random detuning ξ_i=ξ throughout, g_i=exp(−i² σ²/2) with i again the trial number. From trial 10000 onward this is below 1/3 since exp(9/8)>3. Thus the mean factor is below 0.4 (use 9999 early terms). Even replacing each h_i and initial coherence by one cannot reach 0.48. This upper bound extends to any equivariant received family with invariant Haar average and a first coefficient of charge +1, by the same argument and ‖X_i‖₁≤1. It is an ensemble statement for unknown detuning. A calibrated deterministic offset gives g_i=1 after correction.

## OPEN

Labelled pilots break the invariant-average premise. Price their use and bounded memory under slow drift. No claim about independent errors, realistic stability, full-state transmission or priority. All pillars remain open.
