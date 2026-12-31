# CLOSED · Harvest once, report immediately

## Record check

[892](../phase-892-shared-clock-correlation/FINAL-MEMO.md) defers joint readout. [879](../phase-879-kinetic-reference-activation/FINAL-MEMO.md) extracts tokens. [870](../phase-870-sequential-reference-cost/FINAL-MEMO.md) transfers charges. Here combine a finite loading register and a bounded walk with explicit costs for [890](../phase-890-positive-band-emission/FINAL-MEMO.md). [Search](bibliography/), [check](checks/walk.py), [receipt](experiments/walk.txt). Budget parameters selected after design.

## CCH1 · PROVED · A discrete token without recording a continuous energy

Use SCKC1 including known common origin and independent uniform phases. Only the current output and a finite memory can interact. Allow arbitrary energy-covariant instruments with discarded environments, stationary energy supplies and classical flags, no supplied coherence. Work in the free interaction picture with known delays. On arrival ignore the rail, leaving the normalized pure kinetic amplitude g of SCKC1 after a known energy-diagonal phase correction. Set a=1/8. Partition detuning into half-open cells of length a. Choose either parity uniformly and pair each cell of that parity with its right neighbor. Within each pair attenuate both amplitudes to their pointwise minimum at matching offsets. The filter is energy diagonal, using zero for missing input. On success the lower and upper components factor as a common residual times (|0〉+|1〉)/√2 of gap a. Indeed map energies x and x+a to residual x and token labels 0 and 1 respectively for lower x. This is an energy-preserving isometry on each pair including the common carrier. Discard the residual. No continuous record persists.

Averaging over parity, conditional success is ∫ min(g²(x),g²(x+a)) dx since each edge appears once and balancing doubles its lower mass. This is one minus TV, at least 1−‖g−g(·+a)‖₂. Sharpen SCKC1's derivative estimate: for centered h,

    ‖h′‖²=0.9 (16π²/3−40).

Indeed expand sin⁴(s/8)=(3−4cos(s/4)+cos(s/2))/8. The centered second moment integral for cos(ks/4) on [0,8π] divided by interval length is 32/k² for positive integer k by two integrations by parts. The constant term gives (8π)²/12 before weighting. Thus the squared translation cost is at most [0.9(16π²/3−40)a²+2a·10^−8]/0.899 < 0.45², including cut edges. With emission and erasure, per-attempt success exceeds 0.39.

Spend 6000 attempts reporting independent uniform angles. Stop loading at n=2000 successes. Shortage probability is below 0.001: couple to 6000 independent Bernoulli trials and use exp(−2·340²/6000). For clarity, a centered variable in a range of length d has log moment generating function bounded by t²d²/8 since its second derivative is a tilted variance at most d²/4 and value and derivative vanish at zero. Multiply and optimize the exponential tail. On shortage report uniformly thereafter.

## CCH2 · PROVED · Memory compression

Keep the coherent square roots of Bin(k,1/2) masses on steps of a after k successes. On receiving a token the two amplitudes at each fixed total charge form a known vector. Rotate its normalized direction into one memory level of that charge with the token emptied, extending by an orthogonal complement. Pascal addition gives the claimed next amplitudes. This consumes at most 2001 fine levels between trials. Measure charge index modulo eight and subtract the residue, leaving a unit-step ladder of indices 0 through 250. Fixed energy shifts conditioned on classical labels use stationary reservoirs. The mean sum of nearest off-diagonal entries after this measurement equals the eight-step overlap of the original square-root masses.

For binomial probabilities p_k extended by zero, the one-step overlap deficit is half the squared root-vector difference. It is at most half the sum of (p_k−p_{k−1})²/(p_k+p_{k−1}), omitting zero denominators. The ratio of difference to sum is (n+1−2k)/(n+1), and half the sum weights are Bin(n+1,1/2), giving 1/(n+1). Telescoping eight unit translations in ℓ² bounds the eight-step deficit by 64/(n+1). Thus the mean coherence is at least 1−64/2001.

## CCH3 · PROVED · Stopped readout

Embed the coarse indices at 2200 through 2450 of a ladder 0 through 4650 using a stationary energy supply. A direct sum of the two registers suffices (6652 quantum levels, plus classical counters, current input and transient apparatus). On each of the remaining 94000 attempts report uniformly on erasure. On availability discard kinetic energy and use the uniform four-rail state. First test memory membership in [2,4648]. On failure stop permanently with uniform reports. Otherwise apply the angle Kraus density relative to Haar measure

    |l,j〉 ↦ exp(−ijφ) |l+j−d〉,

with d alternating 1,2 on available uses. The image stays inside the ladder. Haar integration enforces j equality and then l equality, hence normalization. Each operator transfers a fixed charge d to a sink and gives an invariant classical report φ. Direct integration against cos(φ−θ) gives 3/4 times the real sum of adjacent memory entries after the guard, using unnormalized live states. Independent Haar input averaging followed by forgetting φ maps the memory to an equal mixture of the four shifts j−d. Reports need no future data.

Adjacent entries start nonnegative and are translated or killed by guards. Hence each initial edge contributes its weight times the survival probability of both endpoints under the same classical walk. The deterministic accumulated mean displacement is 0 or 1/2. If every centered partial sum has modulus below 2197, both endpoints pass every guard. For at most 94000 available steps the failure probability is bounded by

    2 exp(−2·2197²/(9·94000)) < 0.001.

Indeed the centered increments have range three. Exponentiate the centered sum with compensation 9t²/8 per step to obtain a nonnegative supermartingale by CCH1. Stop at first crossing or the horizon, apply the expectation bound and optimize t for each sign. Conditioning on the erasure schedule is harmless. This is an edge-weight estimate, not a claim that measuring the hidden walk preserves coherence.

Thus the overall expected cosine exceeds

    0.94 · 0.999 · (1−64/2001) · 0.999 · 0.8 · 0.899 · 0.75 > 0.48.

No external coherent ladder is supplied. The cost includes a large stationary energy buffer, exact spectral routing and a stable phase convention. [892](../phase-892-shared-clock-correlation/FINAL-MEMO.md) SCKC2 still forces correlated sine errors. Uniform independent dephasing of each harvested token before compression would instead make the ladder diagonal and the specified rail readout score zero.

## OPEN

Bound tolerable dephasing and implement the filter with finite resolution and response time. This is causal in trial order, not a local time-domain scattering construction. No optimal memory size, hardware advantage or priority claim. All gates OPEN.
