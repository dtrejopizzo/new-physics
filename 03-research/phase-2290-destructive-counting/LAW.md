# A calibration-dependent sample complexity for terminal spin counts
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CE2289B–E](../phase-2289-charge-envelope/LAW.md). The score and thresholds were selected during analysis. No experimental or priority claim.

## DC2290A · CONDITIONAL · Measurement and two nulls
On each fresh two-rail aperture input choose uniformly and privately one signed spin product Y⊗X, −X⊗Y, −Z⊗Z. Implement by local spin rotations, sorting and destructive number detection. Each rail reports 0, 1 with its spin sign, or at least 2. The latter category is called overflow. No initial number interrogation, spin ancilla or temporal resolution is required. Every clock slot, including vacuum, is recorded. The protocol tests the Bell direction in CE2289E and cannot replace full tomography. The joint setting is independent of the current input. This is not a device-independent Bell test.
For the calibrated null each conditional input given the past is a normal convex Gaussian mixture as in CE2289A, with arbitrary particle numbers. Each electron independently survives with the same known probability η in (0,1], followed by ideal counts. This uniform pure-loss model is spin independent and commutes with all analyzer rotations. Write q=η². For the uncalibrated null require only that the state just before the ideal analyzer is a Gaussian mixture independent of the private setting. This includes unknown uniform pure loss, even perfect detection. Indeed a number-preserving one-particle rotation with independent vacuum modes sends retained annihilators to √η times the input plus √(1−η) times vacuum fields. Multilinearity of Wick contractions on the independent Gaussian joint state gives Wick on the retained modes, then mixing and trace continuity apply. This does not cover arbitrary electronics, dark counts or setting-dependent missed events.
For power use independent inputs with exactly one per rail in the spin state (|AB〉+i|BA〉)/√2 and fixed normalized orbital per rail, at actual efficiency η. Each 11 event has the correct signed product with probability one. In the uncalibrated test q is a prespecified design sensitivity, not information needed for null validity. Lower bounds concern tests based on terminal number-preserving local spin measurements, including adaptive choices. No claim of uniform power against all non-Gaussian states.

## DC2290B · PROVED · Observable score
Let Z be +1 for a correct signed product on detected 11, −2 for the opposite product on 11, zero otherwise. Uniformly averaging the three settings makes the expectation on the detected state equal to half the unnormalized spin witness H in CE2289E, since a product r=±1 gives (3r−1)/2. Thus for detected charges with probabilities p_ij,
    E Z ≤ p_20+p_02+2√(p_00 p_22)
under the uncalibrated null by CE2289E and arithmetic-geometric mean. Only local number-preserving operations are used. The final count effects commute with the charge projectors, so coherence between different charge sectors does not alter this statistic.

## DC2290C · PROVED · Calibrated loss and arbitrary incoming charges
Let O indicate any detected overflow and set Z_c=Z−2O. For each input pair of counts i,j other than 11, the probability of detected 11 is at most twice the overflow probability. Zero counts on either side are immediate. For i≥2,j=1 the 11 probability is i q(1−η)^(i−1), while exactly two survivors on the first rail have probability binom(i,2) q(1−η)^(i−2). The inequality follows, and likewise with rails reversed. For i,j≥2 compare detected 11 to the disjoint detected events 20 and 02. The common factor is q(1−η)^(i+j−2). The needed inequality is ij≤i(i−1)+j(j−1), true since (i−j)²+ij−i−j≥0. The binomial laws follow by expanding a loss rotation on an occupation basis: different lost and retained mode subsets give orthogonal labels, and total survivor-count probabilities are identical on every basis word at fixed charges. This argument also removes input charge coherences, with no finite occupation cutoff. For input 11 the charge survives with probability q and preserves the spin. Therefore
    E Z_c ≤ q E_input[H;11]/2 ≤ q/2
by CE2289E. The last bound uses min(p_11,1−p_11)≤1/2 for the input histogram. No spin law is assumed for contamination from higher sectors.

## DC2290D · PROVED · Two tests using all slots
For calibrated loss use the nonnegative factor
    L_c=(1+Z_c/2)/(1+q/4).
For uncalibrated loss choose any fixed t in (0,1/2] and use
    L_u=1+tZ−t 1_{20 or 02}−1_{22}−t² 1_{00}.
Here the charge subscripts refer to **detected** counts. With capped counters, interpret each 2 as at least two. Capping only increases the nonnegative penalties relative to the exact-charge formula. The events in each factor are disjoint except for its constant term. From B and 2t√(p_00 p_22)≤t²p_00+p_22, both factors have conditional mean at most one under their respective nulls. Thus the product through N trials has null expectation ≤1 by iterated conditioning. Reject when it reaches 1/δ. Stopping at the first crossing preserves the bound by replacing subsequent factors by one. Markov yields false rejection probability ≤δ even under conditional source drift satisfying A.
On the power benchmark let K be the number of detected 11 outcomes. K is binomial with parameters N,q. With probability at least 1−exp(−Nq/32), K≥3Nq/4 by the lower Chernoff bound (apply exponential Markov to −K, using 1+y≤exp y and (1−s)log(1−s)+s≥s²/2 for s=1/4). On this event
    log product L_c ≥ Nq ((3/4)log(3/2)−1/4) ≥ Nq/20.
The last step follows by integrating 1/x over [1,3/2] and using the midpoint tangent. For L_u set t=q/2. Even if all non-11 slots were 00,
    log product L_u ≥ K log(1+t)+(N−K)log(1−t²)
                       = N log(1−t²)−K log(1−t)
                       ≥ N q² (3/8−1/(4−q²)).
Here −log(1−t)≥t and −log(1−t²)≤t²/(1−t²) by integration. The coefficient is at least 1/24 for q≤1. Hence the orders η^(−2) log(1/δ) and η^(−4) log(1/δ), respectively, suffice for both errors ≤δ. The factors can vanish on one anomalous count. This conservative power calculation uses the specified ideal-spin alternative.

## DC2290E · PROVED · Matching lower bounds as efficiency decreases
For calibrated loss compare with a determinant mixture of the two opposite product spins with equal weights and identical orbitals to the benchmark. Number records and all single-survivor spin states agree. On the event of no detected pair the two full transcript laws coincide, including adaptive choices, so the sum of errors is ≥(1−q)^N. For q≤1/2 this requires N≥log(1/(2δ))/(2q) when both errors are ≤δ.
For the uncalibrated null choose a different **input** with ideal survival. Write p₀=(1−η)², p₁=η(1−η) for each one-rail single event and p_11=q in the lossy alternative. Its integrated 11 block is q times the Bell projector. For η≤1/2 let
    β=q²/(4p₀),   λ=1/(1+β).
Construct a Gaussian mixture having exactly λ times each of the alternative charge probabilities and spin blocks, plus mass λβ in 22. Indeed use the paired completion CE2289D for the scaled Bell vector with vacuum probability λp₀. Its cross determinant magnitude λq/2 requires 22 probability λq²/(4p₀). Dephase sector coherences by averaging local charge phases, and add single-electron determinant mixtures of weight λp₁ per rail with maximally mixed spin and the same orbitals. Total trace is one. The identity of single-rail orbital and spin laws follows because uniform loss of one member of the Bell pair traces that member. Every allowed terminal measurement thus has a null law containing λ times the alternative, with the rest supported on a four-particle contaminant. Independent copies dominate the alternative transcript by λ^N even with adaptive queries. Both errors ≤δ require
    N ≥ log((1−δ)/δ)/log(1+β) ≥ log((1−δ)/δ)/q²
since β≤q². This proves matching orders for small η. The indistinguishable component relies on the freedom to change the source and efficiency under the uncalibrated null. It is not a lower bound for an externally calibrated device.

## DC2290F · NUMERICAL · Finite control
[Exact checks](checks/control.py) certify two separate designs at N=100000 and δ=1/2000. At calibrated η=1/20 the log-product lower bound is at least 12.5 and Nq/32=7.8125. At design and actual η=4/25 for the uncalibrated comparison the displayed sharper coefficient in D suffices. Both designs bound each error by 1/2000 on their respective models. The two allocations are alternatives, not simultaneous tests on the same records. The efficiencies are sufficient examples, not optimal thresholds.

## DC2290G · NO-GO · Ignoring double occupation
A balanced split Slater determinant as in CE2289J produces a Bell conditional block in 11. Give it perfect survival. Then K conditioned on selecting only 11 records yields the same spin products as the target. The penalties in D use information absent in that selected record. The proof needs destructive counters distinguishing zero, one and at least two per rail. Binary threshold clicks alone do not supply these statistics.

## DC2290H · OPEN · Remaining costs
The test removes input nondemolition sensing under a specific output model. The simple calibrated factor is annihilated by a single overflow or wrong sign. The subsequent [positive factor](ROBUST.md) handles bounded record corruption. Next price detector saturation when only binary clicks are available. No microscopic origin, contextuality or general uncertainty law follows.
