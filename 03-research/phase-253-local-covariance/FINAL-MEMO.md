# CLOSED · Operational covariance, operator radius and spectator loss

## Record check

[252-1](../phase-252-encoder-response/FINAL-MEMO.md) reopens without parity or finite memory. Compare [the normal envelope](../phase-069-normal-envelope/). [Index coverage](bibliography/). Priority OPEN. The operational task here is the linear first-harmonic score, not simultaneous sharp values.

## LCR1 · PROVED · Normal encoding at a fixed center

Let N be any von Neumann algebra and X₁,…,X_d bounded elements. A normal encoding of a (d+1)-level input into states on N is specified in the Heisenberg picture by a normal unital completely positive map Φ:N→M_{d+1}. Fix its 00 entry to a normal state ω. Define

    L(Φ)=Re Σ_j Φ(X_j)_{j0},
    G_ij=ω((X_i−ω(X_i)1)* (X_j−ω(X_j)1)).

Then max L = tr √G. Only the finite label matrix is traced. With d=2 and self-adjoint detector quadratures, the pre-pilot pass score of ENR1 is L/2 in the input basis used there. For general d this defines a linear transfer task, without assuming a joint measurement of the X_j.

Proof. Complete the algebraic tensors N ⊗ C^{d+1} in the semidefinite form 〈A⊗u,B⊗v〉=〈u,Φ(A*B)v〉 after quotienting null vectors. Complete positivity gives positivity. Left multiplication π(C) is bounded by ‖C‖ by applying the form to the square root of ‖C‖²1−C*C. The vectors h=1⊗e₀ and u_j=1⊗e_j are orthonormal. Their compressions reproduce Φ. Normality follows on finite sums by normality of Φ and separate ultraweak continuity of multiplication, then on all vectors by bounded approximation for increasing bounded positive nets.

Let T have columns (π(X_j)−ω(X_j))h. Then T*T=G. Pairing with the isometry U of columns u_j gives Re tr U*T≤tr √G by diagonalizing G. Equality holds precisely when U agrees on the support of G with the polar isometry of T: every positive singular direction must have real overlap one. Conversely perform the same construction for the scalar state ω. Complete the polar columns in h perpendicular, adding copies of this normal representation on orthogonal summands if necessary. Compression to h and the completed columns is normal unital completely positive and attains the bound. If N⊂M and a normal extension of ω is specified, the same construction on M works for X_j in N. It does not impose invariance of other marginals for every input.

## LCR2 · PROVED · Exact operator-norm dual and normal attainment test

For a complex center vector c write Z_i=X_i−c_i1. Let D range over positive definite d by d matrices of trace one. With R=sup over normal ω of tr √G,

    R² = inf_{c,D} ‖ Σ_{i,j} (D⁻¹)_{ji} Z_i* Z_j ‖.

For any normal state, the expectation of this positive operator is tr(D⁻¹ G) plus a nonnegative squared displacement, by expansion. Matrix Cauchy–Schwarz on D^{1/2} and D^{-1/2}√G gives (tr √G)²≤tr(D⁻¹ G). This proves one direction.

For the reverse, first take a unitary change of label basis to remove all linear dependencies modulo scalar operators. Indeed replacing the row of X by XU conjugates G by U and carries c,D bijectively to the corresponding transformed variables. Null columns modulo scalars may be centered to zero and assigned arbitrarily small positive total weight in a block-diagonal D, scaling the remaining block to keep trace one. If every column is scalar both sides vanish. Otherwise work with the independent tuple.

The closure of the normal first and second moment pairs is compact convex in finite dimensions. A strictly positive covariance exists: for every unit coefficient vector the combination is nonscalar and has positive variance in some vector state in a faithful concrete representation (otherwise every vector is an eigenvector, forcing scalarity by linearity). Cover the compact sphere by finitely many positivity neighborhoods and mix the corresponding normal states. Covariance of a mixture dominates the mixture of covariances by the covariance of the means.

Maximize tr √G on the moment closure. Any maximizing covariance G₀ is positive definite. Mixing a fraction t of the preceding strictly positive point gives covariance at least (1−t)G₀+tδI for some δ>0. If G₀ were singular, eigenvalue monotonicity would give a gain of order √t against losses of order t. Let c be the maximizing mean and D=√G₀/R. Along a segment toward any normal state the covariance derivative is its second moment centered at c minus G₀, because the displacement correction is quadratic. The derivative of tr √G at G₀ in direction H is tr(G₀^{-1/2}H)/2: differentiating the square gives an invertible linear map with coefficients √λ_i+√λ_j in the eigenbasis. Nonpositive directional derivative gives expectation of the displayed operator at most R² for every normal state. Vector states norm positive operators, proving equality.

In the independent tuple a normal state attains R precisely when its mean is c, its covariance is R²D² and it norms this dual operator. Necessity follows from equality throughout the first bound, including the matrix Cauchy equality. Sufficiency follows by substitution. These are conditions on the reduced tuple if scalar dependencies were removed.

For example multiplication by t on L∞([0,1],dt) has R=1/2 by centering at 1/2 and using equal masses uniform on the two end intervals of length h→0. Their variance is 1/4−h/2+h²/3. No normal probability density attains 1/4 since (t−1/2)²<1/4 almost everywhere. This obstruction persists after tensoring with a type III factor using product states and restriction to the first factor. No spectral gap or semifinite trace was assumed.

## LCR3 · PROVED · Exact channel equality and a spectator counterexample

For normal unital completely positive Ψ:N→M and normal ω on M, the fixed-center optimum for Ψ(X) at ω is bounded by that for X at ω∘Ψ. The Gram difference has entries

    ω(Ψ(X_i* X_j)−Ψ(X_i)*Ψ(X_j)).

It is positive by applying complete positivity to the Gram matrix of 1,X₁,…,X_d and taking the Schur complement of 1. The score is unchanged exactly when every diagonal entry of this difference vanishes: positive matrix order gives eigenvalue order, and a nonzero positive difference has strictly positive trace. This is a tuple-specific test, not general state recovery.

Now require Φ on M to obey Φ(B)=ω(B)I for all B in a spectator algebra B₀. This is necessary for preparation by acting only outside that spectator, with no signalling to it. It forces all u_j perpendicular to the closed span of π(B₀)h. Thus L is bounded by the trace square root of the Gram matrix after projecting the target columns off that span. No converse for this restricted task is assumed.

Take M=M₂⊗M₂, X₁,X₂ equal to Pauli X,Z divided by two on the first qubit, and B₀ the second qubit algebra. These are compatible first moments via effects (I±X)/4,(I±Z)/4 assigned opposite cardinal labels. Take ω the standard Bell state mixed with white noise of weight ε. The local Gram is I/4 at every ε, hence the unrestricted L is one. At ε=0 each target agrees on h with its transpose on the spectator, so the constrained L is exactly zero (constant preparation attains zero). At ε>0 the center is faithful. Subtracting the matching spectator observables bounds each squared residual by ε/2: the Bell contribution vanishes and the normalized trace of the squared difference is 1/2. Cauchy on the two singular values gives

    0 ≤ constrained optimum ≤ min(1,√(2ε)).

Tensoring with any von Neumann factor carrying a faithful normal state preserves the same bound for product centers and a spectator containing the second qubit. The two-qubit example already shows that local covariance alone cannot characterize information transfer under an untouched-environment requirement. It is a change of operational constraints, not a violation of uncertainty. [Exact scalar controls](checks/radius.py).

## OPEN

Find the sharp constrained law when the complementary algebra is fixed for every input. Distinguish channel extensions satisfying this necessary marginal condition from operations implementable with prescribed local controls. No priority, hardware or grand-goal closure follows.
