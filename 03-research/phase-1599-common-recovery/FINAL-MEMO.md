# CLOSED · Two invariants of a single restricted coherence experiment
## Record check
[Screen](bibliography/). Reopen [1598 C](../phase-1598-six-ceiling/FINAL-MEMO.md) under one common channel. The corner quotient, signed loading perturbation and entropy check are post-design. Priority OPEN. All claims below concern one copy unless specified.

## CR1599A · PROVED · A trace-free law
Fix an accessible von Neumann subalgebra N of M with orthogonal projections P,Q in N. On N let the restricted normal states be

    ω_z(X)=m(X)+2 Re[z ℓ(X)]   for X self-adjoint, |z|≤1,

extended complex linearly. Assume m block diagonal across P,Q and their complement, m(P),m(Q)≤1/4, and ℓ(X)=ℓ(PXQ) complex linear normal. Assume positivity on the whole disk. The reference target is the original six-word disk with diagonal masses 1/4 on A=12 and B=34, 1/8 on each other pair, lower entry (B,A)=z/4. Write

    a=||ℓ||,   p=m(P+Q),
    J=sup_{D in PNQ} |ℓ(D)|² / m(DD*+D*D),

omitting zero denominators and taking empty supremum zero. No ambient trace, finiteness or density matrix is required on N. This includes type III algebras admitting the specified corners. It is not a reduction of every normal experiment to corners.

Preparation positivity gives |ℓ(D)|²≤m(DD*)m(Q) by state Cauchy–Schwarz at z=1, and similarly ≤m(P)m(D*D). Thus a≤1/4. For every positive effect E, 2|ℓ(E)|≤m(E) by minimizing over phases. A contraction V in PNQ with ℓ(V)=a exists by ultraweak compactness and normality. The self-adjoint V+V* is contractive by orthogonal supports. Testing it with suitable phase proves exact state trace distance (half predual norm) a|z−w|; the upper bound follows by compressing any self-adjoint contraction. Thus a>0 exactly characterizes injectivity and repeated-copy consistency: sample two orthogonal phase versions of this observable on separate copies to estimate the coordinates. This statement assumes calibrated response.

For a POVM write m_i=m(E_i), l_i=ℓ(E_i). Then Σ|l_i|≤a, since phases of modulus one combine the effects to a contraction (compress diagonal multiplication through the isometry with components √E_i). Continuous records obey the same variation bound by partitions. For a uniform choice of the real or imaginary antipodal discrimination question disclosed after reading a common classical record, optimal success is

    1/2 + a/√2,    versus    1/2+a with advance disclosure.

Indeed the excess is Σ(|Re l_i|+|Im l_i|)/2, bounded by variation. Equality requires full variation and equal absolute components almost everywhere, attained by the bisector version of V+V*. This prices sharing a record, even without changing N.

## CR1599B · PROVED · Exact estimation and Fisher information
For any record the uniform boundary prior has posterior mean conjugate(l_i)/m_i, giving Bayes squared risk 1−Σ|l_i|²/m_i. Zero masses contribute zero. Its classical Fisher trace at the center is four times that sum. The supremum of the sum is precisely J.

For the upper bound put f_i=conjugate(l_i)/m_i and D=P(Σ f_i E_i)Q. Compression of multiplication gives DD*≤P(Σ|f_i|² E_i)P and D*D≤Q(Σ|f_i|² E_i)Q, so m(DD*+D*D)≤Σ|l_i|²/m_i=ℓ(D). For general records take the density with respect to m and approximate by simple functions, bounded by 1/2. Conversely take any D with finite spectral decomposition of its modulus, D=Σ s_j V_j with mutually orthogonal initial and final supports Q_j,P_j. Measure the effects

    (P_j+Q_j ± (V_j+V_j*))/2

and the leftover projection. Their sum of squared scores is Σ |ℓ(V_j)|²/m(P_j+Q_j), at least the quotient for D by weighted Cauchy–Schwarz. General D follows by step approximation of its modulus in operator norm using polar decomposition. This also characterizes saturation: for positive score sum the upper-bound construction must attain the quotient and have zero m-weighted compression slack, and these conditions suffice.

Uniformly rotate any near-optimal record through four quarter phases using the corner unitary and store the phase. For its posterior estimator the second moment equals the score sum j at every z, and the mean is j z by cancellation of first and second harmonics. Thus risk is j+(1−2j)|z|². Since j≤a/2≤1/8, its maximum is 1−j. The one-copy minimax risk is exactly 1−J and isotropic center Fisher matrix 2J I is attainable in the limit. In particular

    a²/p ≤ J ≤ a/2

for p>0 by testing V and using the variation and positivity bounds. These two quantities price different tasks.

## CR1599C · PROVED · Physical recovery versus reconstruction from a record
Minimize worst trace distance to the original disk by a single state-independent channel. The exact errors are

    quantum output from N: 1/4−a,
    measurement then state preparation: 1/4−a/2.

For quantum recovery, opposite points and contractivity give the first lower bound. Pull back the logical matrix units to P,Q,V,V* in matching order. This map is completely positive since the block matrix with diagonal P,Q and off-diagonal V is positive by contractivity (factor it as a Gram matrix, or add Q−V*V to the second diagonal of the Gram of P,V). The remaining projection feeds a fixed diagonal state filling the missing masses 1/4−m(P),1/4−m(Q) and all four other target masses, normalized by 1−p. This defines a normal unital completely positive pullback after deleting cross-sector blocks. The recovered coherence is az.

For classical recovery, every prepared state has absolute lower entry at most 1/2. The first angular Fourier coefficient of the output lower entry on the unit circle has modulus at most Σ|l_i|/2≤a/2. The largest trace distance dominates the largest absolute entry error by testing a phase-adjusted off-diagonal contraction, hence also dominates that Fourier error. For attainment use four effects (P+Q+u V+conjugate(u)V*)/4 for fourth roots u and prepare balanced pure logical states with lower entry conjugate(u)/2. The resulting coherence is az/2. Each logical diagonal is p/2≤1/4 and the remaining effect fills the diagonal as before with these adjusted deficits. Thus statistical identification, common-record estimation and state recovery are inequivalent even at fixed nuisance.

## CR1599D · PROVED · Filled finite-window test with correlated loading
Use four copies of the rail capture of [1586 B](../phase-1586-filled-parity/FINAL-MEMO.md), one per orbital of a single packet state, with no unknown mixing. Count the extra resources explicitly: four coherent dot outputs before final measurement, followed by arbitrary joint readout. Model η=.98 by independent vacuum attenuation before access. The inclusion is the even CAR algebra of these four output rows inside the full even field-plus-dot algebra after the passive dilation. P,Q are the exact A,B word projectors. The incident disk is independent of the spectators and initial dot loading. The same finite aperture, occupied Fermi complement, scalar coupling, common t=.9, residual h∈[0,.01), dot coefficient d=η(1−α) in (.07,.08] and gain q=t² apply. This is a model of accessible states, not a circuit implementing arbitrary POVMs.

Let m₀=(.05−h)/d. Start with independent Bernoulli dot occupations of mean m₀. Add ξ to the probabilities of the exact words 12,34 and subtract ξ from 13,24 with |ξ|≤.01. The perturbation preserves normalization and every one-body entry. Since .5≤m₀≤5/7, each affected mass exceeds .01. Nonzero ξ breaks the number-conserving Wick prediction for occupations 1,2 by ξ. This is an explicitly classical mixture of occupation words, not a strict nonclassical witness.

Conditional on source and dot diagonal words J,W the probabilities are independent with site means t J_i+h+d W_i by separate passive rows. The only output coherence is qz/4 between A,B: their charge difference uses all four sites, and pulling back the complementary normally ordered monomial requires four source amplitudes. Thus a=q/4. The two active masses are equal by simultaneous exchange of the two halves. Their sum is

    p=32761/80000 + ξ d²(2+t²/2).

At ξ=0 the classical bits are independently flipped with probability .05 relative to the source. For one target word sum .95⁴/4+.05⁴/4+(.95·.05)²/2 and double it. For the correction expand the indicator of A or B as n₁n₂+n₃n₄ minus the four distinct triples plus twice the full product. Only terms containing exactly two W factors survive the signed perturbation. The triples cancel by equal source marginals and zero total signed pair weight. In the full product only the complementary source pair term survives, with signed weight 1/4+1/4−1/8−1/8. This proves the formula and p<1/2.

The corner is one-dimensional, so J=a²/p. Recovery errors are 19/400 and 119/800 for every ξ, while estimation risk and Fisher information vary strictly with ξ. The output one-body density stays I/2. At the center the relative entropy to the central state is p times the binary divergence of (1/2±a|z|/p) from uniform, by diagonalizing the logical block. Its quadratic coefficient is 2J in natural logs. The input coefficient is 1/4 (p=1/2,a=1/4). Thus even the local entropy drop varies at fixed optimal recovery error. No hypothesis-dependent bath law enters a comparison of disk points.

## CR1599E · NUMERICAL · Scope
[Enumeration](checks/local.py) and [output](experiments/local.txt) check three admissible algebraic coefficient pairs and both signs. These are not three measured temperatures. Next test whether the separation survives a coherent interacting spectator outside the convex Gaussian hull with the same calibrated capture cost. All four gates OPEN.
