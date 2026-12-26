# Search and certification

## Record check

13 December 2026. The [design](../DESIGN.md) fixes the task. See [prior work](../bibliography/PRIORITY.md), [the earlier optimizers](../../phase-035-alphabet/checks/SEARCH.md) and [035-35](../../../05-meta-and-planning/ROUTES-INDEX.md). Numerical selection followed inspection. Only the fixed certificates determine results.

## PX table

**ARGUED ES1.** Use the 222 phase-035 warm starts 100–136 through 600–636 in blocks of 37. Remove all T directions. Use every eighth spectral direction, every seventeenth full-grid index on the position side and every third index within 2100 of 37070 in the earlier numbering. Minimize the smoothed maximum dual cost by 95 accelerated simplex steps per temperature .32, .115, .04, .013, .004 and .001. The best final sampled stochastic value was about 11.991. Simple largest-weight rounding left a less comfortable margin. For the best 30 candidates round, then greedily reduce the squared Frobenius error of the grouped matrix times the inverse of the fractional matrix. Use 18 shuffled passes with a penalty on departures from the initial fractional assignments. Improve single-cell moves using a rank-one inverse update and a soft maximum on near-active directions. Keep one worst direction per label in each 12-row block of the near-active list. Use three passes at each of .035, .015, .006, .003 and .001, C++ binary64 Mersenne Twister initialized by the start index. The chosen deterministic start 529 reached about 12.00007 on the original PX grid. Integer certification uses the frozen table, independent of selection.

A binary64 matrix screening pass emitted invalid, overflow and division warnings in accelerated array products. The tabulated candidates were selected and rechecked by scalar products, exact rational inversion and interval bounds. No exclusion or feasibility claim rests on that screening pass. A pilot verifier assumed the signed-score rounding error below 500 parts per billion. The X score moves by 516. The retained check uses the half-quantum times the actual one-norm of the mapped signed probe, with one additional printed unit.

## ET candidates

**ARGUED ES2.** On the 32405 retained original ET points, 222 earlier starts with 140 steps reached about 13.20603 (index 504). Also try 180 independent starts with seeds 1001–1180, type one plus the seed modulo three as in the earlier search, 175 accelerated steps per temperature .38, .095, .026 and .005. Refresh the two worst directions per label within each block of 320 rows every 24 steps. The best estimate after dense evaluation was 13.20134 (seed 1166). Costs above 12.5 on tested tables do not exclude an untested one. The converse uses a separate method.

## ET exclusions

**ARGUED ES3.** Start from the 035 price matrix and prices. Use binary64 C++ with Mersenne Twister seed 101 reset for each pass, 80 initial supports from random raw objectives, three alternating support/activation searches per iteration, and exponential weighting of the top 20 hinge scores. Use step η = a/(1+bk) for k from zero through K, multiplying by six times the initial individual row norm for price and .006 for the centered matrix step. Average the final 300 iterates. The last stage uses the top 45 and averages 500. Values selected after inspection follow.

| Pass | K | a | b | Inverse temperature | Change |
|---|---:|---:|---:|---:|---|
| A | 1300 | .008 | .005 | 5000 | Separate ALR pricing with every second original row plus additions |
| B | 2400 | .005 | .004 | 14000 | All 035 rows for each request |
| C | 2100 | .0007 | .002 | 50000 | Further refinement |
| F | 1000 | .00022 | .002 | 90000 | ET with adaptive negative mass and improved traceless contrasts |
| G | 1000 | .00014 | .002 | 150000 | Bound both score and penalized oscillation with nonzero-trace probes |
| H | 2000 | .00033 | .002 | 120000 | Include active policies from 439 difficult G vertices |

The old grid contained 32405 ET points. C gave estimates 1.00375 on ET and 1.10029 on PX. F remained near 1.00064. An artificially enlarged oscillation was a sensitivity test only. G appeared close to .99976 until adaptive clipping found 1.00231 after 619 cuts. H produced a search estimate near .99975. The sparse clipping attempt still exceeded one around 1024 cuts. Tune again with dense challengers and separately with the diagonal inverse equation. Neither extension enters the certificate. Individual-anchor and defect bootstrap proposals were superseded by the single rescaling in ER3.

For probe proposals approximate minimization of the ER4 denominator at fixed K·h by iteratively reweighted least squares. Augment the raw rows by .00102 times the coordinate vectors. Given h starting at the target K, form the sum of rrᵀ divided by twice the square root of (r·h)² + ε²‖r‖². Apply the inverse to a multiple of K minus half the trace coordinate vector, preserving K·h before unit normalization. Use ε=.12 exp(−.25s) for s below 12, .005 exp(−.2(s−12)) through 28, .00005 through 59 and .000001 thereafter. The first 600 probes use 55 steps, starting at direction zero and incrementing by 26, 135 and 52 before the boundaries 4097, 49359 and 54934 respectively. Add 2292 probes at 95 steps using clipping challengers and a spectral, temporal and extra grid at strides 6, 41 and 11. Normalize by the estimated denominator. Traceless and constant probes also screened. All selected H have positive trace.

Add 264091 denser ET rows for a pool of 296496. At the vertex with largest excess take the most violated normalized inequality with the strongest available probe and the local supporting projector of the negative mass. Use the first 1260 cuts with H prices. Reconstruct the extreme projector by diagonalizing a three-by-three Hermitian matrix in orthonormal coordinates. Store the corresponding arbitrary nonzero row w in packet coordinates rounded at scale 10⁹, and the probe at 10⁸. The supporting choice need not be optimal. In the exploratory setup a scratch file shadowing the Python select module prevented witness export. Renaming it removed the conflict. The final driver depends only on stored integers and the reviewed code.

The retained ET check has its own outward rounding and rebuilds all vertices. Its counts differ slightly from the floating search. Neither a support search nor a favorable floating trace is used as a proof.
