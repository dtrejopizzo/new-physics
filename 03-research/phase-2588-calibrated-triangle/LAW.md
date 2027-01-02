# Two phases with unknown correlation and drift
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PT2587](../phase-2587-phase-triangle/LAW.md). Reopen the calibration route with the same retained density operators and count settings. This prices unknown complex contrasts rather than assuming their phases.

## CT2588A · CONDITIONAL · Experiment
Take n positive signal blocks and m positive standard blocks, six incident electrons each. In PT2587A use independent copies within each group with standard kernel K and signal kernel K′, both realizable by phase distributions. Standards have both β coordinates zero. Assume |K′_ij−K_ij|≤ε on each edge, and the second largest of the three |K_ij| is at least κ>0. Thus two edges form an anchored tree but their identities are unknown. The common visibility a and retention w are fixed as in PT2587. Put b=a² and N=nm/(n+m). The loss is the sum of the two squared chord distances to the target on the torus. Compare fixed counters and any collective POVM on the same retained blocks.

## CT2588B · PROVED · Finite upper bound
For edge ij report 4 s_i s_j exp(−i(α_i−α_j))/(b w²) on joint retention and zero otherwise. Averaging the independent axes eliminates the conjugate harmonic by PT2587B. The empirical means A,B over standards and signals estimate K and D_β K′ respectively, where D_β multiplies each edge by exp(i(β_i−β_j)). Their individual edge mean squared errors are bounded by 16/(m b² w²) and 16/(n b² w²). Correlations between edges are allowed.

Take any minimizer of ||B−D_u A|| over the compact phase torus (Euclidean norm on three complex edges, ties resolved by successive smallest angles in [0,2π]). By comparison with β and two triangle inequalities,

    ||D_u K−D_β K|| ≤ 2(||A−K||+||B−D_β K′||+√3 ε).

Along the true strong tree, each node error chord is bounded by the sum of edge error chords on its path from zero. On three vertices the sum of squared node errors is at most three times the sum of squared edge errors by Cauchy on the length-two path. Thus expected loss is at most

    min(8, 108 [16/(N b² w²)+ε²]/κ²).

This is a rate bound with loose constants. It requires neither named strong edges nor a fourth pilot. At zero drift infinite data give exactly the connected fibres of PT2587B after standard calibration.

## CT2588C · PROVED · Matching collective obstruction
Define U=1/(N b² w² κ²) and V=ε²/κ². On the admissible subfamily with every off-diagonal kernel equal to κ (mix a common phase with independent uniform phases in proportions κ and 1−κ), PT2587C holds with b replaced by bκ. In particular j≤w² b²κ²/2. Rotate this kernel by D_(−nt/(n+m),0) in both arms and set β=(t,0). This is a physical deterministic phase shift of the hidden distribution. Signal effective phases move at speed m/(n+m) and standard phases at −n/(n+m). For any collective outcome law its scalar Fisher information along this path is at most 2jN≤1/U by product score addition and the score Cauchy inequality in PI2569C. The retained states are full rank on phase-independent supports for a<1.

Compare t=0 with t=min(1,√U). Total variation is at most t/(2√U)≤1/2 by integrating the absolute likelihood derivative and Cauchy. Nearest-point testing from any estimate has error only if its distance to truth is at least half the target separation. Hence worst loss is at least the squared chord separation times (1−TV)/8, at least min(1,U)/64 using chord ≥t/2.

For drift keep standards fixed, set β=(t,0) and K′=D_(−t,0)K with t=min(1,ε/κ). The full signal density is unchanged and the perturbation lies within ε. The same test gives at least min(1,V)/32. Combining the two lower bounds yields

    min(1,U+V)/128 ≤ collective minimax risk ≤ fixed counter minimax risk ≤ 1728 min(1,U+V).

Thus uniform consistency in this experiment requires and suffices that both U and V vanish. The conclusion includes sequences of weak, but nonzero, connected kernels. At fixed total the statistical term is smallest for balanced allocations up to integer rounding. This does not assert sharp finite constants.

## CT2588D · PROVED · Calibrated local comparison
At zero drift, β=0 and symmetric real off-diagonals κ, let J=jL and F=fL be PT2587C with b replaced by bκ. Then the efficient fixed-design Fisher matrix is NF. The nuisance-adjusted Holevo functional on the joint product for positive cost W is tr(W J⁻¹)/N.

Indeed the single-block phase scores are themselves nuisance directions by common rotation of the unknown kernel. For either the classical or symmetric quantum scores, subtract n/(n+m) times the common phase score sum from the signal score sum. The result is orthogonal to every common nuisance tangent because the block models coincide and the coefficients sum to zero. Its Gram is N times the single-block Gram. Orthogonal projection gives the stated classical result and the quantum real lower bound. Multiplying the residual quantum scores by (NJ)⁻¹ gives centered estimators locally unbiased for β and insensitive to all common tangents. Their imaginary Gram vanishes by the same real-basis argument as PT2587C. Thus they attain the Holevo functional minimum, without a claim of finite collective achievability. With positive drift tolerance at an interior point there is no such local unbiasedness against free differential phase shifts by C.

## CT2588E · NO-GO · More shots alone
Take fixed κ and ε≥κ. The two points in C at t=1 have identical retained laws for all n,m. Neither adaptive postprocessing nor a collective measurement on these outputs can force the minimax risk to zero. Stability requires control over *relative* calibration error.

## CT2588F · NUMERICAL · Replay
[Control](checks/control.py) verifies moment extraction by discrete axis averaging, balanced integer allocation and the symmetric cost scaling at an example. The general results are analytic. Open: deriving kernel and drift bounds from sharp, thermal and dynamical chiral backgrounds on this same physical instrument.
