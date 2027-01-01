# From a sector identity to a measured risk budget
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SR2284](../phase-2284-spin-replacement/LAW.md), [strip coupling](../phase-2278-damped-exchange/LAW.md). The defect exponent and constants below were selected during analysis. No data or priority inference.

## SC2285A · CONDITIONAL · Interface
Keep SR2284A at length one including the two-electron sector, time-diagonal readout, uniform incident u,v, unresolved v, fresh copies, spin-independent η and ηc≥1/2, d in [0,1], |x|≤1/4 and Lip(x)≤1 on the unit square. Drop both pointwise assumptions on detector coefficients A_C,A_D. They lie in [−1,1] since scores are bounded by one. Add exactly two diagnostic preparations below. The same B_C or B_D and η must apply to signal and diagnostic within that branch, even when spin controls differ. No other action on the unresolved time is allowed except known masks. The minimax class includes parity-only counters with a common erasure. If a pair of signs is desired, the device may output a private fair sign and its product with the measured parity. No claim covers extra trusted access to internal outputs.
Define the nonnegative defect
    B = Bc + Bd,   Bj = ∫∫ η(1−A_j),   j=C,D.
Lowercase subscripts here denote scalar shortfalls, distinct from the first-moment operators in SR2284A. A small B is sufficient, not necessary. Matched low gains can also yield accurate recovery by the prior law.

## SC2285B · PROVED · Independent observations
Use the Pauli projection of SR2284B without its source sign multiplier. On a C diagnostic retain both electrons and rotate the local axes so Y⊗X measures −Z⊗Z. This has value +1 everywhere in span{|AB〉,|BA〉}, independent of the coherence, angle, mask and depolarization within that sector. On a D diagnostic replace the unresolved spin as usual and also set the timed spin at analyzer input to |+Y〉 using a second polarized ancilla. Thus the input is a product with Y⊗X expectation +1. Both operations precede the same private Pauli randomization and branch readout. This prices two ancillary spins on a D diagnostic and one on D signal trials. No repetition or knowledge of x is used.
On success let V be the signed bounded detector score after undoing the Pauli signs. Flag a failure with probability (1−V)/2, and never flag an erasure. Then the unconditional flag probability is exactly Bj/2. This is because the success probability weights both the desired signal and the shortfall by η. Erasures are counted as attempts. This diagnostic cannot validate the sector or lower bound on ηc by itself.

## SC2285C · PROVED · Sharp aggregate upper law
For N attempts and class B≤b≤1, minimax expected integrated squared angle error has order
    min(1, N^(−2/5) + b^(4/3)).
Use fixed positive fractions for the two signal settings. With J dyadic comparable to N^(1/5), balanced Walsh rows and signed scores of SR2284B, obtain complex cell estimates for the two real components A_C f cos x, A_D f sin x, where f=ηc exp(−d). The sampling noise has expected squared L² norm O(J³/N) by the row inversion in SR2284C. Compare to the ideal cell means of f exp(ix). The L¹ norm of the cellwise discrepancy is at most B, since f≤η and |sin|,|cos|≤1. All norms use normalized area.
Map complex estimates to angles by flooring the real part at cos(1/4)/(2 exp(1)), taking the argument and clipping to [−1/4,1/4]. This is globally Lipschitz by the gradient bound on that half-plane. The ideal cell argument lies between the extreme angles. Consequently the observed angle function y decomposes as x+n+e with E||n||₂²=O(J³/N+J⁻²) and ||e||₁≤C B. Indeed take e as the difference between transformed noiseless actual and ideal means, and put noise and spatial variation into n.
Project y in L² onto the closed convex class of allowed angles. Existence follows from uniform compactness, uniqueness from strict convexity, and measurability from nonexpansion of metric projection (sum the two first-order projection inequalities). For the difference z of the projection and x, comparison to x gives
    ||z||₂² ≤ 2||z||₂ ||n||₂ + 2||z||∞ ||e||₁.
Since Lip(z)≤2 and ||z||∞≤1/2, a quarter disk of radius ||z||∞/4 inside the square around a maximizing point has |z|≥||z||∞/2. Hence ||z||∞≤C ||z||₂^(1/2). If the first term dominates half the left side then ||z||₂≤4||n||₂; otherwise ||z||₂^(3/2)≤C B. Squaring and averaging proves the upper bound without requiring the estimator to know b.

## SC2285D · PROVED · A matched detector and an unmatched one
The order N^(−2/5) is necessary already at B=0: take ideal parity measurements, c=1/2, η=1, d=0. Diagnostics are constant, and the two signal settings are obtainable from the integrated spin experiment of SQ2282E by local operations commuting with the partial integration over v. Its adaptive lower bound applies.
For the defect term assume b>0. Work in a square of side h=b^(1/3). Let s be 1/16 times distance to its boundary inside, zero elsewhere. Put tan x₀=1/8, c₀=3/4, η=1, d=0. Use the parity detector with effects (I±A_j Y⊗X)/2. In world zero set A_C=A_D=1−s, x=x₀ and c=c₀. In world one let ξ(v) be independent fair signs on K equal v strips drawn once for the whole experiment. Set
    A_C=1−s,   A_D=1−s(1+ξ),
    tan x₁=tan x₀ (1−s)/(1−s−s/6),
    c₁=c₀ cos x₀ (1+ξ/6)/cos x₁.
Both worlds satisfy B≤3∫s≤3h³/32≤b. Since s≤1/32, the tangent formula stays below 1/6 and its derivative with respect to s is (1/48)/(1−7s/6)². Thus x₁ is Lipschitz with constant below one and x₁−x₀≥s/100. Coherence lies between 1/2 and one by the cosine bounds. Squared angle separation is at least a constant times h⁴ by the central half-square.
If ξ is freshly sampled at the latent v of each trial, the two full record laws coincide. Indeed the diagnostic means agree, the signal cosine products agree on average, and
    E[(1−s−sξ)(1+ξ/6)] = 1−s−s/6
makes the sine products agree too. The equality is pointwise after sign averaging, so arbitrary masks, raw Pauli choices, known diagnostic sign flips, and adaptive scheduling do not help. Parity-only probabilities are affine in these means. To implement this with fixed fields, expose independent strip signs only when first visited. Until a repeated strip, the fresh and fixed processes couple exactly. Uniform fresh incident v gives collision probability ≤N(N−1)/(2K), including under adaptive assignments. Choose K≥4N². Thus total variation of world zero and the world-one mixture is ≤1/8. Nearest-field testing gives worst risk at least a constant times h⁴=b^(4/3). This establishes C and shows why equal average responses cannot replace a bound controlling their common distance to saturation.

## SC2285E · PROVED · A charged finite-sample gate
Choose target b in (0,1], error probability δ in (0,1/2), and n=ceil(32 log(2/δ)/b) attempts per diagnostic branch. Accept when the total failure count is at most nb/4. The sum has mean μ=nB/2. At B≥b, acceptance is at most exp(−nb(1−log 2)/4). At B≤b/4, rejection is at most exp(−nb(2 log 2−1)/8). Indeed independence yields E exp(tF)≤exp(μ(exp t−1)) for failure count F, by 1+y≤exp y on each factor. Apply Markov at −log 2 and log 2 respectively. Both exponents exceed nb/32. This gate may be inconclusive in the middle region.
Take b=N^(−3/10), δ=N^(−1) for sufficiently large N, reserving 2n from N and assigning the remaining attempts to C and D signals. This sublinear gate retains the calibrated upper order for devices with B≤b and rejects B≥b except with probability δ. More precisely the expected loss times the acceptance indicator is O(N^(−2/5)) uniformly by bounded loss and the two cases. At B≤b/4 acceptance is ≥1−δ. There is no conditional risk guarantee for arbitrary rare acceptance, and an aborted experiment gives no angle estimate.

## SC2285F · NUMERICAL · Controls
[Exact checks](checks/control.py) verify the collision identities, risk balance and a rational exponential tail comparison. For b=1/32 and 5500 attempts per branch accept at most 42 failures in total. The bound exp(−nb/32) is below 1/200 by the positive exponential series. Thus at B≥1/32 false acceptance is below 0.5%, and at B≤1/128 false rejection is below 0.5%. In 100000 attempts this leaves 89000 signals. These are diagnostic probabilities only. No finite angle accuracy is inferred.

## SC2285G · NO-GO · Pointwise certification
At B=0 take the ideal detector. Now set A_C=0 only on a v strip of arbitrary width p, leaving all else fixed. The probability of ever visiting the strip in N attempts is ≤Np, by the uniform incident law. Yet the essential infimum changes from one to zero. Hence no finite uniform test of a pointwise floor exists without further regularity or targeted preparation. This does not preclude the aggregate guarantee in E.

## SC2285H · PROVED · Diagnostic cost converse
For a diagnostic-only gate compare ideal parity with A_C=A_D=1−b/2, lossless and no offsets. The latter has B=b. Along the ideal record each diagnostic reproduces the ideal outcome with probability 1−b/4 independently of the chosen branch. A gate using at most m such controls and accepting the ideal with probability ≥1−δ must accept the degraded device with probability ≥(1−δ)(1−b/4)^m by coupling the identical histories. Thus m≥log((1−δ)/δ)/(−log(1−b/4)) is necessary for false acceptance ≤δ. For δ≤1/4 this matches E in order. This statement concerns testing B with diagnostics, not the necessity of testing B for every accurate estimator.

## SC2285I · OPEN · Boundary
A saturation test can reject perfectly matched attenuated instruments. The next issue is whether a common response away from saturation can be certified using a control that measures products of local gains before averaging. Physical transfer, sector leakage and mask bandwidth remain open.
