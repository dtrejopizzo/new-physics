# CLOSED · Dynamic spectator sea and finite records

## Record check

[Design](DESIGN.md), [precedents](bibliography/), [disk CD1](../phase-083-correlation-disk/FINAL-MEMO.md), [pair counting](../phase-094-correlated-counts/FINAL-MEMO.md). This adds an independent interacting channel to the disk experiment. It does not remove the frozen-sea assumption inside CI1.

## DSE1 · PROVED · Motion and overlap

Take an independent comoving chiral channel on L²(R,dt), initially gauge invariant quasifree with symbol F equal to the negative-frequency projector P or a thermal multiplier strictly between zero and one almost everywhere. Let I and J be centered intervals of duration T seconds and bandwidth W cycles/s, both finite positive. Define

    hν(t)=1_I(t) exp(2πiνt),    B=∫_J |hν><hν| dν.

B is a positive contraction by Plancherel, trace class with trace TW by trace-norm integration. On L²(I) its kernel as an operator is zero since Fourier transforms of compactly supported functions are entire and cannot vanish on a band unless identically zero. Thus its positive eigenvalues b_j in descending order form an infinite summable sequence. The filter is nonlocal inside I.

Couple the disk rail number n_1 to dΓ(B)=sum b_j n_j^bath by a pulse of integrated dimensionless strength 0<g<π, with interaction Hamiltonian ħ times a nonnegative rate times this product. The series converges in CAR norm, giving a bounded repulsive number-preserving interaction in the interaction picture. On the occupied branch the bath unitary G is the norm product of exp(−ig b_j n_j^bath), implementing U=exp(−igB). The other branch is unchanged. This effective mode interaction assumes storage and full access to the packet.

For any finite bath counter word projection E in I put p=ω(E), d=ω(EG), q=ω(G*EG). They are the coefficients in variables u of three determinants

    det[1+F(L−1)],    L=U_b* (1+V diag(u−1) V*) U_a,

with V the orthonormal bath columns and (a,b)=(0,0),(1,0),(1,1) respectively, U_0=1,U_1=U. Indeed truncate B spectrally. On the finite span including V, exterior second quantization multiplies under products. For a diagonalizable normal L the expectation follows by expanding occupation factors into Wick minors. Polynomial continuation to general L follows by writing L as a complex linear combination of a Hermitian basis and extending from all real coefficients. Pass to the limit by norm convergence of G and trace-norm convergence of L−1. Determinant continuity here follows from expanding into exterior traces bounded by trace norm to power m divided by m factorial (sum over products of singular values), with each fixed order continuous by tensor telescoping.

At the sharp sea the unconditional overlap D=ω(G) obeys

    |D|² = det_P(1−P U* (1−P) U P) < 1.

Block triangular reduction to PUP followed by multiplication with its adjoint proves the identity by finite-rank approximation. The positive leakage operator has trace equal to the expected number of particles above the edge by the evolved symbol UPU*. If leakage vanished, U−1 would map negative frequencies into negative frequencies while its outputs have compact time support. They would all vanish by analyticity. Yet any nonzero negative-frequency packet with nonzero restriction to I is moved by U since 0<g b_j<π. Such packets include inverse transforms of finite negative bands. Hence the trace is strictly positive and the determinant strictly below one. At g=0 both motion and loss vanish.

## DSE2 · PROVED · Sharp feedback factor for a given record

Write w=t_1+i t_2 in CD1 with creation linear. The occupied-to-empty block of the input (row occupied) is w times the corresponding block of X/6, because a complementary transition into occupation uses creation. The diagonal blocks are identities divided by six. Consequently the bath word has probability (p+q)/2 independent of w, and its unnormalized cross block is multiplied by d. Applying a word-dependent phase on rail one then forgetting the word gives a disk with maximum radius factor

    R(V)=sum_words |d| ≤ sum_words sqrt(pq) ≤ 1.

Triangle equality is attained by canceling each argument. The inequalities follow from state Cauchy–Schwarz and normalization. This optimizes phase feedback only. With the record retained and a directional CD1 parity measured after alignment, the conditional parity mean is 2|d| times the directional coordinate divided by p+q. At the center the directional Fisher information is therefore sum 2|d|²/(p+q) over positive words, at least R(V)² by Cauchy–Schwarz. Ignoring the bath and correcting the fixed phase gives |D|².

For every fixed finite V in I the first upper bound chain gives R(V)<1. Here is the needed faithfulness argument. The restricted symbol C and 1−C are injective by the same compact-support Fourier test or strict thermal occupations. In doubled vacuum Fock space represent a(f) by annihilation on sqrt(1−C)f in copy one plus creation on the conjugate of sqrt(C)f in copy two. CAR and vacuum contractions give the stated quasifree state by anticommuting annihilators to the right. The complementary fields with coefficients sqrt(C) and −sqrt(1−C) anticommute with these fields and their adjoints by cancellation. Their polynomials on vacuum are dense since both ranges are dense and successive products generate their wedges up to lower-degree contractions, removed inductively. Hence any even local operator killing vacuum vanishes in this representation. It is faithful as a representation since each finite CAR matrix algebra embeds isometrically and their union is dense.

Equality would force EG to equal a unit phase times E for every nonzero word by equality in both inequalities and this separating property. Summing would place G in the counter algebra. Then it would commute with every field orthogonal to V in I, impossible since its implemented U moves every such nonzero vector. This strict statement is pointwise in V.

## DSE3 · PROVED · Recovery cost

Read the first k eigenmode occupations and cancel their accumulated phase on the signal. The remaining multiplier is the expectation of the tail unitary, regardless of bath correlations. Its generator spectrum lies between zero and s=g sum_{j>k} b_j. Center the phase interval to get R(V) ≥ cos(s/2) for s ≤ π. With x=πTW/2,

    sum_{j>k} b_j ≤ TW (x^k/k!)².

Indeed project onto the first k monomials on I. The real-argument exponential Taylor integral remainder bounds the squared residual of each hν by T times the displayed squared factor. The best rank k projection captures at least this much projected trace since its eigenbasis weights lie in [0,1] and sum to k. This proves convergence and, for the sharp sea, strict improvement over discarding it at some finite k. No postselection is required.

## Scope and next dependency

The gain recovers information lost to this coupling. It does not exceed the bare disk. Pricing eigenmode synthesis, temperature calibration and causal delay is OPEN. The hard aperture may have infinite derivative cost. Next seek smooth controlled modes with an explicit joint error and bandwidth bound.
