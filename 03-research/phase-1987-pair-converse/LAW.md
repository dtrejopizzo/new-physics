# A matching quartic converse from the joint residual range
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1976](../phase-1976-schmidt-energy/LAW.md), [1977](../phase-1977-local-comparison/LAW.md), [1978](../phase-1978-dual-vacuum/LAW.md), [1986](../phase-1986-pair-tangents/LAW.md). The pair restriction is imposed on the proof columns, never on storage. The two projections used below have different roles.

## PC1987A · PROVED · Statement and notation
In the infinite dyadic thermal experiment of 1986A with fixed b>0, p=(1−b)/2, λ>0, λ/p≤1/8 and 12λ(1−p)/p≤1, let β₋ and β₊ denote the lower and upper powers of optimal mean sign Shannon regret with d coherent levels and free classical labels. First take the dimension limits, then b↓0. For both envelopes,

    ln(2)(β_±−2) = b² + C b⁴ + o(b⁴),
    C = 1/2 − Σ_{l≥1} m(2^(−l)),     m(q)=3q²/(2+q²+2q⁴).

This does not assert a fixed-b limit or a uniform finite-memory estimate. The lower coefficient follows from 1986A. We prove the converse without assuming a particular receiver.

On each doubled site use the Hilbert–Schmidt matrix space of 1976. Put s=√((1−p)/p), κ=(1−b²)^(−1/2), and use the unit vectors
u=diag(1,s)/√(1+s²), e=diag(s,−1)/√(1+s²), v=κ^(−1)u+b e.
Thus v=diag(s,1)/√(1+s²). Let R be the column (D,G) of 1976 with weights w_i=2^(−i), and let D₀,G₀ denote its single-site maps without the weights. They annihilate v and have range in u⊥ by 1978B. In particular the oblique projection P=I−κ|v〉〈u| satisfies P u=−κ b e, is identity on u⊥, and commutes with both local maps.

## PC1987B · PROVED · Cost of a projected block
For fixed k and arbitrary length n≥k, write Y=R M and Y₀ for its contraction against u on the first k sites (both output channels retained). Let
δ_k(b)=inf (1−||Y₀||²/||Y||²)
over all such lengths and nonzero columns. This is the squared fraction discarded by the orthogonal projection. The suffix after the first k sites can have arbitrary length. For sufficiently small b at each fixed k define

    A_k=2+2 log₂ κ + log₂(1−δ_k)/k.

Then β₊≤A_k. Here are the details. Contract the input M successively against ℓ=κ〈u|, restarting weights at 1/2 after each site. As in 1978C, after k sites the root energy is at most (2κ)^k √(1−δ_k) times its original value. A zero column stays zero. For incomplete blocks use the elementary factor 2κ per site. Consequently after j sites the root energy is bounded by a fixed prefactor times 2^(j A_k/2) times the initial root energy. Also δ_k≤1−κ^(−2k) by putting v on the block and a non-null input on one more site. Thus A_k≥2.

By the first-site estimate of 1977C, the distance of each contracted vector from the first-site v subspace is bounded by a fixed multiple of its root energy. Inserting v after contraction and telescoping as in 1978D bounds the original j-th site defect norm by a constant times 2^(j A_k/2)||Y||. Summing squared defects with weights 2^(−(A_k+ε)j) gives L_{A_k+ε}≤const H for every ε>0. Apply the Schmidt comparison of 1976E and the local law 1977A as in 1978E. Since K(1/2)<2 near zero bias, the local power is A_k+ε. Let ε↓0. Constants may depend on b,k,ε but not n or d.

## PC1987C · PROVED · Two-site range distance at zero bias
Fix a lag l≥1 and q=2^(−l). On (u⊥)⊗² take the joint column R_q of D₀ on the first site plus q times D₀ on the second, and likewise G₀. At b=0 this column is injective. Indeed its joint kernel on the full space is the scalar identity by commuting the two sums to obtain a diagonal sign sum with weights 1,q² and distinct eigenvalues, then commuting with the connected single-flip sum. The scalar is outside the two-site traceless sector. Hence on this sector the least singular value is positive and stays bounded below near zero, using the continuous orthonormal coordinates e,e01,e10.

For any two-component vector ξ the squared distance of e⊗e times ξ from the range at b=0 is m(q)||ξ||². To verify this, D₀ increases the grade (# of e01 minus # of e10) by one and G₀ decreases it by one. The D target at grade zero uses only the inputs e10⊗e and e⊗e10. Their paired G outputs have grade −2. The G target uses the opposite grade with D outputs at grade two. The sectors are orthogonal. At b=0, D₀ e=√2 e01, D₀ e10=−√2 e, G₀ e=√2 e10 and G₀ e10=0. For the unit D target, using input coefficients −x/√2,−y/√2 gives squared error

    |1−x−q y|² + q²|x|² + |y|² + |q x+y|².

The normal matrix has diagonal 1+2q²,2+q² and off-diagonal 2q, right side (1,q). Its determinant is 2+q²+2q⁴ and the minimum is m(q). The G target follows by adjoint symmetry. Tensoring with any further Hilbert space preserves this distance formula, including for correlated channel and tail vectors.

## PC1987D · PROVED · Suffixes and pair defects
Fix a maximum lag h. On the first k sites decompose Y orthogonally by the exact set of u⊥ factors, contracting all other sites of the block against u. Call the components Y_S, so the empty component is Y₀. For i<j≤k apply P at i,j and contract the remaining block against u. Denote this operation by B_ij. Then

    B_ij Y = Y_{ij} − κ b (e_i Y_{j}+e_j Y_{i}) + κ² b² e_i e_j Y₀,

where inserted vectors occupy their indicated slots. By commutation and the left-zero property, B_ij Y belongs to the range of R_q⊗I plus the suffix column acting on the same input, after absorbing w_i into that input. Here q=2^(i−j). The suffix column has operator norm ≤C₀ 2^(i−k) because the weights after k sum to at most 2^(−k) and each local map is bounded uniformly near b=0.

For l=j−i≤h the perturbed column differs, in the continuous coordinates of C, from the zero-bias pair column tensored with identity by at most C_h(b+2^(i−k)). This estimate is uniform over n. If this norm difference is τ below half the minimum singular value σ_h of the finitely many pair columns, the distance of e_i e_j Y₀ to the perturbed range is at least

    (√m(q)−2τ/σ_h) ||Y₀||.

Indeed the closest output has norm at most ||Y₀||, so its input has norm at most 2||Y₀||/σ_h. Apply the unperturbed distance bound to that same input. This is why sites near the end of the block are excluded below.

Normalize ||Y||=1. For fixed k consider a sequence approaching liminf δ_k(b)/b⁴ as b↓0, choosing residuals within o(b⁴) of the infimum. If this liminf is infinite the required lower bound is automatic. Otherwise all nonempty components are O_k(b²) since their squared norms sum to O_k(b⁴). Thus the single-site contamination in B_ij Y is O_k(b³) and ||Y₀||→1. For any η>0 take a buffer of m₀ sites sufficiently long depending only on h,η. For j≤k−m₀ and b sufficiently small the last distance estimate and the triangle inequality imply

    ||Y_{ij}|| ≥ κ² b² (√m(q)−η) ||Y₀|| − O_k(b³).

There is no assumption that the input amplitudes or their suffixes converge. Squaring positive parts and summing the mutually orthogonal pair components gives

    liminf_{b↓0} δ_k(b)/b⁴ ≥ Σ_{l=1}^h (k−m₀−l)_+ (√m(2^(−l))−η)_+².

## PC1987E · PROVED · Matching and order of limits
By B, ln(2)(β₊−2)≤−ln(1−b²)+ln(1−δ_k)/k. Use ln(1−δ_k)≤−δ_k and the Taylor remainder O(b⁶) in the first term. Thus the upper quartic coefficient is at most 1/2 minus the right side of D divided by k. This holds separately for each fixed k. Take k→∞ at fixed h,η and buffer, then η↓0, then h→∞. The series converges since m(q)≤(3/2)q². The result matches the constructive lower bound in 1986A exactly. Neither the small singular values for large lags nor the constants in the block telescope need to be uniform in h or k.

The coefficient concerns the optimal power in this signal family. It is not a universal constant across thermal states, observable choices or detector models. Independent proof and priority audits remain open.

## PC1987F · NUMERICAL · Controls
[Checks](checks/control.py) test the two-column projection using exact rational normal equations and the tail estimate for the coefficient. [Output](experiments/control.txt). No infinite-limit claim uses finite sampling.

After 24 terms the missing positive sum is at most (3/2)Σ_{l>24}4^(−l)=1/(2·4^24). Subtracting this from the partial coefficient gives the lower endpoint before outward rounding. The exact bracket is 62594081781 < 10^12 C < 62594081782.
