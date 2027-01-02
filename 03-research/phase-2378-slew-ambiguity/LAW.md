# Continuous terminal drift without known blocks
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CC](../phase-2377-cycle-coherence/LAW.md), [CP](../phase-2376-cycle-phases/LAW.md). Unlike independent block resets this model prices motion between every pair of consecutive shots. Permutations, constants and example selected after design.

## SA2378A · CONDITIONAL · Experiment
Keep CP's one-corner square. At integer clock ticks choose one edge ij and an angle θ, receiving a fresh binary sign of conditional mean
    v cos(θ+α_i(t)+β_j(t)+ij φ).
Here i,j are bits, 0<v≤1/2 is fixed, z=exp(iφ) is unknown, and each real terminal trajectory is δ-Lipschitz in shot units, fixed before the private random choices. No probability law or statistical independence between terminal trajectories is assumed. Allow adaptive classical designs but no simultaneous routes. Loss is squared distance to z in the unit disk. At fixed v, for 0≤δ≤1/24 and N≥8 the minimax loss is of order
    1/N + δ⁶.
This compares experiments at fixed shot spacing. Shrinking the spacing changes δ.

## SA2378B · PROVED · Private permutations
Randomly permute the four edges independently within successive groups of four ticks. On each assigned edge take H=2Y exp(−iθ)/v for a private uniform quarter turn. Multiply the four H, conjugating off-diagonal terms. Given assignment the mean product is z exp(iD), where D sums the four signed terminal differences at their assigned times. Each vertex appears with both signs, so |D|≤12δ and E D=0 by equal time marginals. Therefore the complex multiplier has real part ≥1−(12δ)²/2≥7/8 and absolute imaginary part ≤(12δ)³/6 by the sine remainder. Average over floor(N/4) groups. The variance is at most (2/v)^8/floor(N/4). Normalize to unit modulus with arbitrary unit fallback at zero. For any a>0, normalized distance to z is at most 2 times the unnormalized distance to az divided by a, by reverse triangle inequality. Use as a the average real multiplier. This proves the upper order without knowing δ.

## SA2378C · PROVED · Exact ambiguity
Put a=δ/2. Independently at every tick draw X uniformly from −a,0,a and W=a if X is nonzero, zero otherwise. Interpolate linearly between ticks. Put α₀=β₀=0, α₁=X and β₁=W−arg b where b=(1+2 exp(ia))/3. These are legal paths. The four mean terminal phasors are 1, |b|, (1+2 cos a)/3 and c conjugate(b)/|b|, in row-major order, where c=(1+2 cos(a) exp(ia))/3. Choose φ=−arg(c conjugate(b)). Reverse every terminal sign and φ for the second prior. Every edge has identical real mean phasor after physical exposure under both priors. Fresh latent draws imply identical conditional sign laws for every adaptive angle and edge, hence identical full transcript laws. The paths may be sampled in advance.

The average loss at the two phases is at least sin²φ, their squared half-separation. Since |bc|≤1,
    |sin φ| ≥ 2(1−cos a) sin a /9 ≥ a³/27
using 1−cos a≥a²/3 and sin a≥a/2 on this interval. Thus minimax risk is at least δ⁶/46656. This prior uses correlated terminals to lower-bound worst-case deterministic paths. It does not address a promise of independent stochastic noises.

## SA2378D · PROVED · Sampling lower bound
Even with zero drift and all offsets revealed, per-shot information is ≤4v²/3 by the binary score. Apply CC2377C's uniform-prior integration by parts to obtain risk ≥1/(1+√(4Nv²/3))². Taking the maximum with C proves A up to v-dependent constants. The lower bound holds even when arbitrary quadrature angles are permitted.

## SA2378E · PROVED · Finite schedule
Keep CP's ideal visibility v=77952581/320000000 and δ≤.00005. Use 50 consecutive analysis windows of length 2000, each with an independent uniform balanced permutation assigning 500 ticks to each edge. No stability within these windows is assumed. Average H within edge, form the same product, average products across windows and project to the disk without normalizing. Conditional on assignments each factor has mean of modulus ≤1 and variance ≤4/(500v²), independently across edges. Expanding the product variance bounds it by V=(1+4/(500v²))⁴−1.
The conditional product mean divided by z averages exp(iD) over all tuples of one tick per edge. Now |D|≤4·2000δ≤.4 and averaging also over assignments gives zero mean D by symmetry. Hence the conditional product mean varies about z with mean square ≤.4² and its unconditional bias has modulus ≤.4²/2 by the complex exponential remainder. Independence across windows gives risk at most
    (V+.16)/50 + .08² < .024.
The envelope is conservative. The rate in B uses a different group size and estimator.

## SA2378F · PROVED · Same-record delay test
Use CP's geometry and its faster null d≤.30 with private turns. Threshold the mean of all 200 unnormalized edge magnitudes (multiply each edge average by v) at .17. Under the null each directional increment has conditional mean zero, variance 2 and magnitude ≤2. Apply PC2375C's exponential argument with these bounds and union over eight directions per edge-window. False positives are at most
    8^200 exp(−N x²/(2(2+2x/3))), x=.9·.17.
Under the target, project each edge onto its direction at window midpoint. Edge phase varies from midpoint by at most .1, so projected mean ≥.995v. The range-four tail gives false negatives ≤exp(−N(.995v−.17)²/8). Both are below .00001 at N=100000. This retains the buffered source, holes and ideal contrast. No independent within-shot mismatch or apparatus calibration budget is included.

## SA2378G · NUMERICAL · Controls
[Checks](checks/control.py) bound rational margins and the two tails. No measured drift or independent priority verdict.
