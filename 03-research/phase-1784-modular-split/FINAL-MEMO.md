# CLOSED · A three-term orbital recovery identity
## Record check
[Screen](bibliography/). Combine [1783 A](../phase-1783-subnormal-score/FINAL-MEMO.md) and [1765 A](../phase-1765-quantum-frame/FINAL-MEMO.md). The inclusion term and spectral counterpair were added after inspecting the midpoint. Priority OPEN.

## MS1784A · PROVED · Modular interpolation
Let N⊂M be unital von Neumann algebras with a measurable ensemble of normal phase programs, |z|=1, faithful average s and first functional t(X)=E z σ_z(X) as in 1783. Use either algebra A, restricting the same functionals. For the correctly labeled sector problem, put X=√p Y and allow the supremum over all finite report caps, p>0. Define
    G_A(u)=sup_X 2 Re t(X) − (1−u)s(X*X) − u s(XX*),  0≤u≤1.
The endpoints are normalized joint gains for the two orientations of the phase coupling, by taking adjoints for the second. The interior is a variational interpolation. Each orientation can optimize separately. Write H_A for the endpoint average. C_A is early classical gain, identical in both orientations by conjugating scalar decisions.

In the faithful cyclic representation let Ω implement s, inner product linear in its second argument. Use the closed Tomita involution S on the graph core AΩ sending XΩ to X*Ω, Δ=S* S with powers on spectral domains as in [1766 B](../phase-1766-modular-stability/FINAL-MEMO.md). Both |t(X)|²≤s(X*X) and |t(X)|²≤s(XX*) follow by state Cauchy and averaging. Thus t(X)=⟨ξ,XΩ⟩ and, writing μ for the spectral measure of Δ at ξ,
    G_A(u)=∫ [1−u+u d]⁻¹ μ(dd).
Indeed the quadratic form is the squared norm of (1−u+uΔ)^(1/2) XΩ. The variational supremum is at most one by the two bounds. For vectors (1−u+uΔ)⁻¹ spectral_projection(Δ,1/k,k) ξ the objective equals the truncated integral, approachable by graph-core approximation since they lie in D(Δ^(1/2)). Faithfulness gives no kernel, hence monotone convergence gives finiteness even at u=1. Spectral Cauchy or completion of the square now gives the reverse bound. No bounded inverse or endpoint maximizer is assumed.

## MS1784B · PROVED · Preparation and restriction
On self-adjoints let A₁,A₂ represent the real and imaginary parts of t in the inner product Re s(XY). The bounded representatives and shared-record formulas of 1765 A apply because their proofs use only the unit-disk target, without needing rotational symmetry for this step. Writing X=P−iQ for self-adjoint P,Q, the midpoint quadratic is s(P²+Q²), so the unique maximizer is A₁−iA₂. In particular
    W_A=G_A(1/2)=|E z|²+Var_s(A₁)+Var_s(A₂).
These are preparation variances of the derived scores. Differentiation inside the integral near the midpoint is bounded by a constant times the finite measure. Equivalently take the affine supporting line given by this attained optimizer. Then
    G_A'(1/2)=−2i s([A₁,A₂]).
Positivity of the Gram matrix of centered score vectors gives
    Var_s(A₁) Var_s(A₂) ≥ Cov_sym² + G_A'(1/2)²/16,
with equality exactly for complex linearly dependent centered vectors. This is a Robertson–Schrödinger relation for the score pair. It does not identify these bounded operators with the physical unbounded position and momentum.

Let ξ₀=ξ in the M representation and represent X↦overline(t(X*)) by ξ₁ there. Let P_N project onto the closure of NΩ. At either endpoint the full gain is ‖ξ_j‖² and the restricted gain is ‖P_N ξ_j‖² by completing a Hilbert square after the appropriate adjoint change. Hence
    H_M−C_N = R + D + J,
    R = (‖(I−P_N)ξ₀‖²+‖(I−P_N)ξ₁‖²)/2,
    D = ∫ (d−1)²/[2d(1+d)] μ_N(dd),
    J = W_N−C_N.
Here μ_N is computed using the restricted cyclic representation, not by restricting the ambient modular operator. The identity telescopes through H_N and W_N. R vanishes exactly when both vectors are accessible. D=H_N−W_N vanishes exactly for spectral support at one (including zero measure). J is the sum-of-squares minimum of 1765 A, zero exactly when the two restricted scores commute. Thus all three conditions are necessary and sufficient for equality. No conditional expectation or spectral gap is required. R prices only these two functionals, not recovery of the whole ensemble.

## MS1784C · PROVED · Directionality and caps
On N the endpoint difference is the integral of (d−1)/d. By Cauchy
    |G_N(0)−G_N(1)|² ≤ 4 H_N D.
For nonzero measure equality holds exactly when (d−1)/(d+1) is constant almost everywhere, equivalently a single spectral value. Also |G_N'(1/2)|²≤4 H_N D since its integrand has absolute value 4|d−1|/(1+d)²≤|d−1|/d.

At fixed common bound ‖X‖≤K, replace every gain, midpoint and classical decision by its capped counterpart. The telescope still holds with differences R_K,H_N(K)−W_N(K),W_N(K)−C_N(K), all nonnegative by inclusion, convexity and compression of classical second moments. The integral and projection formulas need not hold after clipping. On one algebra H_A(K)=C_A(K) exactly when the two oriented maximizers in the same X convention coincide and are normal. Indeed each endpoint dominates early gain. Simultaneous equality forces one optimal early POVM (conjugate its reports on reversal) to achieve both. Its first moment is both optimizers by strict convexity. Zero slack in both quadratic orders forces its multiplication dilation to reduce the embedded space by faithfulness. Conversely the spectral measurement of a common normal maximizer suffices. This is stronger than one-sided subnormality.

## MS1784D · NO-GO · Neither the scalar commutator nor the modular curve suffices
With uniform z, compare equal-weight qubit vectors (1,z)/√2 to a commuting register giving one of four quadrant centers b. In the latter case output the true quadrant with probability α=π/4 and otherwise an independent uniform quadrant. Then E[z|b]=b/√2 since sinc(π/4)=2√2/π. Both average states are tracial. Both measures equal half a unit atom at one: the commuting case has posterior squared modulus 1/2, and the qubit moment matrix has sole nonzero entry 1/2 above the diagonal with average I/2. Thus both entire curves are constant 1/2 and both expected commutators vanish. The classical register achieves 1/2 early. For the qubit any positive effect has posterior modulus at most 1/2 by the off-diagonal bound |E₁₂|≤Tr(E)/2. An equatorial projective measurement attains it, giving early gain 1/4. Hence J differs despite identical scalar modular data. Tensoring with a fixed faithful type III spectator preserves these curves and early gains by slicing or by the modular product at the spectator state vector.

## MS1784E · NUMERICAL · Check
For the geometric shift of 1783 C the modular eigenvalue at the score vector is q (left and right density ratio on the raising shift), with mass q, and early gain q. Thus H=(1+q)/2, W=2q/(1+q). [Replay](experiments/local.txt) checks the split and slope at three rational values. OPEN — characterize when the restriction term controls broader statistical recovery and when the derived score observables can be implemented in the physical electron algebra. No universal reformulation follows yet.
