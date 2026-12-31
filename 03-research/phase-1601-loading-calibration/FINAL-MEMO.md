# CLOSED · Where the joint setting dependence must enter
## Record check
[Coverage](bibliography/). Reopen [1600](../phase-1600-correlated-estimation/FINAL-MEMO.md) with fixed loading wires. Constants and prior are post-design. An initial radius-half prior with 6000 calibration shots gave overlapping bounds. Use a full disk prior and partial pooling with the specified gain interval. No empirical data.

## LC1601A · NO-GO · Common geometry
Retain the stationary, private, single-copy contract of 1600 A, including fresh fair simultaneous complement (local shared coin), no loading flags and dephasing. Delete the joint swap. For identical source geometry and capture law at each setting, even a nonlocal binary loader produces just a mixture of aligned and split words per cell. In a fixed calibrated experiment a shared classical coin can always supply the split pair uniformly. This experiment dominates every such mixture for estimating the four unrelated disks.

Indeed B<A by C below. Preserve the active block and on inactive input prepare the target inactive diagonal plus (p−B)I_active/2, all divided by 1−B. This is a density matrix since the target inactive mass is 1−p. The two-block instrument reproduces the target exactly, including the unchanged coherence. It depends on the known loading law and nuisance, never on the unknown disk. Even for unknown nuisance a constant Bell win fraction in a fixed parity convention can be matched whenever the split probability is constant by sampling it directly. No assertion of universal nuisance-independent dominance. Local swaps depending separately on x and y can likewise be undone locally.

## LC1601B · PROVED · Fixed wires with task-dependent inputs
Take four distinct input families. For xy=0 use the 1600 disk on complementary words 14,23 and for xy=1 on 12,34. Each active diagonal weighs 1/4, the other four pairs 1/8 each, with active coherence z_xy/4 in a fixed ordered basis. Use fixed physical loading wires, no common bit operation after the local measurements. Before any data acquisition specify the source table. The task selector must still address the correct source and the decoder must select its logical basis. No source labels beyond their own bit reach the loaders. This moves joint dependence into the input specification. It does not eliminate it.

A CHSH win now puts the loading outside the active pair. Permuting the second rails maps each cell to 1600 B (absorb any fermionic sign in the known axis). Thus its active probability is (1−w)A+wB and coherence az, a=t²/4. Bell loading attains w=(2+√2)/4 throughout. Every local table has some w≤3/4 by 1600 A. All diagonal one-body means remain t/2+h+d/2. A joint-label classical loader can always force the preferred parity.

## LC1601C · PROVED · Calibrated minimax separation
Use the same occupied continuum capture with η=.98, λ>.99, unknown common t in [L,H]=[.315,.325], d=.98−t/λ and 0≤h≤t(1/λ−1). Thus across each interval [T,T+1]/1000 the empty increment h lies in [0,4]/1000 and loaded h+d in [975−T,983−T]/1000. Assume the full range of t is allowed, fixed phase, independent trials and matched rails. The capture fraction t/(ηλ) is below the previous cap. No control of the actual gain within the interval is presumed.

For each source word J and active output word, bound the factors of its probability separately by choosing t high on occupied outputs and low on empty outputs for an upper bound, reversed for lower. All factors stay nonnegative. For the remaining two common increments apply the nine subset averages of 1600 B separately to these two polynomials. The [rational calculation](checks/local.py) gives A_min>B_max in each bin. Write hi for the Bell upper active mass using w=.85355 rounded down and lo for the local bad-cell lower mass (A_min+3B_min)/4.

Spend 1500 shots each with all four incident packet modes occupied or empty and empty loading dots, preserving the spectator law. These standards require switchable sources and reset. The difference D of pooled rail means has mean t and variance at most (.25+.004)/6000 by independent conditional counts. Clip .6·.32+.4D to [L,H] to obtain u. Its mean square error is bounded by V=.36·.005²+.16·.254/6000. Use 24250 copies per task and the signed-axis estimator of 1600 C divided by u²/4 instead of a. Conditional on u its preprojection mean is (t/u)²z. The conditional variance trace plus squared bias, averaged and using projection contraction, gives

    risk ≤ hi/[24250(L²/4)²] + (2H/L²)² V < .00973.

Grant the local class perfect calibration and 25000 signal trials per task. At any admissible first-bin gain use the full unit disk prior of 1600 C rescaled to R=1, information 24 and mean squared radius 1/4. At radius r the same conditional trace bound is 4a²/p divided by 1−4a²r²/p². Convexity bounds the reciprocal by its endpoint chord in r². Hence with b the upper bin value of a and p≥lo>2b the integrated per-copy trace is at most

    I = (4b²/lo) [1+(b/lo)²/(1−4(b/lo)²)].

Integration by parts as in 1600 C gives worst risk ≥4/(24+25000 I)>.01030 in that bin. This proves a gap for the supremum over common nuisance and disk points under balanced allocation. It does not prove a pointwise gap throughout the interval. The other tasks carry no score for the worst cell. The upper protocol uses exactly 100000 trials including standards, with the same assumed coherent analyzer as before.

## LC1601D · NUMERICAL · Limits
[Output](experiments/local.txt) checks all ten enclosures. This is a trusted task-table result. Neither independent device certification nor all marginal benchmarks are covered. All gates OPEN. Next seek an advantage for a single common source carrying multiple simultaneous coherences where one classical loading cannot minimize all active masses.
