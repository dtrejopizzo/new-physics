# CLOSED · Global existence, timing and a quadratic mesh certificate

## Record check

[353-1](../phase-353-triangle-reward/FINAL-MEMO.md) reopens without fixing a partition. [Search](bibliography/). Priority OPEN. Keep the twelve supported settings and 256 local tables of [DRL1](../phase-351-decision-leakage/FINAL-MEMO.md), the open-loop Gaussian experiment and normalized parameters of [CWN1](../phase-350-commitment-window/FINAL-MEMO.md). All maxima concern one exposure with history-independent fresh draw conditional on the past. We do not require the maximizing starting state to recur over a run.

## GCO1 · PROVED · Attainment without a signal-space truncation

Let W(D) be the supremum of expected reward over all admissible command laws, common initial states, allowed first pole and decision rules at duration D. Use P=.09, S=.16, a=.04 and b=1/3. Let K be the zero-state cascade with these two time constants. For each of the twelve settings z choose a command u_z on [0,D] within ±P and Lipschitz constant S, with a common freely chosen value at zero. Write h_z=K(u_z−u_1). Form the 11 by 11 Gram matrix G of h₂,…,h₁₂ and take v₂,…,v₁₂ as the columns of its positive square root, v₁=0. Let c_zj be the reward (0, .011 or .018) for table j and μ_z the setting probability. Then

    W(D) = max_u E_X max_j Σ_z μ_z c_zj exp(v_z·X − ||v_z||²/2),

where X is standard Gaussian in eleven real dimensions. In particular eleven code-dependent linear measurements suffice. The command optimization is still infinite dimensional.

To eliminate any slower pole α≥a use the filter H_α solving αy′+y=u initialized at u(0). Replace u by (a/α)u+(1−a/α)H_α u. This remains in the envelope since H_α averages the command extended constantly to negative times. The fast pole initialized at u(0) now produces H_α u by substitution. Actual inherited states add only setting-independent translations, which do not affect optimal reward. The same argument applies to either stage and commutes for constant prehistory. Encoder randomness cannot improve the maximum since sampling a command for every setting before the fresh draw and revealing the random seed can only help. Conditional on it there is a deterministic code. All deterministic codes are feasible in a single exposure starting at their common value.

After subtracting the first response, orthogonal noise outside the span is independent and uninformative. The Gram isometry realizes that span in eleven dimensions even at rank loss. The exponential is its Gaussian likelihood ratio. Choosing a maximizing table at each observation (first index on ties) and a truthful central reply achieves the displayed formula. Joint equicontinuity, boundedness and closed constraints give compactness by Arzelà–Ascoli. The value of a fixed code varies by at most .018 times the weighted sum of the TV distances between corresponding output shifts, by applying any common decoder then taking maxima. The filter contracts sup norm and the TV between shifts distance d apart is 2Φ(d/2)−1≤d/√(2π). Thus the value is continuous on the compact set, proving attainment independently of matrix rank.

## GCO2 · PROVED · A unique unrestricted crossing

W is continuous and strictly increasing on positive durations. To see continuity restrict a longer code to its prefix. Replacing the remaining outputs by pure noise costs at most .018 P √(duration difference)/√(2π) by the same TV estimate after choosing constant initial states. Conversely one can extend commands constantly and ignore the extra data. This also gives continuity at zero with value 174/16000.

For strictness stretch any maximizing code by factor c>1. The stretched outputs can be reproduced exactly by the fixed poles: the slowed commands would produce them under poles ca,cb and the two compensators from GCO1 restore the prescribed poles without increasing slope or peak. Under unitary time rescaling this multiplies mean vectors by √c. Adding independent standard normal noise after attenuation by 1/√c simulates the shorter experiment. If equality of decision values held, the shorter optimal decoder applied after this randomization would also be optimal for the longer code. Every table used on a positive-measure set would then have to be optimal at almost every longer observation, because the added noise has everywhere positive density. Such a constant table cannot exceed 174/16000 on average. The [line construction](../phase-352-multiple-waveforms/FINAL-MEMO.md) strictly exceeds that for every D>0. This proves strict increase.

Consequently there is exactly one D* with W(D*)=.01161, and 2.67<D*<4 by DRL3 and TRW3. This is a threshold for the one-step factor mean, not for the final false rejection probability. Its numerical location remains open.

## GCO3 · PROVED · Quadratic approximation by admissible polygonal drives

Set h=D/m. First keep the two endpoint values and replace each interior knot value by the command average over the centered cell of width h. Linearly interpolate to obtain w. The rails hold by convexity. Adjacent averages differ by at most Sh by translating cells, and endpoint-to-neighbor distances obey the same bound by averaging distance to the endpoint.

For H(t)=∫₀ᵗ (w−u), one has ||H||∞≤5Sh²/8. At any cell boundary (j+1/2)h, j=0,…,m−1, the interpolant integral equals the initial half-cell constant area plus the full interior cell areas through knot j, plus h(w_{j+1}−w_j)/8. This follows by integrating each linear piece. The initial constant error is at most Sh²/8 and the correction at most Sh²/8. Every time lies within h/2 of such a boundary. Linear interpolation of true samples errs by at most Sh/2 by averaging the two endpoint distances with linear weights, and averaging knots costs at most Sh/4. Integrating that error over h/2 proves the bound. Applying the last pole to w−u gives (H−H_b H)/b by integration by parts with zero initial state. The first zero-state pole commutes and contracts sup norm. Thus the output shift error is at most 6√D·5Sh²/8.

For rational D choose m with 2P/(Sh) integral. Round each knot onto the rail grid of step δ=Sh by rounding its grid coordinate down after adding the **same** uniform number in [0,1) to every knot and setting. This preserves initial equality and the one-step grid slope constraint exactly. Every knot error has mean zero and second moment at most δ²/4, hence the same holds at interpolated times and through both positive averaging kernels. The output perturbation e satisfies E||e||²≤Dδ²/4.

TV between the original interpolant observation and the mixture of rounded shifts is at most E||e||²/(2√2). Indeed all rounded differences for this setting lie in a finite span. Taylor expand the translated normal density along e. The linear term vanishes on averaging. At each point along the translation path the second derivative has integrated absolute value ||e||² E|Z²−1|≤√2 ||e||² for scalar standard normal Z. Integrate the remainder with weight 1−t and divide by two for TV. Applying the interpolant decoder to the mixture gives an average score, so at least one deterministic rounded code attains it or better.

Writing W_m for the best admissible grid value, we obtain

    0 ≤ W−W_m ≤ .018 [6√D·5Sh²/(8√(2π)) + Dδ²/(8√2)].

This is an explicit uniform error at every rank. At D=4, m=160 the [check](checks/grid.py) and [receipt](experiments/grid.txt) certify error below .000005504 and existence of a 46-level grid code exceeding .01161159 using TRW3. This is an existence transfer, not an exhaustive numerical maximization.

## OPEN

Exploit symmetry or rigorous relaxations of the Gram objective to locate D* more closely. The grid bound alone leaves an exponential search over knot paths.
