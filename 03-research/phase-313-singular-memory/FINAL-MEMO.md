# CLOSED · One qubit cannot evade the three-score criterion

## Record check

[312-1](../phase-312-score-memory/FINAL-MEMO.md) reopens without the eigenvalue floor. The [search](bibliography/) and [earlier comparison](../phase-039-training-cost/bibliography/) identify related work on sufficiency via quantum Fisher metrics. This proof does not infer state recovery from a single metric. Priority OPEN.

## QMC1 · PROVED · Four telescoping losses

Retain SCM1's regular finite iid classical reports. The encoder starts with a parameter-independent qubit, receives one classical report per round and emits one classical bit immediately. It may apply arbitrary parameter-independent quantum instruments using public history and time, with no other persistent private system. Fresh ancillas may be discarded. Public independent seeds may be conditioned on. Fix a scalar direction of differentiation. All calculations below are at one reference point. Conditional supports are locally constant at every finite positive history since the same finite collection of positive path matrices is mixed with strictly positive weights.

On the support of a density ρ with derivative D define X_t by

    t X_t ρ + (1−t) ρ X_t = D,
    J_t = t tr(ρ X_t* X_t) + (1−t) tr(ρ X_t X_t*).

Use t_i=(4−i)/8 for i=0,1,2,3. In an eigenbasis the denominator for entry jk is t ρ_k+(1−t)ρ_j. Thus J_t is nonnegative, X_(1−t)=X_t*, and J_t=Re tr(D X_t). On a direct sum of weighted branch states, X_t adds the classical log-weight derivative as a scalar on each block. As tr(ρ X_t)=0 for normalized states, J_t splits into classical Fisher information plus mean branch information. In particular each independent fresh report adds its raw scalar Fisher information I.

For an update isometry V with an environment traced out, write X,Y for input and output solutions, suppressing the identity on the environment. The local drop is exactly

    ℓ_t = t ||(YV−VX)√ρ||²_HS + (1−t)||(Y*V−VX*)√ρ||²_HS.

Here ρ includes the current raw report. Expand the squares: output and input terms give their J values. The combined cross term before doubling is Re tr(D V*YV)=J_t(output) by the defining equation and the derivative channel. An instrument has this representation by stacking Kraus maps and copying the emitted bit into the environment. Images of the input support lie in output support tensored with the environment by positivity. Thus the sum of expected local drops telescopes to nI minus transcript Fisher information minus mean terminal memory J_t. At t=1/2 this is the SLD identity of SCM3. In fact every J_t dominates J_1/2 by averaging the reciprocal denominators for opposite off-diagonal entries.

## QMC2 · PROVED · Bounded interpolation without inverse small eigenvalues

At a node and its two positive-probability children choose one common set of four real coefficients. For every full-rank conditional qubit among these at most three nodes having smaller eigenvalue below 1/4, put y=1/(ρ₁−ρ₂)² on a list. Then 1≤y≤4. Pad to three entries with 1. Set r_i=(1−2t_i)² and

    α_i = ∏_y (r_i−y) / ∏_{j≠i}(r_i−r_j).

The rational function ∑ α_i/(1−r_i x) equals ∏_y(1−yx)/∏_i(1−r_i x) by polynomial interpolation (equivalently expand ∏(z−y)/∏(z−r_i) into simple fractions and substitute z=1/x). Hence ∑α_i=1. Repeated roots are harmless. Define B_i=∏_{j≠i} (4+r_i)/|r_i−r_j| and C=4∑B_i². Then |α_i|≤B_i uniformly.

Use the Hermitian observable L=∑ α_i (X_ti+X_ti*)/2 at every stage of this two-round argument, including its output leaves. It shifts by the ordinary scalar score on classical branches. For a full-rank qubit each symmetrized off-diagonal entry equals the SLD entry times 1/[1−r_i(ρ₁−ρ₂)²]. Thus L is diagonal in the density basis at every listed node. The construction does not require this property at the leaves. At an unlisted node either the support is one dimensional or every eigenvalue is at least 1/4.

For any update in this block, writing L_in,L_out for these observables, Cauchy and min(t,1−t)≥1/8 yield

    ||(L_out V−V L_in)√ρ||²_HS ≤ C ∑_i ℓ_ti.

Indeed each symmetrized squared residual is at most four times its drop. At a child add the incoming branch log derivative to both observables, which cancels. Coefficients are proof devices fixed at the reference point. They may change between blocks because only the four original drops are summed.

## QMC3 · PROVED · Uniform two-round obstruction

Select three projected scores A not in arithmetic progression as in SCM1, each from a report of probability at least p. Let δ be the minimum distinct spacing of A+A. At any starting history let W be the sum of the four first drops plus the probability-weighted sum of the four second drops. We claim

    W ≥ p² δ²/(576 C).

Choose a unit eigenvector u of the starting L with eigenvalue l such that the starting density dominates |u><u|/4. This follows from QMC2, choosing a most populated eigenvector at listed nodes. For each selected report of score a, the input dominates p/4 times the corresponding rank-one projection. The squared residual on that vector is at most 4CW/p. In the output, resolve the vector V(u with report a) in the at most four joint branch and L eigenvectors, leaving environment vectors as coefficients. Some squared coefficient is at least 1/4. The corresponding eigenvalue differs from l+a by at most 4√(CW/p).

Two different scores a,b select the same emitted bit. For each chosen eigenvector in this child, its population in the **unnormalized** child density is at least p/16 by the input domination and the selected coefficient. Let q be the child probability. If the child was listed, choose the resolving eigenbasis diagonal in its density, including in a degenerate L eigenspace. Population then gives operator domination by p/16 times the projection. Otherwise q≥p/16 and its normalized density is at least 1/4 on support, giving domination by p/64. We use p/64 uniformly below.

Apply the child bound to each selected vector with each next report. Since the weighted child drop is at most W, each shifted eigenvalue is within 8√(CW)/p of the child output spectrum. Hence the at least five distinct sums in (a+A)∪(b+A), translated by l, must lie within 12√(CW)/p of at most four numbers. Two separated sums must share one number. This gives the claimed bound

    W ≥ p² δ²/(576 C).

Summing disjoint two-step blocks and using QMC1 gives

    nI − I_transcript ≥ floor(n/2) p² δ²/(2304 C).

The same inequality holds if final SLD memory information is added to the transcript side, since each of the four metrics dominates it. The [rational check](checks/metrics.py) tests the interpolation identities and constants on sample spectra. The proof is uniform, not a grid inference.

## QMC4 · PROVED · Classification and scope

For this iid finite-report experiment a qubit of private memory preserves the entire Fisher matrix per sample asymptotically exactly when a classical bit can: at most two distinct scores, or three equally spaced collinear score vectors. Sufficiency is the classical carry of SCM1 implemented by orthogonal qubit states. For necessity any violating vector alphabet admits a scalar projection with a violating triple. QMC3 excludes full rate in that direction even for protocols depending on horizon and reference point. In particular the electronic slope at the symmetric point passes and the joint slope and intercept experiment of SCM2 fails.

This concerns encoding **after** a fixed measurement. It does not compare quantum and classical finite losses, coherent processing of incoming quantum states, or larger memories. The bound is small and is not a practical effect-size estimate.

## OPEN

Determine the corresponding dimension criterion for larger private registers and whether genuinely quantum inputs change the obstruction.
