# Sharpness without attainment in the two-edge star
## Record check
[Design](DESIGN.md), [screen](bibliography/), [allocation](../phase-1856-star-allocation/ALLOCATION.md), [upper bound](../phase-1857-fixed-budget/BUDGET.md), [matrix dual](../phase-1860-tilted-columns/TILT.md), [endpoint identities](../phase-1861-reflected-limit/LIMIT.md), [nonattainment](../phase-1863-modular-defect/DEFECT.md) and [tail obstruction](TAILS.md). Reopen 1860-4 and 1864-23. The construction concentrates the active classifier in a moving octave. It uses growing dimension and arbitrarily ill-conditioned densities.

## ME1864Y · PROVED · Residual pricing with free bottom densities
Use two finite matrix edges, unnormalized faithful common block P and bottom blocks Q_j. In the notation of TC1860A put score columns into matrices A_j, and dual columns into Z_j=A_j+W_j. The letters W_j here denote matrix differences, not the positive functional of ME1864A. Suppose Z_j Z_j*=D independently of j. Define

    U=Σ Tr Q_j⁻¹ A_j* P A_j,   V=Σ Tr Q_j W_j* P⁻¹ W_j,
    R_j=W_j A_j*,   f=Σ ||P^(−1/2) R_j P^(1/2)||₁.

For any choice with U=1 the shared Fisher gain obeys

    F ≤ Tr D + 1 − 2 Re Σ Tr R_j + V.

Indeed diagonalize each Q_j separately on the right of both matrices. The residual in TC1860A is the difference between the weighted score and W_j. Expanding its square gives this formula. Joint normalization of P and Q_j leaves both U,V unchanged. The prescribed ideal score blocks are A_j times the inverse square root of the normalized bottom block. Symmetrization with the state gives Hermitian centered velocities and a genuine affine neighborhood by finite-dimensional faithfulness.

For fixed P,A_j,W_j with some A_j nonzero one can make V arbitrarily close to f² while enforcing U=1 exactly. To see this put B=⊕ A_j* P A_j and C₀=⊕ W_j* P⁻¹ W_j. The trace norm of the product of the stacked block factors is Tr √(B^(1/2) C₀ B^(1/2))=f by polar decomposition. For block diagonal Q>0 the infimum of Tr Q⁻¹B+Tr Q C₀ is 2f. Schwarz after inserting Q^(−1/2) and Q^(1/2) between the factors gives the lower bound. For invertible data take the positive block solution Q C₀ Q=B, namely C₀^(−1/2)(C₀^(1/2) B C₀^(1/2))^(1/2) C₀^(−1/2). Both charges equal f. Adding εI to both data and then decreasing ε to zero proves the singular case by domination and finite-dimensional continuity. Scaling any trial Q by its original U gives U=1 and V equal to the original product, between f² and one quarter of the squared original sum. No uniform conditioning is assumed.

## ME1864Z · PROVED · A triangular chain with the correct signed sum
Write ρ=2/5. We first construct a Hermitian H of trace one and a symmetry S. Put

    Y=(9H+5SHS)/56,  B_±=3I±S,  A_±=B_± √Y,  Z_±=(18/5)√Y.

We will have Y>0. Then Tr Y=1/4, M=5, L=1 by the classifier calculation in ME1864J, which only needs Y>0 and its trace. The common dual charge is 81/25. By direct multiplication,

    R_±=(Z_±−A_±) A_±* = (1/5)(H±G),
    G=−(15SH+6HS)/7.

In particular this identity does not demand that H itself be positive. We seek small trace-norm corrections to R_± making them lower triangular with nonnegative diagonal in one fixed basis.

Take an even integer n. The n by n Hermitian matrix T with entries i sign(k−l), zero on the diagonal, has eigenvalues cot((2j+1)π/(2n)), j=0,…,n−1. Indeed for z=exp(i(2j+1)π/n) the vector of powers z^k, k=0,…,n−1, gives eigenvalue i(z+1)/(z−1) by geometric summation using z^n=−1. There are n/2 positive eigenvalues with sum a_n and their negative partners. In particular a_n/n tends to infinity, by cot x≥1/(2x) for 0<x≤π/4 and harmonic divergence. Let p_i be the positive eigenvalues divided by a_n in matching order. For T/a_n the addition of i times the all-ones matrix divided by a_n cancels the strict upper triangle. Subtract iI/a_n to restore zero diagonal. The combined correction has trace norm at most 2n/a_n.

Choose l≥2 edges connecting successive levels 0 through l. End levels have dimension n/2 and the others dimension n. Put h_k=ρ^k/(1−ρ^l) for 0≤k≤l. On level zero take H diagonal positive with eigenvalues h₀ p_i. On each intermediate level k take h_k T/a_n. On the last level take diagonal entries −h_l p_i. Thus Tr H=h₀−h_l=1. Let S swap the positive eigenvectors on level k with their matched negative partners on level k+1, for every k<l. This exhausts the space and S is a self-adjoint unitary.

On each such pair H has entries h_k p_i times (1,−ρ). Hence Y has entries h_k p_i times (9−5ρ,5−9ρ)/56, both strictly positive. In the upper off-diagonal level block of 15SH+6HS the coefficient is −15ρ+6=0. Thus G is strictly lower in level order, even in the original coordinates. In particular Tr G=0. Correct each intermediate H block by the triangular correction above times h_k, and replace the last block by zero. Call the resulting correction E_H. Then

    ||E_H||₁ ≤ (2n/a_n) Σ_{k=1}^{l−1} h_k + h_l → 0

as n,l grow, since the geometric sum is uniformly bounded. The target products R_j+E_H/5 are lower triangular with nonnegative real diagonal and total trace (2/5)h₀. The cancellation is in the products, not in a putative density matrix.

## ME1864AA · PROVED · Exact repair and sharp supremum
Write E=E_H/5. Factor E=W₀ A₀* with both squared Hilbert–Schmidt norms equal to ||E||₁ by splitting its singular values into square roots. Append A₀ and W₀ to A_j and W_j on both edges. This adds E to each residual product and adds the same dual covariance (A₀+W₀)(A₀+W₀)* on both. Its trace is at most 4||E||₁.

To restore the classifier budgets, put C₀=A₀A₀*, D₀=Σ_j B_j⁻¹ C₀ B_j⁻¹. Each B_j D₀ B_j dominates C₀ by congruence. A zero dual column paired with a nonzero score would change the product. Use two separate repairs.

1. Append the score matrix (B_j D₀ B_j−C₀)^(1/2) with **zero difference W**, so its dual column equals the score. The residual product is unchanged and the new bottom densities are B_j(Y+D₀)B_j.
2. Call the two added dual covariances from step 1 C₊ and C₋. Append to each edge a zero score and the square root of the opposite edge's covariance as dual column. This adds no residual product. Both dual covariances now agree.

Since ||B_j⁻¹||≤1/2 and ||B_j||≤4, Tr D₀≤||E||₁/2 and Tr C_j≤8||E||₁. Scale all columns by √γ with γ=1/(4 Tr(Y+D₀)). This tends to one. The effective seed γ(Y+D₀) is positive with trace exactly 1/4, giving exactly M=5 and L=1 with the same classifier. The common dual trace tends to 81/25. The new residual products are exactly γ(R_j+E), still lower triangular with total trace (2/5)γ h₀. All appended rectangular blocks can be made square by padding zero common rows, taking any positive common reference on the padding and using the tie convention S=−I there. Padded rows carry no score mass.

For fixed n,l choose P diagonal with entries exp(λ d_i) in the original triangular basis, strictly increasing d_i. As λ tends to infinity, every strictly lower entry of P^(−1/2) γ(R_j+E) P^(1/2) tends to zero. In each fixed finite dimension this implies trace norm convergence to the diagonal, so f tends to (2/5)γ h₀. There is no exchange of limits. For example choose l=n, then for each n choose λ large enough for the summed trace norm error to be below 1/n, and choose faithful Q_j by ME1864Y with U=1 and V≤f²+1/n. Each such model has T=M+U=6 exactly. Therefore

    limsup F ≤ 81/25 + 1 − 4/5 + 4/25 = 18/5.

By FB1857A every such F is at least 18/5 since C=6−F≤12/5. Thus C tends to 12/5. The supremum is exactly 12/5, already over finite faithful matrix stars, and [MD1863B](../phase-1863-modular-defect/DEFECT.md) precludes attainment in any faithful normal star at these budgets. In particular no universal positive gap is possible. This result concerns general star tangents, without imposing the relative-entropy embedding of 1852.

## ME1864AB · PROVED · One moving octave suffices
In the preceding choice let d_i on level k lie in [k,k+1/10], increasing strictly inside each level. Choose λ=(3/2)2^m with integer m arbitrarily large, increasing along the sequence. All active entries of S join adjacent levels, hence all their absolute transfer frequencies lie in [0.9λ,1.1λ] inside [2^m,2^(m+1)]. The upward and downward parts each have norm one, being partial isometries between the paired eigenspaces. The inactive padding gives only a fixed zero-frequency component. The resulting sum of shell norms is at most three. Thus the moving concentration alternative of ME1864W actually occurs.

For each fixed Gaussian width r>0 one may further increase λ to ensure that on the active space the smoothed classifier tends to zero in norm. Indeed the Hilbert–Schmidt bound is √(nl) exp(−0.81 r λ²), and taking λ≥n suffices. The state w of ME1864A is supported on the active space, since both corrected bottom densities vanish on the padding. Hence d_n(r) tends to one at every fixed r>0. This demonstrates escape, not its minimal possible fraction over approaching sequences. The latter necessity question remains distinct.

## Checks and limits
The construction is analytic. The order of choices permits extreme condition numbers, vanishing affine neighborhoods and growing Hilbert space dimension. It neither supplies a laboratory detector nor resolves the four-pillar program. No priority claim is made.

## ME1864AC · NUMERICAL · Exact checks of the analytic bounds
[Code](checks/endpoint.py) and [output](experiments/endpoint.txt) check the two-by-two identities, the limiting charge and finite existence estimates using rational arithmetic. An initial test expected a lower off-diagonal magnitude of 21/25. Direct multiplication gives (15−6ρ)/35=9/25. The incorrect expected value was corrected. Only the upper off-diagonal must vanish.

For n=2^k, k≥3, the first n/4 cotangents sum to at least n/(2π) times the sum of 1/(2j+1) over 0≤j<n/4, hence at least n log(n/4)/(4π)≥n(k−2)/32. Thus η=(64/(k−2)+h_l)/5 bounds ||E||₁ since Σ_{k'=1}^{l−1} h_{k'}<1. Choose the similarity error and the bottom pricing tolerance each below η as in AA. Then

    F ≤ 81/25+20η+1−2ρ/(1+2η)+(ρ h₀+η)²+η.

Indeed γ≥1/(1+2η), h₀≥1 and the added dual charges are bounded above by 20η. These are enormous theoretical dimensions. The checks do not allocate the matrices or simulate a detector.
