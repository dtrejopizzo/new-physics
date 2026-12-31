# CLOSED · A six-setting witness for simultaneous visibility loss

## Record check

[592-1](../phase-592-weighted-loop-deficit/FINAL-MEMO.md) reopens by bypassing the positive-effect suprema. [Search limits](bibliography/README.md). Sector dimensions, overlap signs, sampling allocations and tolerances selected after design. An initial single-copy sector threshold (0.01 then 0.05) was discarded because the mean imbalance misses label variation. The first paired arithmetic trial with tangent parameter 0.012 failed the 0.030 budget. All revisions precede data. No priority or experimental claim.

## FFW1 · PROVED · A joint ceiling from record tests

Keep the [SVI2](../phase-591-simultaneous-visibility/FINAL-MEMO.md) repair class. Assume N contains a unital copy of B(C³) ⊕ B(C³), with sector projections P₊,P₋ and multiplicities arbitrary. Indeed matrix units identify each sector with a three-dimensional factor times its first matrix-unit range, using the first column as isometries. Every repair intertwining this algebra acts as identity on the three-dimensional factors and by sector-specific isometries on their multiplicities, by commutation with the units.

For branches i=0,1,2 use unit vectors v_i^s in sector s with all off-diagonal inner products s/2, s=±1. These Gram matrices exist: their eigenvalues are 1+s and twice-degenerate 1−s/2. Let Q_i be the direct sum of their rank-one projections tensored with multiplicity identities. For normalized branch vectors ξ_i define

    p = average_i ‖(I−Q_i)ξ_i‖²,    d = average_i ⟨ξ_i,(P₊−P₋)ξ_i⟩.

For every simultaneous repair the mean absolute fringe over the three unordered pairs is at most

    √(3+d²)/4 + 2√p.

To prove this, project each branch first onto Q_i without renormalizing. The repaired projected vectors have components v_i^s ⊗ a_i^s. Choose three edge phases so the real parts of the phase-adjusted projected overlaps equal their absolute values. On the directed triangle let U be the cyclic shift with these phases. The sector contributions to the mean are the quadratic forms of ±Re U on the stacked multiplicity vectors divided by six, since each overlap carries the factor ±1/2. The eigenvalues of U are the three cube roots of the phase product. If the absolute principal argument of the product is θ in [0,π], the top eigenvalues of ±Re U are cos(θ/3) and cos((π−θ)/3), both positive. Hence the sector weights can be enlarged to the original mean populations (1±d)/2. With t=θ/3−π/6 the resulting upper bound is (√3 cos t−d sin t)/4, at most √(3+d²)/4. Undoing projection costs at most the sum of the two omitted norms per edge by contraction, hence at most 2√p on average. The proof allows arbitrary hidden multiplicities and blank memory.

## FFW2 · PROVED · Continuous sampling without optimal repairs

Let a continuous label have probability law μ with three disjoint groups of mass 1/4 each. Draw one label independently from each conditional law. Let p,d now be the population means from a uniformly chosen group. Let f be the mean signed real interference measured on a uniformly chosen group pair with an individually feasible controlled repair. Each such fringe lower bounds its pair optimum. For a common repair apply the preceding proof with a **single fixed trial angle** only if the optimizing angles agree. In general averaging √(3+d_triangle²) directly would be invalid for the desired upper bound because this function is convex.

Use two independent copies of the same sampled label for record testing. Write h for its Q failure probability and z for its sector mean. Let q=E[2h−h²] and r=E[z²], the probabilities of at least one failure and the mean product of the two sector signs respectively. The two observables commute on each copy. By pointwise Cauchy–Schwarz E[d_triangle²]≤r. By concavity of square root the projected ceiling averages to at most √(3+r)/4.

Sharpen the projection penalty by expanding each edge into good-good, good-bad, bad-good and bad-bad. A bad component at i is orthogonal within each sector to v_i^s times every multiplicity vector. The component of v_j^s perpendicular to v_i^s has norm √3/2. Thus each mixed contribution costs at most √3/2 times the bad norm. The double-bad term costs at most the mean of the two failure probabilities. Averaging gives √3 E√h + E h. With a=0.0083,

    E√h ≤ a+q/(4a·1.95),     E h ≤ q.

For h≤0.05 use √h≤a+h/(4a) and 2h−h²≥1.95h. Above that cutoff use √h≤√20 h and 1/(4a·1.95)>√20.

Thus for the independent μ² objective J of [WLD3](../phase-592-weighted-loop-deficit/FINAL-MEMO.md), with the same definition also for nonfaithful branches,

    J ≥ (6/16) [f−√(3+r)/4−√3(a+q/(4a·1.95))−q]₊.

Indeed the six cross-group rectangles have weight 6/16 and loss elsewhere is nonnegative. This holds for every measurable common repair, even knowing the label. No estimate of an optimal unitary or of a full effect supremum enters.

## FFW3 · CONDITIONAL · Six settings and 100000 preparations

Assume independent repetitions, stable conditional branch vectors, reproducible labels and coherent equal-weight path preparation. Use three record settings indexed by group and three path settings indexed by unordered group pair. Randomize groups or pairs uniformly within each arm. For 15000 independent calibration pairs (30000 preparations) require no Q failures and empirical sign product ≤0.030. For 70000 independent two-path preparations require average signed output ≥0.487, using ±1 balanced interference with the fixed sector sign P₊−P₋ on one path. Require this sign in the record commutant, e.g. central sector projections in N. Otherwise a different certified feasible repair is needed. Require absolute bias bounds 0.00004 for the paired failure probability, 0.002 for the sign product and 0.001 for the fringe mean, including any preparation or measurement mismatch relative to the same model. These are assumptions requiring independent validation.

Except for false certification probability at most

    exp(−15000·0.0005) + exp(−15000·0.033²/2) + exp(−70000·0.014²/2),

passing implies q≤0.00054, r≤0.065 and f≥0.472 by the zero-count bound and the one-sided bounded-mean argument in BPM2. The [rational check](checks/witness.py) certifies J≥0.0015 with error below 0.002. This is unconditional control of erroneous declarations, not a posterior probability.

For a continuous example take uniform labels on the three plateau intervals and connecting gaps of WLD4 with the original uniform law on [0,1]. On plateau i prepare (v_i^+ ⊕ v_i^-)/√2 with N the displayed direct sum. Interpolate by normalized straight segments across gaps, possible since distinct plateau vectors are orthogonal. Here the sector sign gives every cross fringe 1/2, q=r=0, and each pair saturates 1/2 by the sector triangle inequality. Ideal miss probability is bounded by exp(−15000·0.030²/2)+exp(−70000·0.013²/2), below 0.004 by the [receipt](experiments/witness.txt). The exact projected ceiling √3/4 is attainable on these plateaus by giving successive negative-sector amplitudes relative phases 0, 2π/3, 4π/3. The label distribution is continuous but the sampled plateau states are constant. Neither laboratory data nor hardware overhead are included.

## OPEN

Derive an electron scattering realization with independently calibrated sector projectors and stable coherence. The witness alone does not exclude classical preparation faults, certify the algebra, or compare all receiver architectures.
