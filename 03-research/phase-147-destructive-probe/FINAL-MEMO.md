# CLOSED · A destructive pilot with no supplied pure electron

## Record check

[Passive code](../phase-146-passive-rail-code/FINAL-MEMO.md), [concealed decisions](../phase-142-predictable-memory/FINAL-MEMO.md), [finite comparator](../phase-138-finite-memory-gap/FINAL-MEMO.md), [source](bibliography/), [check](checks/). Route 146-1 reopens with explicit calibration. Priority OPEN.

## TAP1 · PROVED · What the reset buys

The first local input alone is uniform within each charge sector. Any passive unitary on those four modes leaves it unchanged. Consequently a local pilot with only passive rotations before and after the random phase, followed by destructive counts, cannot identify that phase law. This obstruction excludes preliminary taps, additional paths and use of second-copy correlations.

On a pilot absorb and count one of the four first inputs before encoding, leaving a reusable empty orbital. Mix another input with that vacuum on a balanced splitter spanning the noisy orbital and one stable path. Undo it after storage. Count K=1 if the initially empty output clicks, zero otherwise. Given occupancy of the unabsorbed input the click probability is (1−g_i)/2 by squaring the dark-port amplitude (1−exp(iθ))/2. Averaging without conditioning on the tap gives m(1−g_i)/2, where m is the common marginal occupation in [0.495,0.505] by TCF1 at λ≥0.99. Count the two unused inputs and all four second inputs as well. The tap plus the eight final counts preserve the original pair charge distribution: each branch with a tap removes exactly its recorded number and subsequent operations conserve charge. A physical drain and a reusable vacuum are resources. Neither is provided by a closed four-mode unitary.

## TAP2 · CONDITIONAL · Finite passive separation

Use 50000 fresh pairs, fixed order, common rail twirl within each pair, stationary matched source channel, ideal collection as in [UFD2](../phase-132-unflagged-disk/FINAL-MEMO.md), exact counters and passive gates. Before the fresh choice and input, a controller may choose a single-orbital phase distribution using the past, with pathwise mean of g_i at least 0.90. It must act identically on pilot and data inputs and cannot inspect current controls or occupations. This is an exogenous phase channel conditional on history. Other stored modes are coherent. The physical carrier has four orbitals, not the compressed logical memory of SQM2.

Privately choose a pilot with probability p=0.07. Set K_i=0 on data. For analysis write L_i=K_i/(pm). On data use PRC2 with a uniform random quadrature j and V_i=12 Z e_j/(1−p) for its destructive sign. Set V_i=0 on pilots. The conditional means are D²h(1+g_i)/2 and (1−g_i)/2 for V_i and L_i respectively, with D=λ². The off-two probability per copy is at most 0.02 by the four flip sum. Thus R≤1/6+0.02² by PRI2. The centered average of V_i+D² h L_i has mean squared norm bounded by

    [144R/(1−p)+0.05/(p·0.495)]/50000 < 0.0235²

by disjoint scores, conditional second moments and martingale orthogonality. Its center is exactly D² h.

Estimate m by average total charge divided by eight clipped to its allowed interval, giving M. Put G=1−Σ K_i/(50000 p M). Return zero for G<0.915. This requires more than 11781/80 clicks against predictable mean sum at most 707/8. The PDM2 exponential argument with base 8/5 gives probability below exp(−14)<2^(−20), since log(8/5)≥6/13 by the midpoint tangent inequality and exp(1)>2.7.

On success the difference between G and 1−average L_i is bounded by 0.085 |M−m|/0.495. The conditional total charge law is constant and its variance is at most 0.04 by summing conditional Bernoulli flip variances for two copies with fixed initial weights. Thus this normalization error on success has root mean square below 0.00002. Use all pair totals for the PDM2 transmission estimate B with root error below 0.0016 for B². Project average V_i divided by GB² onto the disk. The same triangle bound gives worst squared risk below

    (0.02512/(0.915·0.99⁴))² + 2^(−20) < 0.00083.

FMG1 exceeds 0.00087 for every comparator retaining only classical information between the two inputs. This separates the modeled receivers in 100000 source preparations. The budget includes 3500 expected resets, up to 50000, and 400000 final mode counts plus one early count per reset. It excludes charge drain work, latency and errors. This is not an advantage over unrestricted coherent storage or a claim of practical readiness.

## Next test

A reset changes the first local density and can expose the pilot. Determine whether a hidden classical label can prepare pilot correlations while preserving the exact local state seen by the memory.
