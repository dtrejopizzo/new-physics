# CLOSED · Positive splitting with a fixed accessible algebra

## Record check

See [design](DESIGN.md) and [antecedents](bibliography/). The commutant representation follows the classical operator-algebraic ensemble argument. This is a derivation, not a priority claim. The contrast-variance test below was added after establishing the representation.

## CG1 — PROVED · Exact score region

Let A be a unital C*-algebra with state m. Each request j has equiprobable states m plus or minus a hermitian functional $d_j$ with $d_j(1)=0$. Thus $-m\le d_j\le m$. Use the cyclic representation $(\pi,H,\Omega)$ of m with inner product linear on the right. Fix a unital accessible subalgebra N of A, and set $B=\pi(N)'$. The state on B is $b\mapsto\langle\Omega,b\Omega\rangle=\phi(b)$.

Each contrast has a unique self-adjoint contraction $T_j\in\pi(A)'\subseteq B$ satisfying
$$
 d_j(a)=\langle\Omega,T_j\pi(a)\Omega\rangle.
$$
Indeed the form $d_j(a^*b)$ on cyclic vectors is bounded between plus and minus the Hilbert norm squared on the diagonal. Null vectors vanish by Cauchy–Schwarz for the positive forms $m\pm d_j$. Polarization and the self-adjoint form representation give the contraction, and moving a left multiplier across the form proves commutation.

Before learning j, perform one measurement in N and retain only its classical outcome. The closed attainable region of signed advantages $v_j=2p_j-1$ is exactly
$$
 v_j=\sum_s s_j f_s(T_j),\qquad f_s\ge0\text{ on }B,\qquad \sum_s f_s=\phi,                 \tag{1}
$$
where s ranges over sign strings of request length. Any decision scheme reduces to these strings by pre-sampling every classical answer conditionally on the word. For effects $E_s$ the functionals are $f_s(b)=\langle\Omega,b\pi(E_s)\Omega\rangle$. They are positive by commutation and reproduce the score by expanding the equal-prior success probability.

Conversely on $K=\overline{B\Omega}$ use the forms $f_s(b^*c)$ as above. They give positive operators summing to identity on K commuting with B there. The projection onto K commutes with B. Extend by a fixed deterministic string on its orthogonal complement, obtaining a POVM in $B'=\pi(N)''$. For clarity on closure, use Kaplansky density on the matrix algebra over $\pi(N)$ to approximate the contraction column of positive square roots (padded with zero columns) strongly by contraction columns. Their squared effects converge in vector matrix elements, including those defining (1). To obtain columns in N rather than its image, lift entries arbitrarily to a column L and replace it by $L\max(1,L^*L)^{-1/2}$ using continuous functional calculus. Its image is unchanged. Assign the remaining positive slack to one string. The region on the right is compact by weak-star compactness of the positive order interval dominated by $\phi$. This proves both inclusions, without assuming a normal density matrix on A. The only operator density input is the unit-ball form of Kaplansky's density theorem.

For $N_1\subset N_2$ the larger commutant for the smaller access requires positive extensions of the same split. Restriction therefore cannot decrease the achievable region when access grows. A state-, signal- and access-preserving star isomorphism transports cyclic vectors by the isometry induced on the dense algebraic orbit, hence transports (1). A change of signal alone is not such a symmetry.

## CG2 — PROVED · A joint and preparation constraint

For any bounded self-adjoint list $X_k$ in B form the centered Gram matrix $G_{kl}=\phi((X_k-\phi X_k)(X_l-\phi X_l))$. Put $p_s=f_s(1)$ and $x_s$ the vector of means under $f_s/p_s$, omitting zero weights. Direct expansion gives
$$
 G-\sum_s p_s(x_s-\bar x)(x_s-\bar x)^t=\sum_s p_s G_s\succeq0,\qquad \bar x=\sum_s p_s x_s .       \tag{2}
$$
Each quadratic form on the right is an expectation of a square. Equality on a direction requires each positive-weight conditional centered combination to annihilate its cyclic vector. For the contrasts themselves $\bar x=0$. With $D_{sj}=\sqrt{p_s}s_j$ and $L_{sj}=\sqrt{p_s}(x_s)_j$, the diagonal of $D^tL$ is v. Thus the same positive splitting spends a real part of the complex Gram matrix on readable signal. Dropping imaginary entries can weaken the bound.

With one trivial outcome the two-by-two principal determinant gives $\mathrm{Var}(X)\mathrm{Var}(Y)\ge(\Re G_{12})^2+(\Im G_{12})^2$. For an arbitrary preparation one can take scalar access on its cyclic representation so B contains all represented observables. For unbounded self-adjoint operators use vectors in both domains and spectral truncations converging on that vector by the spectral theorem. This preparation limit requires no products of unbounded operators. Equality means linear dependence of the two centered vectors. On Schwartz vectors for multiplication by position and the self-adjoint momentum on the Sobolev domain $H^1(\mathbb R)$, integration by parts gives $\Im G_{12}=\hbar/2$ using the usual maximal multiplication domain. This limit does not create an unbounded binary contrast.

For unrestricted qubit access with maximally mixed m, represent H by Hilbert–Schmidt matrices with cyclic vector $I/\sqrt2$ and left multiplication. B acts on the right. With pure orthogonal-axis sign tasks the contrasts act by right X and Z. A normalized positive functional on B has real Pauli means of norm at most one by testing every unit Pauli combination. Hence the squared advantages sum to at most one by Jensen. The four-effect parent of [SG2](../phase-041-signal-geometry/FINAL-MEMO.md) attains the whole positive disk. This uses positivity of the conditional states, not just the averaged inequality (2).

## CG3 — PROVED · A sharp failure of the relaxation

Let N be scalar and take the same pure Pauli tasks. Then only zero advantages are possible since every physical effect is scalar. Yet $G=I_2$ on the two contrasts and the hypothetical four uniform strings with mean vectors $(s_1,s_2)/\sqrt2$ satisfy (2) as an inequality and even the conditional Pauli norm test. What fails is extension to B, now all operators on the cyclic Hilbert space. The vector state there is pure, so its positive subfunctionals are multiples of it (apply positivity on the orthogonal complement). The example rules out replacing (1) by the contrast Gram bound. It also explains why access must enter the domain of the split.

## CG4 — PROVED · Binary restriction and the electron test

For a single request, (1) gives the maximum $2\max_{0\le f\le\phi} f(T)$ because $\phi(T)=0$. Equivalently this is $\sup_{0\le E\le1,E\in N}2d(E)=\|d|_N\|$, by writing self-adjoint contractions as $2E-1$ and taking the real part after a phase rotation for arbitrary contractions. No trace on the infinite sea enters. Equality of two nested scores holds exactly when some optimal small-access split, restricted to the smaller commutant, is optimal for the larger access, by compactness and the inclusion argument.

Take m to be the average of the two attenuated quasifree states, not the quasifree state of their midpoint covariance. Use $d=(\omega_+-\omega_-)/2$. With the notation of [M1](../phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md) take N to be the CAR algebra on S. The four signed differences divided by $\eta d_{\rm sp}$, where $d_{\rm sp}$ is the positive covariance-difference eigenvalue, are $(-\eta\beta,1+\eta\beta,-1+\eta\beta,-\eta\beta)$ for $\beta=a-b_0\ge0$. They follow from subtracting the two determinants and single counts. The one-particle off-diagonal difference vanishes. Summing the positive entries gives $V_S=\eta d_{\rm sp}(1+\eta\beta)$. When the midpoint reduces S the identical spectator factor gives a positive slice simulating every full effect on S, hence no extension penalty. Otherwise [PA2](../phase-040-publication-audit/RECOVERY.md) supplies a rotated two-counter test exceeding this by at least $\eta^3 d_{\rm sp}\|(1-P)CP\|_{HS}^2/4$. Its optimal full split cannot extend to the larger commutant for S. Conversely a zero penalty forces reduction by this same bound and permits exact recovery by the common extension. M4 supplies the strict finite-aperture case via the endpoint obstruction. The rotated pair is an alternative detector, not a jointly recorded third counter.

## Decision

Positive for the trace-free representation and its checks. Routes 042-1 and 042-2 exhaust the attempts. The operator ingredients are standard. CG4 still uses the model-specific rotation theorem. The missing step toward the broader goal is a quantitative extension obstruction that couples a second request to the observed fermionic gain and gives an independently falsifiable prediction.

## Correction · 26 December 2026

RETRACTED · The original CG4 row gave a positive last term for positive beta. Since the compressed covariance trace difference vanishes, the vacuum probability difference equals the double occupancy difference, both negative for positive beta. The original row failed normalization. The corrected row sums to zero. The stated score and Paper 01 equation (6) are unchanged.
