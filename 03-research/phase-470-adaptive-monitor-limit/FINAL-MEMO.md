# CLOSED · A short-budget obstruction for adaptive balanced scores

## Record check

[469-1](../phase-469-random-field-score/FINAL-MEMO.md) reopens for a necessary sample size. [Search](bibliography/). Priority OPEN. Space sizes and frequencies were selected after the analytic information bound. This concerns a diagnostic run, not the HFO reconstruction budget.

## AML1 · PROVED · Separated spaces sharing one terminal channel

Use HTC1 on a unit early interval, r=1, θ=5, b=.0001, and for example s_v=1/2. Fix the late design, carrier and orientation. Allow unlimited separate calibration of the terminal channel with fresh independent thermal inputs, but on each monitored shot record only the balanced signed difference of FWI1 with one chosen mode supported on the early interval. The controller may choose any complex unit mode, relative phase and randomization from past outcomes. The writer and clean reference start in their one-electron equal superposition on each monitored use.

Use the low real sine space with indices j=1,...,15 and basis √2 sin(jπt). For every unit g its Fourier second moment is ≤(15/2)² by derivative orthogonality. For the probability density |ĝ|² the mean absolute frequency is therefore ≤15/2. Convexity of w(x)=1/(1+exp(x/5)) for x≥0 and reality of g give

    J(g) = E w(|X|)/2 ≥ 1/[2(1+exp(3/2))] > 1/11.

Use the high real space √2 sin(2πnt), n=3000,...,3259. On |x|≤30 each Fourier amplitude is ≤√2 n/[π(n²−x²)]<1/5000 by direct integration. Thus every unit combination has J≤30·260/5000²+1/400 by exp(6)>400. The two intervals differ by more than .08.

Within each space null the at most four real linear thermal cross terms of [HTC1](../phase-466-hidden-thermal-cost/FINAL-MEMO.md). Choose real orthonormal lists of lengths 11 and 256 from the two remaining subspaces. All list elements induce exactly the same terminal channel. These finite subfamilies lower-bound risk on the continuous unknown class. The high-frequency family presupposes freedom to prepare those modes.

## AML2 · PROVED · An adaptive reverse divergence bound

For any early complex test mode m absorb the selected phase into m. With h the actual emitted shape put z=√b Re⟨m,h⟩ up to the fixed sign. The law on +1,−1,0 is determined by the mean z and second moment (1+b|⟨m,h⟩|²)/2. For complex overlap the latter is not generally (1+z²)/2. This law is the mixture of the two real-score laws at parameters ±t, t=√b|⟨m,h⟩|, with weights producing mean z, by the same occupation calculation as FWI1.

The null law Q₀=(1/4,1/4,1/2) has divergence to either endpoint law equal to −log(1−t²) by substitution. By convexity in the second argument the same upper bound applies to the phase mixture. It is ≤b|⟨m,h⟩|²/(1−b). For any list of d orthonormal capture shapes the average squared overlap with emitted shapes is at most

    (1/√d + b/(1−b))²

by Bessel and the triangle inequality in root mean square using HTC1.

Generate a common transcript Q with the same policy, calibration and private randomization but null monitored scores. For a uniform unknown list element chosen once throughout, write P_d for the mixture transcript. Convexity and the likelihood chain rule give

    D(Q‖P_d) ≤ N b/(1−b) · (1/√d + b/(1−b))².

The crucial ordering averages over histories under Q, so the chosen sensing direction is independent of the hidden list index there. Calibration contributes no divergence. Stopping early can be padded with ignored trials.

Total variation to Q is at most the square root of half this divergence. Indeed restrict to an event attaining TV by the log-sum inequality, then use that binary divergence has second derivative at least four in its first probability and zero value and slope at equality. Add the two TV bounds. The [check](checks/) gives TV≤.814443 at N=100000. The [receipt](experiments/limit.txt) prints attempts, TV ceiling and equal-prior average error floor in millionths. Consequently some admissible pulse has probability at least .092778 of estimation error exceeding .04: otherwise thresholding a uniform estimator midway across the gap contradicts the binary mixture testing error (1−TV)/2. Even 120000 attempts cannot guarantee .95 confidence.

## Scope and OPEN

The pair-specific 70000 sufficient count of FWI1 uses prior knowledge absent here. The present converse does not address simultaneous terminal-field measurements, both detector bits instead of their difference, coherent cross-shot storage, narrower pulse families or many-mode spectral readout. It does not give a lower bound on the number of electrons for the separate qutrit reconstruction experiment.
