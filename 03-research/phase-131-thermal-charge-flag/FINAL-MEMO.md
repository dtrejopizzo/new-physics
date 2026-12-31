# CLOSED · A self-calibrating correlation disk

## Record check

[CD1](../phase-083-correlation-disk/FINAL-MEMO.md), [vacuum comparator](../phase-088-matched-attenuation/FINAL-MEMO.md), [simulator](../phase-122-reference-compression/FINAL-MEMO.md), [sources](bibliography/). Unlike RFC3 the fourth input is correlated with the first three before the gate. Priority OPEN.

## TCF1 · PROVED · Subalgebra separation

Prepare CD1 on four independent input rails with two particles in the selected modes. In each rail capture a single mode whose annihilator is √λ times the signal annihilator plus √(1−λ) times an orthogonal noise annihilator, with matched phases. Assume independent even noise, occupation q on each noise mode, independent of the signal. Put a=λ+(1−λ)q, b=(1−λ)q, m=(a+b)/2. Allow 0<λ≤1. On any proper subset of the four rail algebras all t-dependent terms vanish because they connect complementary strings. This holds even before capture if all remaining modes are in a common independent state. Tensoring with any fixed independent apparatus and applying arbitrary instruments, including adaptive processing of fresh copies, therefore yields a constant experiment by composition. Its minimax squared Euclidean risk on the unit disk is exactly one by averaging antipodal boundary risks and reporting zero. This does not exclude devices that first mix all four inputs.

For the uniform diagonal input each occupied site survives with probability a and each empty site becomes occupied with probability b, independently conditional on its string. Permutation invariance makes each charge block uniform. The charge probabilities p_j are coefficients of

    (1−a+a z)² (1−b+b z)².

The off-diagonal complement terms are multiplied by λ². Indeed local odd matrix units pull back with factor √λ by evenness, and every complement element is a product of four such units up to the fixed CAR ordering sign. No other element can couple to the input coherences since missing an odd factor on even one rail makes its matrix element zero. Thus conditional on charge two, of probability w=p₂≥a²(1−b)²≥λ², the state is CD1 with u=r t, r=λ²/w. Other blocks are parameter free at fixed a,b.

## TCF2 · PROVED · Identifiability without an oracle

Measure charge N without resolving the string, then H(φ) on charge two. These commute as block observables. The implementation assumes a nondemolition charge flag. For two orthogonal settings the conditional sign means give u. Since E N=4m and Var N=4m(1−m)−λ² by the polynomial, the same records determine λ², w and t. At λ=0 the experiment is constant in t. With only one phase direction the perpendicular component is invisible. Distinct positive λ or means cannot mimic a phase displacement. These statements require stationary matched channels.

## TCF3 · PROVED · Exact local information cost

Work at 0<b<a<1 and ||t||<1. Write θ=(a,b), J=Σ_j (∇p_j)(∇p_j)^T/p_j, C=I−uu^T. J is positive definite because the two moments invert smoothly there. In coordinates (θ,u), charge refinement dominates every POVM since the state is block diagonal and forgetting the flag restores the original probabilities. Refined Fisher matrices are exactly diag(J,wF) with F positive semidefinite and tr(CF)≤1 by CD1, including randomized settings. Cross scores vanish by conditional centering. Convexity preserves the bound for adaptive fresh-copy experiments per trial.

For positive definite weight W on t the sharp local one-copy information cost (inverse information with nuisance, per trial coefficient) is

    [ (tr √(C^(1/2) W C^(1/2)))² / w
      + (t^T W t) (∇r)^T J⁻¹ ∇r ] / r².

Indeed dt=(du−t dr)/r. Transform the inverse block information and minimize by CD1. At the operating point the affine estimator formed by adding the target Jacobian times inverse information times the score to t is locally unbiased with that covariance by direct score differentiation. This is a local optimum, not a finite-sample guarantee with unknown operating point. The collective Holevo coefficient replaces the squared trace term by tr(WC). For the lower bound project locally unbiased operator estimators onto the SLD span in the real state inner product. Their real Gram dominates the inverse-information transform by orthogonal projection. Equality uses the projected dual SLDs themselves because the charge scores are central and the CD1 pair has zero expected commutator. This evaluates the variational bound only.

## Continuum scope

Take four independent chiral lines with sharp sea and identical normalized positive-frequency wave packet f, with the CD1 preparation on those modes. For any normalized finite-window collection g with nonzero overlap, λ=|〈g,f〉|² and b=||P_negative g||² by orthogonal decomposition. Independent exterior factors give exactly the prescribed channel. For example take f proportional to the positive-frequency projection of a real compact sine window g. Then λ=b=1/2 and a=1, a boundary case covered by TCF1–2. The example has an extended incoming tail. Next obtain a finite-risk guarantee with causal collection and adversarial checks on the matched-channel assumption.
