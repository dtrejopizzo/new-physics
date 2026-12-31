# CLOSED · A finite clock beats moving port measurements on an affine code

## Record check

[528-1](../phase-528-one-bit-beat/FINAL-MEMO.md) reopens at 400 times the earlier cap with a redesigned common input. [TSC1](../phase-527-timestamp-slew/FINAL-MEMO.md) predicts a failure of its collision condition here. [520](../phase-520-relative-time-deficit/FINAL-MEMO.md) compares arrival with a more powerful total-energy invariant class. [Search limits](bibliography/). Priority OPEN. Dimensions, timer, jitter and threshold tests selected after design. No comparison across different inputs enters the separation.

## ACC1 · PROVED · Matched input and port ceiling

Keep the two independent rails, reference, offsets, carrier margin and normalized cosine cells of [CEC1](../phase-523-coded-energy-comb/FINAL-MEMO.md). Replace the code on **both** arms of the comparison by d=256 cells on the signal rail centered at c_j=jδ, δ=1/(4d), width w=δ/2, j=0,...,d−1. Use the same superposition coefficients exp(ijθ)/√d. The reference rail is unchanged. The target is an estimate in a half-open arc of radius π/d about θ. Use [TSF1](../phase-526-trigger-slew-frontier/FINAL-MEMO.md) flagged survival and uniform fallback. On survival the port-only class can use the reference independently, any stationary signal isometry, a time-local unitary of speed at most v=1/250, and a fixed port measurement without the signal time. Include phase-independent shared randomness. No coherent delay bank after the moving mixer.

Write B(p)=16p/25+9/(25d). The interval estimate of OBB1 applies with gap kδ−w at index distance k. Also bound each harmonic by one. Uniform-prior averaging gives worst success at most

    B(1/d + (2/d²) Σ_{k=1}^{d−1} (d−k) min(1,2v/(kδ−w))) < 0.145176.

## ACC2 · PROVED · Folding turns the comb into a phase measurement

Use negative Fourier exponent and arrival t relative to launch before any signal delay. If F is the common Fourier envelope, the arrival density is

    |F(t)|² |Σ_j exp(ij(θ−δt))|²/d.

Under the base density |F|², δt modulo 2π is uniform since all nonzero integer harmonics are overlaps with disjoint translates of the cell (w<δ). Thus X=δt modulo 2π has the exact Fejér density relative to uniform measure

    1 + 2 Σ_{k=1}^{d−1} (1−k/d) cos(k(X−θ)).

This holds for any normalized common shape supported in such a cell. No sea correlations or active mixer are needed. The equal spacing makes every pair at separation k contribute the same temporal harmonic. This is precisely the degeneracy excluded by the previous nonuniform code.

Measure the reference arrival u. Allow additive relative timestamp error ε independent of signal arrival, θ and the seed, with rms ≤1/2, possibly correlated with u. The reference derivative bound of WEX2 gives rms(u)<1 including the unknown fixed offset. Use a common delay D=100000 on the signal and compute s=D+t−u+ε. Ignore absolute launch time. First consider the unwindowed angle Y=δ(s−D) modulo 2π.

For a shared uniform integer l from 0 through L−1, L=128, round Y to the nearest point of the grid 2π(n+l/L)/d and report only n in {0,...,d−1}. The decoder uses l to return the corresponding grid angle. For each θ and l exactly one grid center lies in the success arc. As l varies its signed offset from θ runs over L equally spaced points in [−π/d,π/d), with a common displacement from the L subinterval midpoints of magnitude ≤π/(dL).

Integrate the Fejér density over the rounding cell about that center. Each harmonic gains a factor sinc(k/d)=sin(πk/d)/(πk/d), besides the overall 1/d. Averaging its phase factor over the L offsets gives a further real multiplier

    sinc(k/d)/sinc(k/(dL))

by geometric summation, times a phase exp(iα_k) with |α_k|≤π/L. The reference and clock error contribute to the same phase. By the rms triangle inequality and cos z≥1−z²/2,

    E cos(α_k + kδ(u−ε)) ≥ J = 1−(π/L+3/8)²/2 > 0.

This joint bound allows biased offsets. Multiplying separate lower bounds for real parts would generally be invalid. Since the denominator sinc is positive and ≤1, the full unwindowed conditional success is at least

    p = 1/d + (2J/d²) Σ_{k=1}^{d−1} (d−k) sinc²(k/d).

## ACC3 · PROVED · Finite observation and exact bit threshold

Restrict the counter to 0≤s<2D. Use a fixed default symbol outside, with no validity flag. This can be implemented as a relative-time comparison of two classical click records with a timeout. It assumes ideal delay transmission and no overlapping trials. The signal rms is π/w by the weak derivative norm on disjoint cells, uniformly in θ. Removing outside events costs at most ((π/w+3/2)/D)² by the second moment. The [check](checks/clock.py) bounds sinc below using the decreasing degree-six polynomial of CEC2 clipped at zero. The [receipt](experiments/clock.txt) gives

    B(p−((π/w+3/2)/D)²) > 0.384951.

The gap exceeds 0.239775 against ACC1. The timing construction has zero mixer speed. It uses a seven-bit independent shared seed and eight retained timing bits, with rounding bins of duration 2π/(dδ)=8π before folding. The bit count excludes timer internals, trial synchronization and shared randomness.

Conversely at **zero mixer speed**, every time-integrated signal port distribution is independent of θ by disjoint spectral supports and stationarity. This remains true conditional on the independent reference and shared seed. For any such port record and M additional timing symbols the decoder can cover at most M arcs after fixing any independent randomness. Under uniform prior, even perfect symbol selection cannot give conditional mean success above min(1,M/d). Thus seven bits give at most B(1/2)=0.32140625, below 0.327108. Eight bits suffice by the construction. This integer threshold also holds for timing-only messages with no informative signal port. It is not a seven-bit exclusion for all positive-speed mixers.

## OPEN · Scope

This separates timing from port integration on the redesigned family. It does not beat all passive receivers, since the clock itself is passive. It does not compare against independent density measurements that already contain this time fringe. The original harmonic collision-free comb has no such affine identity. Next ask whether the separation persists for phase families with identical time and energy marginals. This distinction is required before interpreting the bit saving as recovery of hidden phase-space structure.
