# CLOSED · Predictable phase errors on a tapered measurement tree

## Record check

[582-1](../phase-582-differential-area/FINAL-MEMO.md) reopens for feedback. [Search limits](bibliography/README.md). Numerical radii and the pathwise extension were selected after design. No priority claim.

## ATA1 · PROVED · A variation bound for arbitrary predictable controls

Index the n bits in measurement order from most to least significant, k=1,…,n. Let t be a normalized complex amplitude array on N=2^n strings, extended by zero, with V=N‖t(·+1)−t‖₂. Allow initial product phases on individual bits separately from t. At each stage apply a two-by-two measurement unitary chosen by past outcomes, writing its output bit into an immutable record. Immediately before it insert exp(iλ q_k Z_k), where Z has entries ±1 and q_k is a real function of earlier recorded bits, |q_k|≤1. No later operation mixes earlier outcomes. Let y(λ) denote the entire coherent output. Then

    ‖y'(λ)‖² ≤ n + 2 Σ_{k=2}^n (k−1) min(1, √2 V / 2^k).

Indeed the product rule gives one vector per insertion of norm at most one. For j<k cancel the common tail in their inner product through the kth measurement and rotation, using commutation with q_k Z_k. All remaining operations except Z_k act on the first k−1 bits only. Thus up to product phases, which cancel on the kth and later bits, the inner product has form ⟨t,(D⊗Z_k⊗I)t⟩ with ‖D‖≤1. Write a,b for the slices at kth bit zero and one with the other indices aligned. Its modulus is at most

    (‖a‖+‖b‖) ‖a−b‖ ≤ √2 (N/2^k) ‖t(·+1)−t‖₂.

This follows by subtracting the two quadratic forms, then bounding the restricted shift difference by the full translated difference and telescoping unit shifts. Summing proves the claim. Integration gives a finite perturbation bound for every real λ. In particular, uniformly bounded V gives squared slope ≤n+4√2 V by summing the geometric series. For flat amplitudes the slices agree exactly and unit coefficients give squared slope n.

The smoothness hypothesis matters. For the equal superposition of the all-zero and all-one strings, unit coefficients and fixed local Hadamards, the two branches acquire phases ±nλ. The squared slope is n². Even the probability of odd output parity is sin²(nλ), by adding the two Fourier signs. Thus a uniform square-root slope for arbitrary entangled pointers fails.

## ATA2 · PROVED · The eightfold pointer and pathwise clocks

Use the [SSA2](../phase-566-streaming-spectral-audit/FINAL-MEMO.md) taper before its product energy phases. The full-register description applies also to adaptive residuals: fixing a transcript fixes every row and phase along it, so contraction of the sequential preparation gives exactly the same sum over bit strings. Let C_j denote the coefficient at degree 8(m−1)+j of (1+…+z^(m−1))^16, m=2^55. Reflection of the eightfold coefficients gives V²=2N²(C_0−C_1)/C_0 by expanding the squared difference including endpoints. The [integer check](checks/tree.py) gives V<7 and the weighted sum in ATA1 below 8.

At each node let d_k be actual minus nominal integrated area, determined before the present bit outcome. First suppose a common |c|≤10⁻⁷ gives |d_k−cA_k|≤h everywhere, A_k=2π·2^(58−k)/B. At fixed energy u center the extra phase on each bit by extracting a scalar phase depending on the prefix. These scalars commute with all subsequent gates and act diagonally on the final transcript. They preserve every full-time bin probability. Apply ATA1 with λ=uh/2 and signed normalized residuals. The selected amplitude norm increases by at most √74 |u|h/2 < 4.31 |u|h for nonzero uh, with zero cost at zero.

Alternatively assume only that **every** complete branch admits its own DAR1 fit at radius h. Clip d_1/A_1 to the clock interval to obtain a single reference c. Its distance to each branch clock is ≤h/A_1 by nonexpansive projection. The root residual is ≤h and every later residual ≤h(1+2^(1−k)). Clip the residuals to ±h and compare the centered trees by telescoping the excess rotations, at cost ≤|u|h/2 since the excess geometric weights sum to less than one. Thus 4.81 replaces 4.31. This construction avoids treating a clock chosen after measurement as a fixed reference in the ideal tail proof.

## ATA3 · CONDITIONAL · Decision budgets

For a common fit take h=10⁻⁷, and for branchwise fits h=9·10⁻⁸, in graph time. Replace 9h in DAR2 by the respective coefficient times h. All other aligned gate errors telescope against the same controlled tree on every history before centering. The endpoint argument of DAR2 with a=0.000134 gives outside pass below 0.012 on the guarded intermediate range. Above it use absorption as before. For clean finite-time power retain the uncentered phases and telescope with total residual ≤59h. The [receipt](experiments/tree.txt) checks both budgets, including clean amplitude below 0.000372 before subsequent TPC allowances.

Require all DSR2 and TPC3 assumptions, including synchronized offset tracking, padded common elapsed times, immutable classical records, and uniform propagation and integrated discrepancy budgets for the controlled schedule. Conditional waveforms must be diagonal on the stored prefix with bounded generators as in the comparison, with the time integral of the maximum discrepancy coefficient across branches within budget. The same spatial estimates then apply to the dilated product. Independent classical seeds may be fixed before analysis and averaged afterward. No energy-dependent controller, selective erasure or unmodeled memory coupling is included.

## OPEN

Branchwise fitting needs a guarantee over unobserved histories. Can one replace it by an observable in-shot calibration or a probability-weighted certificate including the cost of the monitor? Keep the near-zero clean alarm budget explicit.
