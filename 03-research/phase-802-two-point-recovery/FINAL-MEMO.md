# CLOSED · Four scalar deficits test a shared record

## Record check

[787 HIN1](../phase-787-harmonic-information/FINAL-MEMO.md) projects scores at one state. [401 TAG1](../phase-401-tagged-recovery/FINAL-MEMO.md) uses extra quantum tags. Here the same classical readout is tested at several mixtures without tags. [801](../phase-801-residual-coherence/FINAL-MEMO.md) motivates the distinction between retaining a direction and recovering an experiment. [Search limits](bibliography/README.md), [entry checks](checks/recovery.py), [receipt](experiments/recovery.txt). The Gaussian smoothing argument was developed during analysis. Priority OPEN.

## TPR1 · PROVED · A dimension independent classical recovery test

On any von Neumann algebra M take normal states m+u₁z₁+u₂z₂ for the entire closed real unit disk. Fix one finite POVM E in an accessible subalgebra. For j=1,2 and t=0,1/2 let F be the supremum of

    2 z_j(H) − (m+t z_j)(H²)

over bounded self-adjoint H in M. Subtract from F the classical Fisher information of E at the same point along that axis. Write ε for the maximum of these four nonnegative differences. Use full normal functional norm throughout.

There exists a single classical-to-quantum preparation R with uniform error on the disk at most 40 ε^(1/6) for ε≤1. Conversely a preparation with uniform error η implies ε≤8η. At zero loss exact recovery holds. These tests concern an affine statistical model and one fixed record. They need neither a trace nor a gap.

### Proof of the disturbance bound

Dilate inside the finite matrix amplification of M by the isometry column V with entries √E_i. Lift each functional by H ↦ V*HV and use the same symbols for its lift. F stays unchanged by compression Schwarz and the reverse embedding H ↦ VHV*. The coordinate projections now read E. For either axis put z=z_j and let D=D_j be diagonal with entries z(E_i)/m(E_i), zero on null cells. The joint vector of entries lies in the disk by positivity. Define J_A m by testing m on (AH+HA)/2. At t the classical optimizing score is f=D/(1+tD). Its residual

    e_t = z − J_f(m+t z)

has norm ≤√ε. Indeed perturb f by any real multiple of a self-adjoint contraction and optimize the resulting quadratic. The norm of a hermitian functional is tested on these contractions.

At t=1/2 substitute z=J_D m+e_0. Sandwich e_t−(I−tJ_f)e_0 by 1+tD. On the ij block with entries a,b of D the resulting multiplier on m is

    (1+ta)(1+tb) [(a+b)/2 − (1+t(a+b)/2)(a/(1+ta)+b/(1+tb))/2]
    = t(a−b)²/4.

Consequently ||[D,[D,m]]||≤54√ε since ||f||≤2. This is a predual block identity. It holds for both commuting diagonal scores even though the original effects need not commute.

### One recovery for the entire disk

For σ>0 let g be the centered two-dimensional Gaussian density with covariance σ²I. For y in the plane set K_y diagonal with entries √g(y−d_i), where d_i is the joint score vector. Write μ_y=K_y m K_y and w_y=μ_y(1). On record i sample y with density g(y−d_i) and prepare μ_y/w_y, then return to M. For this last step restrict along the unital completely positive map H ↦ VHV*+m_original(H)(I−VV*), which recovers every original state from its lift. The integrals are normal by finite block expansion and integrable norm.

The recovered midpoint before restriction is Bm=∫μ_y dy with block multiplier exp(−|d_i−d_k|²/(8σ²)) by completing squares. B is the exponential of minus the sum of the two double commutators divided by 8σ². At every nonnegative semigroup time these multipliers are contractions by the same Gaussian representation. Integrating the generator thus gives

    ||Bm−m|| ≤ 108√ε/(8σ²).

For unit u let D_u=u·D and z_u=u·z. The recovered derivative is ∫(u·d̄_y)μ_y dy with d̄_y the conditional mean of d_i under weights m(E_i)g(y−d_i). Replacing d̄_y by y costs at most σ by Jensen and the projected Gaussian first absolute moment. The resulting integral equals J_{D_u}Bm since the product of the two square roots is centered at the midpoint of the two entries. Also ||z_u−J_{D_u}m||≤√(2ε). Total error is at most

    27√ε/σ² + σ + √(2ε).

Take σ=ε^(1/6) for positive ε≤1. At ε=0 the double commutators force m to be block diagonal in joint score classes. Prepare the normalized compression of m to the observed class, arbitrary on null classes. Since z_j=J_{D_j}m this is exact.

### Converse

Truncate H spectrally to [−2,2] without decreasing the objective. On its spectral measure the derivative density relative to m+t z is bounded by 2 because −m≤z≤m. Uniform recovery error bounds both the derivative error (half the difference at opposite endpoints) and tilted state error by η. Hence the objective changes by at most 8η. The recovered objective cannot exceed the classical optimum by Schwarz for the preparation adjoint. Take suprema.

## TPR2 · NO-GO · Midpoint tests alone

Take a qubit midpoint with diagonal 1/2 and real off-diagonal 1/4, z₁ diagonal (1/4,−1/4), z₂=0. The disk determinant is (3−u₁²)/16. Reading the diagonal preserves both midpoint energies since z₁=J_D m for D diagonal (1/2,−1/2), giving zero residual and a global quadratic maximum. Exact recovery forces output states m±2z₁ by matching constant and linear terms. Both have determinant −1/16. A single midpoint can therefore miss irreversible loss.

## TPR3 · PROVED · A control and restriction consequence

For each admissible program producing a finite classical record on the same input disk, take the four deficits relative to the unrestricted input. Each splits exactly into the drop to the accessible algebra and the drop from there to the record by inserting the restricted supremum. Both terms are nonnegative by inclusion and Schwarz. Each supremum is also the optimal squared derivative divided by preparation variance by centering and scaling as in HIN1. Taking infima of the maximum deficit and of uniform recovery error over the same priced menu gives simultaneous vanishing by TPR1, even without attainment. This holds for continuous phase circles since their convex hull fills the disk. It concerns full experiment simulation, a stronger demand than estimating one parameter.

For the surviving undriven block in RCH1 with λp>0, the two midpoint scores are λp times orthogonal Pauli matrices there. Exact recovery by one finite classical record is impossible. Indeed zero midpoint deficits in the dilation imply D_j V equals V times the original score on the midpoint support by completing the quadratic square (the squared difference has zero midpoint expectation). Both scores preserve that block, so commuting D_j would force their commutator to vanish there. This application does not exclude successful continuous estimation with repeated records.

Next combine this obstruction with paid terminal transfer. Neither the optimal stability exponent, arbitrary quantum output recovery nor gate closure follows.
