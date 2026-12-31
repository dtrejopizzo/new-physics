# CLOSED · Two phase intervals suffice at every temperature

## Record check

[Design](DESIGN.md), [sources](bibliography/), [DSE1](../phase-095-resolved-sea/FINAL-MEMO.md), [DBR1–3](../phase-098-delayed-bath-record/FINAL-MEMO.md), [TDR2](../phase-099-thermal-delay/FINAL-MEMO.md). This reopens 099-1 at the sharp edge. The control generator remains the positive time and band compression. The calculation uses no bath Wick factorization.

## SBC1 · PROVED · A distribution-free discarded bound

Use the unit aperture, a=TW=3/4, g=3 and B as in BWF1. Its trace is a. Its top eigenvalue b exceeds b₀=0.63 by the constant trial of DBR3. Thus it is simple and has a real normalized eigenfunction f. Assume only an independent bath with mean occupation of f equal to 1/2. This holds for any stationary one-body multiplier satisfying F(ν)+F(−ν)=1 by even Fourier intensity, including the centered zero-temperature edge and every centered thermal state. Higher correlations are unrestricted.

The operator dΓ(B) is b n_f plus a commuting positive tail bounded by a−b. Thus the unconditional multiplier D=ω(G) averages phases of angles with negative sign in two intervals [0,g(a−b)] and [gb,ga], each with weight half. The shorter separation between any two opposite-interval points is at least g(2b−a), since ga<π. Pair their conditional laws independently and average the two unit phasors first. Hence

    |D| ≤ cos(g(2b−a)/2) ≤ cos(g(2b₀−a)/2).

This first inequality is sharp under only the stated mean constraint. Mix the configuration filling every tail mode and leaving f empty with its complement in equal proportions. These states exist as limits of occupation assignments on finite mode algebras, and the tail series converges in norm. The example need not describe an equilibrium bath. Without the mean condition the empty vacuum has |D|=1.

## SBC2 · PROVED · One explicit finite-slew counter

Set u=B⁴1/||B⁴1||, taper u by a linear rise and fall of width δ=1/500 at each edge, and normalize to v. This prescription uses four ordinary kernel integrations and a known normalization. It requires no bath tomography or unknown eigenfunction. Put t=a−b₀. The constant trial has squared projection on f at least (b₀−t)/a>16/25 by the spectral decomposition. The projected angle error after four powers, measured as distance between rank-one projections in operator norm, is therefore at most (5/4)(t/b₀)⁴ by bounding the residual norm relative to the top component.

The consecutive norm ratios ||B^j 1||/||B^(j−1) 1|| increase weakly by Cauchy–Schwarz on adjacent powers, starting at least at b₀. The band kernel and derivative bounds of TDR2 give ||u||∞≤a/b₀ and ||u'||∞≤πa²/(2b₀). The taper changes u before normalization by norm at most (a/b₀)sqrt(2δ/3)<0.044. This bounds the sine of its angle to v by distance to the line of v. Hence

    ||n_v−n_f|| ≤ d = (5/4)(t/b₀)⁴ + 0.044 < 0.046.

Indeed the one-body projection difference has two opposite eigenvalues equal in magnitude to the angle sine, so its second quantization has the same norm. The taper derivative has L² norm sqrt(2/δ) and peak 1/δ. The product rule and normalization give ||v'||₂<42 and essential peak |v'|<625. In physical units for T^(−1/2)v(time/T) these become 42/T and 625/T^(3/2). The corners are allowed under this first-derivative cost.

Use a correction angle θ=g b₀ on a click and zero otherwise. First compare perfect counting of f. The corrected generator dΓ(B)−b₀ n_f lies between zero and t. Therefore exp(i gt/2) exp(iθ n_f)G differs from identity by norm at most gt/2. Replacing f by v adds at most 2d to that distance. For a unitary W, 1−Re ω(W)=ω((W−I)*(W−I))/2. With vacuum click efficiency η the actual multiplier h=ω([I+η(exp(iθ)−1)n_v]G) thus satisfies

    |h| ≥ s = 1−(gt/2+2d)²/2−(1−η)(1+2d).

Here |ω(n_v G)|≤d+1/2 by comparison with n_f, which commutes with G. Refinement after arithmetic inspection: the cruder penalty 2(1−η) failed the proposed 59 per million check. The occupation bound above tightens the penalty at identical parameters. For η=0.98 the [exact certificate](checks/) gives s>0.94.

## SBC3 · CONDITIONAL · Continuous calibrated risk against every single-copy signal POVM

Use the CD1 disk on |w|²≤1/72, ideal parity axes, independent stationary shots, a unit standard, fixed coupling and the same bath on both arms. No preprocessing before coupling is allowed on either arm. Keep DBR1's two-axis Z with the single delayed bit. The incident signal needs no wait for the bit. Average m=12000 standard samples into H and n=88000 unknown samples into M. With c=0.82 output zero below |H|=c, otherwise project M/H to the disk.

Let X be the projection of H−h along h. Then E X=0, E X²≤4/m and rejection probability ≤exp(−m(s−c)²/8) by the range-four Hoeffding bound. The function 1/max(c,x)² minus 3x²/c⁴ is concave by its second derivative on each side and downward derivative jump at c. Its tangent at |h| and |H|≥|h|+X bound the expected accepted inverse square (zero on rejection) by 1/s²+12/(mc⁴). Independence and the DBR3 conditional error decomposition give worst mean squared Euclidean risk

    ≤ (4/n)(1/s²+12/(mc⁴)) + (4/(mc²)+exp(−15))/72 < 59 per million.

For the comparator allow any per-copy signal POVM, arbitrary classical history, all 100000 shots on the unknown and exact D. After tracing the spectator the disk is multiplied by D. By CD1 it is a planar qubit times a fixed multiplicity state. Contract the latter into each effect. Relative to the center outcome law, the likelihood is 1+u·w with ||u||≤|D| by positivity on the full output qubit and E_center u=0 by normalization. For continuous outcomes take densities of the finite matrix entries against the center law, with positivity following on a countable dense set of vectors. The Fisher trace is at most

    |D|² E_center[1/(1+u·w)] ≤ |D|²/(1−|D|²/72)

by the chord of the convex reciprocal on the symmetric range and zero mean. This holds at each history. The DBR3 product prior and score bound thus give worst risk above 72 per million by SBC1. The bounds apply to all estimators, including biased ones, on this comparator. Collective quantum memory across copies is excluded.

## Limits and next decision

The comparison adds one bath port to the same disturbed signal. It neither beats an undisturbed source nor tests contextuality. Calibration learns the net complex gain, assuming the mode, efficiency and standard are available. The finite slew is for the normalized capture waveform, not yet for a dynamical tunnel coupling. Next derive an actual causal capture law with simultaneous amplitude, slew and idle leakage costs.
