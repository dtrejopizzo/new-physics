# CLOSED · Delayed phase inference through scalar checkpoints

## Record check

[874](../phase-874-adaptive-charge-instruments/FINAL-MEMO.md) ACIL1 assumes immediate decisions and nondegenerate quantum memory. [870](../phase-870-sequential-reference-cost/FINAL-MEMO.md) distinguishes causal cuts from final decoding. The present result allows unbounded finite multiplicity and arbitrary quantum processing between designated cuts. [Search limits](bibliography/). The average-delay extension and support compression test were added after design. No empirical data.

## DQBC1 · PROVED · A local inequality for information arriving late

Take independent uniform phases and signal inputs of 874. Index cuts by the number of signals already admitted. At selected deterministic checkpoints (including zero and N) the entire surviving state, conditional on the classical history and averaged over past inputs, is supported on at most one dimension per charge within P consecutive charges. A final cut may discard all memory after delivery. All later retained auxiliary and feedback systems count. Fresh ancillary resources are invariant. Between checkpoints allow arbitrary causal covariant instruments, coherent processing, invariant classical records and arbitrary finite quantum multiplicity. Reports must be invariant classical outputs by their designated deadlines.

The support condition applies to the averaged physical state, not merely to a convenient purification. If a positive mixture vanishes on a projection, almost every component vanishes there by positivity. Thus compression into the conditional support loses no physical state under the prior. Choose a basis separately in each occupied charge sector, conditioned only on available classical labels. This intertwines charge rotations. At the far end of a channel its projection onto that support can be completed on unused inputs by replacing the complement with a fixed charge eigenstate, preserving covariance and trace. Define L_c as the expected ACCX1 functional at checkpoint c, homogeneous over history. A terminal empty memory has L_N=0.

Let i be a question arriving after checkpoint a, answered by checkpoint b≥i, and let R_i be its unconditioned prior risk. Then for H=ceil((P−1)/2), λ=1−cos(π/(H+1)), P≥2,

    λ² (1−R_i)_+^4 ≤ 324 (L_a−L_b).

To see this, fix the history at a. The unknown θ_i is still fresh. Integrate the other inputs in (a,b] over their priors. Each becomes charge diagonal independently, even if the implemented dynamics later entangle them. The entire causal network is a single covariant instrument on the entering ladder and signal i, since inserting independent invariant states, composing maps and retaining invariant outputs all preserve covariance. This integration is outside the sum over histories, not a replacement of posterior-conditioned signals by their priors. Include the report and all intervening classical data. Averaging the selected phase at the end gives exactly the state defining L_b. Apply ACIL1 then Jensen over the entering history. In particular L cannot increase across checkpoints. Nothing requires the report at b to be computed separately from other answers.

## DQBC2 · PROVED · Congestion and latency law

For each i choose a checkpoint a_i<i and checkpoint b_i at or after its irrevocable report. Let nonnegative weights w_i have total at most one on each elementary checkpoint gap covered by the intervals (a_i,b_i]. Multiplying DQBC1 and telescoping the nonnegative drops gives

    λ² sum_i w_i (1−R_i)_+^4 ≤ 324 L_0.

Thus a single drop can pay for several decisions, but disjoint intervals cannot all charge the same resource. If every gap is used by at most A intervals choose w_i=1/A. For mean risk at most ρ<1 and L_0≤1 this implies

    H+1 ≥ (N/A)^(1/4) (1−ρ)/3.

For checkpoints after every signal and at most d additional arrivals before each answer, A≤d+1. For fixed blocks of length at most B, group each question with its own block and at most h following blocks to report. Then A≤B(h+1), even with arbitrary coherent workspace inside the blocks. Existence of a uniform risk guarantee implies the same bound by prior averaging. The immediate upper construction of [872](../phase-872-stationary-ladder/FINAL-MEMO.md) remains allowed. Hence for fixed B,h,D,M and fixed tolerance strictly between 1−(C_D C_M)² and one, minimum checkpoint charge capacity is Θ(N^(1/4)). This is a converse for checkpoint capacity, not the total cost of temporary workspace. For full deferral A=N this argument only gives a constant bound.

## DQBC3 · PROVED · Random stopping times with only an average delay budget

Assume checkpoint gaps at most B. Each answer is delivered by N with nonnegative integer delay d_i in additional arrivals, possibly dependent on the data. Write d̄ for the prior expectation of the mean delay. For deterministic integer t≥0 replace reports not yet available by min(i+t,N) with zero at that deadline, continuing the actual controller unchanged. This is a virtual estimator, requiring no decision feedback change. Its mean risk is at most ρ+d̄/(t+1) since the replacement loss is one and the old loss nonnegative. There is no conditioning on early success.

Take a_i the last checkpoint strictly before i and b_i the first at or beyond min(i+t,N). A gap (u,v] is covered only if i≤v and i+t>u, hence by at most B+t intervals. DQBC2 yields

    H+1 ≥ [N/(B+t)]^(1/4) (1−ρ−d̄/(t+1))_+ / 3.

Taking t=ceil(2d̄/(1−ρ)) preserves at least half the original margin. Consequently even data-dependent delays of bounded mean do not change the exponent at bounded checkpoint spacing. Conversely bounded P and fixed positive margin require B+d̄ of order at least N, with constants depending on P and ρ. This is a necessary condition only.

## DQBC4 · NO-GO · Measuring arbitrary multiplicity is not a free reduction

Give the memory charges zero and one, each with an orthogonal two-state internal label. Prepare (|0,A>+|1,B>)/√2 and a fresh signal (|0>+exp(iθ)|1>)/√2. The memory satisfies the support condition although its physical sectors are degenerate. In the total-one sector read the sum and difference of |0,A;1> and |1,B;0> divided by √2. Outcome probabilities are (1±cos θ)/4. The other sectors have total probability one half. Reporting the two conditional posterior means ±1/2 and zero otherwise gives uniform-prior risk 7/8. Reading the internal A/B label first, even keeping its classical result, eliminates the coherence. Every invariant measurement then has phase-independent probabilities and minimum prior risk one. A charge-controlled change of basis would avoid this loss on this input.

This refutes only the shortcut of treating a prescribed multiplicity basis as pre-existing classical data. It does not refute an optimized compression theorem. For genuinely higher-rank conditional supports the output charge blocks of a Kraus map are matrices. The scalar shared-minor estimate of 874 has not been justified there.

## OPEN

Determine the capacity law with persistent higher-rank sectors and no scalar checkpoint constraint. Test architectures with kinetic coherence and fully deferred joint reports. All four gates and priority remain open.
