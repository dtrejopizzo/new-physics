# Nonidentical pilots and an irreducible differential bias
## Record check
[GS comparison](bibliography/), [matched drift](../phase-2656-drift-contrast/LAW.md), [trial operators](../phase-2655-four-mode-cost/LAW.md), [ideal triple](../phase-2654-joint-holevo/LAW.md). Reopen 2656-1 and 2656-6 with unequal centers and biased finite-sample estimation. Priority open.

## OS2657A · CONDITIONAL · Model
Fix the same independent ideal packet channel, X=0, target coordinates Y,Z, W=diag(1,1/200). Slot i has incident Bloch coordinates

    b_i = a_i + s_i θ + (Fβ)_i + s_i u.

Here a_i are known possibly different offsets, s is a fixed binary signal indicator, F is any known real matrix including unequal pilot and signal loadings, β has two unknown coefficients per column and u is an optional uncalibrated signal-only shift. Only physical inputs are allowed. Let r=(I−P_F)s and R=rᵀr. The output σ(b)=ρ+Σ b_j D_j is affine by the fixed preparation and restriction channel. No unknown rotation of D_j is included. For the local functional first set u=0 and take interior centers of norm at most ε<1. For finite risk allow arbitrary physical centers, ||θ||≤1 and ||u||≤d≤1.

## OS2657B · PROVED · Uniform stability without a product penalty
At each center (1−ε)ρ ≤ σ_i ≤ (1+ε)ρ by the incident qubit eigenvalues and channel positivity. For any vector of observables the centered complex Gram obeys the same two inequalities relative to its ρ-centered Gram. Test each complex combination A and minimize the expected square of A−cI over complex c separately in each state.

For R>0 let C be the zero-center single-slot Holevo cost. Then

    (1−ε)C/R ≤ C_N ≤ (1+ε)C/R.

Indeed apply DC2656B's conditional expectation projection with each of the other actual central states. Product independence still makes distinct centered slots orthogonal and preserves the derivative insertion identities. Recenter each projected estimator at ρ, which changes no derivative. The sum of the actual slot Grams dominates (1−ε) times the sum of their ρ Grams. Combining with coefficients r_i again gives a feasible one-slot estimator because D_j are constant. Conversely lift any one-slot estimator with weights r_i/R, centering separately at σ_i. The upper Gram comparison gives the other direction. The comparison applies to the full imaginary penalty. It does not multiply N density-ratio bounds. Centering here is pointwise in a local bound, not an oracle in the estimator below.

## OS2657C · PROVED · Separation
With the same design and ε≤0.007 the gap R(C_N,triple−C_N,four) exceeds 0.0035 by F and the previous bounds. This sufficient radius is not a critical threshold. Example: repeat 0110, with F columns f=1+s and f times slot time. Then r=s−2f/5 by symmetry within every block, so R=N/10. This includes twice the drift sensitivity on signals. Without pilot response, if s belongs to col F, target and nuisance are exactly aliased, even with different known a_i.

## OS2657D · PROVED · Finite risk with no local unbiasedness restriction
Take a_i=0 for the minimax comparison. For R>0 use the exact response-corrected Hermitian operators of FM2655D, before centering. On each slot independently choose the spectral measurement of U_Y with probability 27/28 or U_Z with probability 1/28. Report its eigenvalue divided by selection probability in that coordinate, zero in the other. Subtract the known vector tr ρ U from the report. Its mean is exactly b_i throughout the disk. For known offsets also subtract a_i. Combine with weights r_i/R. The mean is θ+u, irrespective of β. Each variance is at most the corresponding uncentered second moment divided by selection probability. Since σ(b)≤2ρ, independence and F give weighted squared risk at most

    d² + 2(3.9172·28/27 + 1.066·28/200)/R < d² + 8.424/R.

The zero estimate also gives 1. These are charge-preserving spectral measurements in an ideal algebra, not a passive hardware construction. The probabilities were chosen after inspecting component costs.

## OS2657E · PROVED · Converse and NO-GO for unpriced biases
For a_i=0, θ=±d e_Y, u=∓d e_Y, β=0 give identical records, hence worst risk at least d² for any estimator by averaging squared errors. For a second pair take u=0, θ=±h e_Y with h=min(1,1/(2√R)), choosing Fβ to cancel the projected part ±h P_F s along Y. Then b_i=±h r_i e_Y are physical since |r_i|≤√R. Even measuring the incident commuting states jointly cannot beat observing their classical eigenlabels. Label affinity is the product of √(1−h²r_i²), whose square is at least 1−h²R≥3/4. Cauchy–Schwarz on the sum and difference of square roots gives total variation ≤1/2. Equal-prior posterior variance averaged over labels is h² Σ 2PQ/(P+Q) ≥ h²(1−TV) ≥ h²/2, with zero terms omitted. Any downstream measurement is a stochastic processing of labels. Thus minimax risk lies between max(d²,h²/2) and min(1,d²+8.424/R), matching in rate. At R=0 exact cancellation of ±e_Y gives risk exactly 1. This does not prove finite-risk separation of the two receivers.

## OS2657F · NUMERICAL · Certificates
[Checks](checks/), [output](experiments/control.txt). Replayed the four-mode trial with uncentered diagonal caps 3.9172 and 1.066. Exact arithmetic gives 0.003566341 from the conservative scaled cost endpoints and R=10000 at 100000 slots in the unequal-loading example.
