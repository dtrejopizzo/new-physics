# A calibrated inverse under exogenous rotations
## Record check
[Sources](bibliography/), [LT2694](../phase-2694-lossy-trine/LAW.md), [tracking](../phase-707-randomized-drift/FINAL-MEMO.md), [disk](../phase-2678-complement-disk/LAW.md). Reopen LT2694D for repeated copies, upstream loss and moving references. The random tracking idea predates this phase. Priority pending throughout.

## DI2695A · CONDITIONAL · Experiment
Estimate one fixed unknown v in the radius b=.1 disk under squared Euclidean loss. Each of N independent slots admits a target or trusted pilot ±b e_j. A private sign flip of the target is available (phase π on orbital one flips every complementary coherence). Exogenous rotations R_i act equally on either source, with |mean exp(iθ_i)|≥c in (0,1]. No external phase readout. Use constant independent vacuum attenuation τ per signal electron before capture, untouched spectator, then LT2694 bit efficiency η. Loss ports inaccessible. Rotations and channels fixed before the random assignments, independent copies conditional on them. Assume QB2693E's ε=.000521 uniform trace tolerance on this attenuated family, or verify it as below. This is a source-mode channel, not attenuation of the sea.

## DI2695B · PROVED · Attenuation and the mean map
A lost orbital must be occupied on both sides of a matrix unit for its environment trace to survive. Complementary pairs have no such orbital. Their only surviving term has amplitude τ² (four factors √τ). All other terms are input independent. Thus the attenuated state at v minus that at zero equals τ² times the original difference, including the fixed spectator. This identity passes through every fixed readout, including the actual tapered circuit. In particular only the unattenuated QB2693E error on slopes is needed, removing A's extra tolerance assumption. With Z=2Y from LT2694C,
E Z_i(w)=a_i+B_i w,   ||B_i−τ²η R_i||≤2τ²ε
by subtracting antipodal means on the physical unit disk. Hence B=mean B_i has minimum singular value at least s=τ²(ηc−2ε). If s>0 the average affine map identifies every point. A fixed common imperfect channel after rotation gives B_i=τ² D R_i with σ_min(D)≥η−2ε, improving s to τ²c(η−2ε). Use this common channel for the rate theorem.

## DI2695C · PROVED · Private calibration
Independently each slot choose target with probability 1/2 or pilot axis j with probability 1/4 each. Apply independent fair sign h. Average the following quantities over all N slots, zero outside the indicated assignment:
target 2hZ estimates y=Bv, pilot j 4hZ/b estimates column j of B.
Signs cancel arbitrary offsets. Independence and |Z|=2 bound E|ŷ−y|² by 8/N and E||B̂−B||_F² by 32/(Nb²). Minimize |ŷ−B̂w| over the closed disk (minimum norm tie break). By optimality and triangle inequality,
s|w−v| ≤ 2|ŷ−y|+2b||B̂−B||_F.
Taking root mean square gives risk ≤288/(Ns²). Use zero instead when b² is smaller, with a declared lower design value of s. No nuisance parameter enters the inversion. At N=100000, τ=.9, η=.8, c=.9 even the weaker B bound gives risk below .00851 against .01 for zero. This conservative guarantee does not establish superiority over other calibrated estimators.

## DI2695D · PROVED · Matching minimax order
For fixed τ>0, η>2ε and common channel the minimax risk is of order min(b²,1/(Nc²)), uniformly in c. For the lower bound take independent hidden signs as rotations 0 or π with mean μ=min(1,2 max(c,2/√N)). If μ<1, the probability of violating the design condition is ≤1/[N(μ−c)²]≤1/4 by variance. Otherwise there is no violation.
Compare v=±δe₁ with δ=min(b,1/(8μ√N)). Before attenuation, averaging the hidden signs gives commuting target states with eigenvalue groups (1±μδ)/2 and identical uniform within-group law. Even adaptive pilot choices can be simulated by supplying N such targets and independent averaged pilots, since each slot uses only one source and sign flips commute with the drift. This comparison allows collective output processing but excludes a simultaneous reference. For t=μδ, one-copy chi-square divergence is 4t²/(1−t²)≤5t². Product chi-square is ≤exp(5/64)−1<1/8 by multiplying second likelihood moments and bounding exp(x) by 1/(1−x). Thus total variation ≤√(1/8)/2<1/4 by Cauchy–Schwarz. Equal-prior sign error exceeds 3/8 (sum the smaller probabilities). Removing bad trajectories costs at most 1/4 in error probability. On a wrong sign squared error is at least δ², so worst admissible risk ≥δ²/8. Since μ√N≤max(2c√N,4), this suffices for the claimed order. Constants are not sharp and the lower bound does not optimize loss dependence.

## DI2695E · NO-GO · No coherence promise
For unrestricted paths fair independent hidden signs give the same averaged state for v and −v even with separate pilots. Averaging the two squared errors at antipodal boundary points gives at least b², attained by zero. This worst-case theorem does not rule out tracking a known alternating schedule with zero resultant.

## DI2695F · PROVED · Fresh decisions revisited
With fixed orientation upstream attenuation multiplies both LT2694 oracle decision scores by τ² for fixed decoders, since offsets integrate to zero. Pilot alignment must also be repriced. In LT2694D replace a by τ²ηb and the bias by 2τ²ε using signed balance and B. Multiply the resulting LT2694E expression by τ². At τ=.9 it still beats the correspondingly attenuated quadratic oracle. This comparison assumes stationary orientation, not the moving-reference estimation experiment.

## DI2695G · NUMERICAL · Checks
[Rational checks](checks/control.py), [output](experiments/control.txt). No measured device performance.
