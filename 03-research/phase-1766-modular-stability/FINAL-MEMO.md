# CLOSED · A modular modulus for coherent frame advantage
## Record check
[Screen](bibliography/). Reopen [1765](../phase-1765-quantum-frame/FINAL-MEMO.md) for uniform stability rather than exact vanishing and [1717 C](../phase-1717-shared-score/FINAL-MEMO.md) for a reverse inequality. Constants selected in analysis. Priority OPEN.

## MS1766A · PROVED · Two-sided law
Use [1765 A–B](../phase-1765-quantum-frame/FINAL-MEMO.md) with faithful average ω, disk scores A,B, aligned separate sum W and optimal shared gain S. In the cyclic separating representation with vector Ω write
    c = sup_{T∈N′, ‖T‖≤1} |〈Ω,T[A,B]Ω〉|.
For 0<c≤exp(−1) put r=log(1/c), L=min(√(1+4r),4(2+log r)/π), T=r/(6L). Then
    (W−√(W²−c²))/2 ≤ W−S = 4(J−P)/v² ≤ min(W/2, π²/(4T²) + 34 T(1+T)L√c).
At zero the upper bound is zero. This is uniform over these ensembles and algebras, including type III. For larger c retain W/2 alone on the right. The small-c modulus is O((log r/r)²), not claimed sharp. The functional tested by c becomes Hermitian after multiplying by i. Rotating any contraction by a scalar and taking the self-adjoint part therefore suffices, and a self-adjoint contraction is an average of spectral signs by integrating thresholds over [−1,1]. Thus c is twice the commutant quantity of 1717 C for AΩ,BΩ, and c≤W≤2. The lower proof there applies directly: the finite-effect record vectors have entries equal to real posterior coordinates times √E_j Ω, so their squared norm and their real pairing with the dilated score vectors both equal the record gain. Equivalently complete the square with diagonal identity and off-diagonal ±itT for a self-adjoint commutant unitary T to get S≤(W−tc)/(1−t²), 0≤t<1, then optimize. Finite partitions suffice by 1765. The rail example there has c=W=2qa² by testing the Z sign in the commutant on the tracial hit block. It saturates the lower bound while ω([A,B])=0. Thus the scalar expected commutator cannot replace c in the upper bound.

## MS1766B · PROVED · Bounded mirror approximation
For X=A or B, and 0<ε≤1, there exists a bounded X'∈N′ with
    ‖(X−X')Ω‖≤ε,  ‖X'‖≤√(1+4 log(1/ε)).
The decisive input beyond ‖X‖≤1 is that ℓ(Y)=ω(XY+YX)/2 is order dominated, −ω≤ℓ≤ω, since the corresponding target coordinate is in [−1,1]. With inner product linear in the second variable, the form ℓ(Y*Z) on YΩ,ZΩ is represented by a self-adjoint contraction H by the diagonal bounds and polarization. Moving left multiplication across the form gives H∈N′. Let ξ=HΩ.

Use the [standard modular identities](bibliography/) for the closure S₀ of YΩ↦Y*Ω on NΩ, Δ=S₀* S₀, with powers on spectral domains. In particular Ω is fixed by Δ^{it}, S₀*=J_mod Δ^(−1/2) extends the commutant involution and Δ^{it} preserves both algebras by conjugation. Thus ‖Δ^(−1/2)ξ‖≤1. For every Y∈N,
    〈YΩ,XΩ〉+〈S₀ XΩ,S₀ YΩ〉 = 2〈YΩ,ξ〉.
Since NΩ is a form core by construction, the closed form of 1+Δ gives XΩ=2(1+Δ)^(−1)ξ. This argument does not require an inverse density matrix.

Set δ=ε², f(t)=2/(1+exp t)−2δ/(δ+exp t). Dropping the second resolvent costs at most ε on ξ since 2δ√λ/(δ+λ)≤√δ. The function f is nonnegative, bounded by two, and has integral 2 log(1/δ) by integrating a difference of translates. Its derivative is twice a difference of translates of the logistic density, of mass one and peak 1/4, so ‖f'‖₂²≤2 by dropping the negative cross term. Write f(t)=∫k(s)exp(ist)ds. Plancherel and Cauchy with weight 1+s² give
    ‖k‖₁² ≤ (‖f‖₂²+‖f'‖₂²)/2 ≤ 1+2 log(1/δ).
The integrated operator ∫k(s) Δ^{is} H Δ^{−is} ds acts on Ω as f(log Δ)ξ but need not be self-adjoint: real f alone does not ensure real k.

Take that weak integral as X'. For ε=exp(−r), r≥1, integration by parts also gives |k(s)|≤(2/π)min(r,1/|s|,1/s²) since the L¹ norms of f,f',f'' are at most 4r,4,4 respectively (the logistic density has total variation 1/2). Integrate over the positive half-line split at 1/r and 1 and double to obtain the other bound in L. A proposed shortcut treating exponentials of X' as unitary is invalid: e.g. for a faithful nontracial qubit with diagonal weights .8,.2, the unique right multiplier reproducing a nonzero off-diagonal Pauli score on the square-root vector is ρ^(−1/2) X ρ^(1/2), not Hermitian. Use a sufficiently scaled Pauli to satisfy domination.

## MS1766C · PROVED · Finite-exposure joint readout
Let U_t=exp(itA), K=exp(LT), ε=c. On |t|≤T the mirror U'_t=exp(itA') has norm ≤K and vector error ≤T K ε by integrating the difference of the exponentials: A and A' commute. For a product of contractions in N replace their actions on Ω from right to left, moving each mirror past the remaining original factors. Thus the mirror of a word is in reverse order. For a word of two such unitaries and one B, its norm as a mirror is ≤LK² and total vector replacement error ≤3(1+T)LK²ε: each individual error is multiplied by at most the product of the other mirror norm bounds.

Set D_t=[B,U_t]. By Duhamel,
    ‖D_t Ω‖² = i ∫₀ᵗ 〈U_{s−t}D_t Ω,[B,A] U_s Ω〉 ds.
On the left side of the inner product use the difference of the two word mirrors, of norm ≤2LK² and vector error ≤6(1+T)LK²ε. On the right use U'_s. The resulting pairing is bounded in modulus by 2LK³c, moving the mirrors together through the commutator. The replacement errors cost at most 12(1+T)LK²ε+4TLK³ε using ‖[B,A]‖≤2, first replacing the left vector. Therefore
    ‖D_t Ω‖² ≤ 34 T(1+T)L K³ c.
Here K³c=√c. No estimate on a state inverse occurs.

Use the isometry ψ↦g(t)U_tψ on L²(ℝ,dt) with system values, where g=T^(−1/2)cos(πt/(2T)) on [−T,T], zero outside. Measure the pointer momentum −i∂_t (self-adjoint on the full-line Sobolev domain H¹ by Fourier transformation) and the bounded system B. Their spectral measures commute on separate factors. Compression gives an N-valued joint POVM since the isometry intertwines the commutant. All image vectors are in H¹ by boundedness of A and zero endpoint values. The dilation errors for A,B on Ω are respectively ‖g'‖²=π²/(4T²) and ∫|g(t)|²‖D_t Ω‖²dt by the product rule. Each squared norm equals the corresponding noise-plus-bias term of 1765 A by expanding the square. For unbounded pointer reports the expansion follows by spectral truncation in second moment (here g' is square integrable and the derivative of the isometry is bounded as a map into L²). Clipping the two reports to the disk can only reduce the original risk. This proves A. If c=0 use any positive upper bound on c in the construction and let it tend to zero.

## MS1766D · NUMERICAL · Scope
[Replay](experiments/local.txt) checks conservative bounds at c=exp(−6k) using L=√(1+24k), T=k/L, π²<10 and exp(3)>20, and the rail equality constants. The rates are deliberately loose. These checks do not verify modular theory. OPEN — optimal dependence on c, whether order domination can be weakened, and finite hardware realizations. No universal claim about unbounded canonical operators or priority.


## MS1766E · NO-GO · Boundedness alone fails
Post-design test of B. For arbitrary self-adjoint contractions define the shared error as the infimum sum of two mean squared dilation errors as in C, allowing any real reports. There is no uniform upper modulus tending to zero in c for this larger class, even on four-dimensional systems with faithful states.

Use the [Tiles construction](bibliography/). In ℂ³ put t₀=e₀, t₁=e₀−e₁, t₂=e₂, t₃=e₁−e₂ and s=(1,1,1). Let P project onto the complement of the four cyclic products t_i⊗t_{i+1 mod 4} and s⊗s. They are mutually orthogonal by inspection. Any three of the five local vectors are independent (for triples with s, the six cross products of pairs of t vectors have nonzero dot product with s equal in absolute value to 1,1,2,2,3,1 in some order). For triples without s the consecutive differences and endpoints give full rank directly. Each nonzero local factor can therefore kill at most two constraints. The rank-four range contains no nonzero product, so P cannot be a sum of positive product matrices.

Take r₀=(1,2,3), r₁=e₁, r₂=e₂ and V_i x=P(r_i⊗x) into the four-dimensional range. The Gram blocks V_i*V_j are symmetric under i,j since P is invariant under first partial transpose and the r_i are real. V₀*V₀ has rows (9,−7/2,−4), (−7/2,5,1/2), (−4,1/2,5) by subtracting the normalized projectors. Its determinant is 191/2. Hence define A V₀=V₁ and B V₀=V₂. These prescriptions on ran V₀ have Hermitian compression by Gram symmetry, so extend self-adjointly by the adjoint off-diagonal block and a zero complementary diagonal. Rescale both by one common positive factor to contractions, scaling V₁,V₂ likewise. The block Gram matrix remains nonseparable since it is obtained from P by invertible local congruence. Yet V₀*[A,B]V₀=0.

Set ρ₀=V₀V₀*/Tr(V₀V₀*). If the shared error there tended to zero, take measurement isometries U and commuting pointer coordinates D₁,D₂ in a minimizing sequence. Then D_i U V₀−U V_i tend to zero in Hilbert–Schmidt norm, by the very error definition. The Gram matrix of (U V₀,D₁ U V₀,D₂ U V₀) therefore tends to the nonseparable block Gram matrix. But each measurement Gram is separable: integrate (1,x,y)(1,x,y)ᵀ tensor the POVM compressed by V₀. This cone is closed since its trace-one base is the convex hull of a compact set in finite dimension. Finite second moments suffice by truncation. Contradiction.

For ρ_δ=(1−δ)ρ₀+δ I/4, 0<δ<1, the optimal shared error stays at least (1−δ) times the strictly positive limiting-state error by linearity before minimization. Meanwhile c=‖√ρ_δ [A,B] √ρ_δ‖₁ by right multiplication in the Hilbert–Schmidt representation and trace duality. It tends to zero by support compression. Thus one cannot remove all control beyond boundedness from A. This does not show order domination is the weakest sufficient condition.
