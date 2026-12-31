# CLOSED · An unknown pair phase at 80 percent detector efficiency

## Record check

[1015](../phase-1015-loss-record-frontier/FINAL-MEMO.md) route 1015-2 reopens with biased local outcomes. [092](../phase-092-local-record-test/FINAL-MEMO.md) LR1–3 used a known relative phase and net efficiency 0.8. Its [source record](../phase-092-local-record-test/bibliography/) identifies the Clauser–Horne/Eberhard and martingale precedents. Here the continuous phase is unknown, overlap loss is charged separately and the alignment error enters both tests. [Design](DESIGN.md), [search](bibliography/), [code](checks/phase.py), [receipt](experiments/phase.txt). A preliminary numerical search informed the state, rays, betting fraction and budget. Only rational verification enters the guarantees. No novelty clearance or laboratory data.

## UPL1 · PROVED · Invisible phase and pilot

Keep the four positive-band modes and duration-300 common capture of [1014](../phase-1014-continuous-pair-witness/FINAL-MEMO.md) CPW1. With left modes (1,4) and right (2,3) use the ordered two-electron state

    (|00〉 − r exp(iφ)|11〉)/√(1+r²),    r=0.38,    φ arbitrary modulo 2π.

The two strings differ in both occupied orbitals. Every one-body matrix element between them vanishes, so every individual passive occupation probability is independent of φ in every basis. The family differs from CPW2 in both Schmidt weights and encoded coordinate. A pair transfer between the two determinants for angle arctan r followed by a relative phase prepares the ideal model. No material interaction or preparation fidelity is inferred. Keep one stable phase across 100000 fresh pairs. Uniform per-mode independent capture κ=0.98 and detector efficiency η=0.8 give net q=0.784. Include all records.

Write C=2r/(1+r²), V=q²C. Use 8500 trials each of −XX and −XY, with Pauli number differences and zeros on absence. The means are V(cos φ,sin φ) by the off-diagonal matrix elements of X and Y. Allow conditional bias ≤0.001 per coordinate. Normalize the sample vector to a unit vector (arbitrary fallback at zero) with angle φ̂. Expected chord error is below 0.083 since each martingale mean has RMS ≤1/√8500, and normalization costs at most 2/V times the vector error. This is a circular loss, not a bound on unwrapped phase.

With probability at least 1−4/11000, both sample fluctuations about the predictable means are ≤0.047 by Hoeffding on [−1,1]. Then the vector error is ≤√2·0.048<V. The measured direction is acute relative to truth, and projecting the true vector onto the measured ray yields cos(φ−φ̂)≥0.985. Apply the correction exp(−iφ̂) to the right logical 1 mode in all subsequent analyzers. Under either null this is a fixed local rotation conditional on history.

## UPL2 · PROVED · A Gaussian test with an occupation penalty

For 2600 fresh pairs choose uniformly between ZZ and −XX after correction, independently of the incident state. Record the signed product of the two local number differences and subtract 1/2 whenever the total detected particle number is even. Keep every absence. The score is in [−1.5,0.5] because a nonzero product requires exactly two total clicks.

Under any conditional convex mixture of parity-invariant fermionic Gaussian states at the four analyzer inputs the mean is ≤0. This assumes trusted passive rotations and counts, with setting-independent equal loss that can be absorbed into the state by vacuum dilation. Before the penalty the average observable (ZZ−XX)/2 vanishes outside joint singles and is the difference of the projectors onto the positive and negative Bell eigenvectors there. The positive Bell fidelity is ≤(p₂+2√(p₀p₄))/2 by [091](../phase-091-paired-mixture-witness/FINAL-MEMO.md) GW1, hence at most half the even probability. The argument permits pairing and fluctuating number.

On the good pilot event the target mean is at least

    [V·0.985−(1−q)²]/2 − 0.001 > 0.17.

Indeed the unpenalized product has mean q²(1+C cos(φ−φ̂))/2, and the even probability is q²+(1−q)². Allow 0.001 conditional error for the complete score. Reject above 0.085. Both null error and conditional miss are below 1/11000 by the range-two Hoeffding bound.

## UPL3 · PROVED · Local test with every missed event

On the remaining 80400 fresh pairs choose independent local settings 1,2 with probabilities 0.6,0.4 on each side after capture. A local yes means exactly one detected electron in the ray (x|0〉+|1〉)/√(1+x²) and none in its orthogonal output. Use x=a=−0.11 for 1 and x=b=0.55 for 2. All other outcomes are no. For 11,12,21,22 score respectively yes–yes, yes–no, no–yes, yes–yes, with signs +,−,−,−. Divide a scored sign by its setting probability π (0.36,0.24,0.24,0.16); assign zero otherwise. Write S for this random score.

For any common hidden variable with local responses and arbitrary local losses, conditional on the past but independent of fresh choices, E S≤0. A deterministic 11 success forces at least one negative event in the other three assignments, and stochastic tables are mixtures. Thus the product of 1+λ S, λ=0.014, is a nonnegative supermartingale starting at one. Reject if the terminal product reaches or exceeds 50. The false alarm is at most 1/50 even with memory.

At residual phase cosine c the ideal joint yes probability and single yes probability are

    J(x,y,c)=q²[(xy)²+r²−2rxy c]/[(1+x²)(1+y²)(1+r²)],
    M(x)=q(x²+r²)/[(1+x²)(1+r²)].

Project the two amplitudes and account for independent survival. Allow conditional error d=0.0001 in each complete scored event probability given its setting. On the good pilot event use lower p=J(a,a,1)−d and upper s=M(a)−J(a,b,0.985)+d for each cross event and w=J(b,b,0.985)+d for 22. These directions follow from the sign of xy. Averaging the reciprocal of each betting factor gives conditional mean at most 1−h with

    h=λ[p/(1+λ/0.36)−2s/(1−λ/0.24)−w/(1−λ/0.16)].

Iteration and Markov bound conditional miss by 50 exp(−80400 h)<50/2400. No Gaussian approximation or event selection is used.

## UPL4 · PROVED · Joint verdict and limits

Require both rejections. If either null holds for its test under the stated controls, false joint rejection is at most 0.02. Under the alternative the total miss probability is below 5/11000+50/2400<0.022. The same schedule supplies the continuous estimate. All bounds count pairs, not electrons. The earlier simulation for unbiased signs cannot apply because the reduced states now have unequal eigenvalues. The local test excludes local response mixtures under independent choices, not centralized simulation, and the Gaussian test requires trusted analyzers. Stability of the preparation across stages is essential to interpreting both tests together.

The assumed 0.0001 event tolerance is particularly stringent. The present construction does not derive this from electronics or show that the chosen finite control can be built. Next bound correlated phase drift and differential losses that the test tolerates. Priority, physical realization and a matched experimental advantage remain open.
