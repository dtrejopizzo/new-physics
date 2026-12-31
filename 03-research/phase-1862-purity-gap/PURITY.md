# A conditioning-independent endpoint obstruction
## Record check
[Design](DESIGN.md), [screen](bibliography/), [RL1861C](../phase-1861-reflected-limit/LIMIT.md). Reopen 1861-3 without a common lower eigenvalue. This is a sufficient gap estimate, not a sharp constant.

## PG1862A · PROVED · Two near-stationarity estimates
Keep the matrix notation and budgets of RL1861C. Use trace norm ||·||₁, Hilbert–Schmidt norm ||·||₂ and operator norm ||·||. Define

    e=√(12/5−C),  k=3/5,  B_j=3I±S,  E_j=B_j/6,
    Y_j=B_j⁻¹ ω_j B_j⁻¹,  Y=(Y₁+Y₂)/2,  D_j=(7I∓9S)/8.

The classifier has correct mass 4 and incorrect mass 1. Hence Tr Y=(4/16+1/4)/2=1/4. Work first with 0<e≤1/100. The estimates also hold for e=0 by taking arbitrarily small positive upper bounds for e.

In [SA1856B (2)](../phase-1856-star-allocation/ALLOCATION.md) use matrix coordinates as in BF1859A. The trial k A_j costs 12/5. Vary the two allocations oppositely by t times the Hermitian sign of Y₁−Y₂. For t≤1/12 the inverse expansion has remainder at most 36t² in norm by the resolvent identity (two old inverse factors of norm 3, one perturbed of norm at most 4). The trial improvement is at least

    36 k² t ||Y₁−Y₂||₁ − 36 k² M t².

It cannot exceed e². Taking t=e/12 gives ||Y₁−Y₂||₁≤1.5e. Consequently the idealized matrices K_j=D_j B_j Y B_j obey

    ||K_j−D_j ω_j||₁ ≤ 2·16·0.75e = 24e.

Next hold E fixed. Write R_j X=P X Q_j⁻¹ on the Hilbert–Schmidt space. Half the gradient in X_j at k A_j is (1−k)(D_j A_j−R_j A_j). The squared improvement from optimizing that block is the squared dual norm of this half gradient in the quadratic metric E_j⁻¹+R_j (left multiplication for the first term). Equivalently, by completing squares or representing the gradient on the graph X↦(E_j^(−1/2) X,R_j^(1/2) X),

    D_j A_j−R_j A_j = E_j^(−1/2) V_j + R_j^(1/2) W_j,
    ||V_j||₂²+||W_j||₂² ≤ (5e/2)².

Multiply on the right by A_j*. With Z_j=P^(1/2) A_j Q_j^(−1/2), this yields

    K_j = F_j + P^(1/2)(Z_j Z_j* + G_j)P^(−1/2),
    ||F_j||₁ ≤ 34e,    ||G_j||₁ ≤ 2.5e,    Σ ||Z_j||₂²=1.

Indeed F includes the 24e term and E_j^(−1/2)V_j A_j*, bounded by √15·2.5e. G_j=W_j Z_j*. Keeping these errors in different coordinates avoids all inverse eigenvalue constants.

## PG1862B · PROVED · Trace products and positivity
Write H=K₁+K₂ and J=K₁−K₂. The same algebra as RL1861C gives

    H=9Y−5SYS,   J=−(15SH+6HS)/7.

In particular H is Hermitian, ||H||₂≤14/4 and ||K_j||₂≤8. The two similar products in A give

    Re Tr K₁K₂ ≥ −600e.

In detail replacing K_j by K_j−F_j costs at most 2·8·34e+34²e² in the trace product. Cancel the two similarity factors by cyclicity. Removing both G terms then costs at most 5e+6.25e². The remaining trace of a product of two positive matrices is nonnegative.

Although H need not be positive, it lies within 110e in Hilbert–Schmidt norm of a positive matrix. In a P eigenbasis with eigenvalues p_i set Z=Σ Z_j Z_j* and

    H₀(i,l)=exp(−|log p_i−log p_l|/2) Z(i,l).

This is positive by Schur multiplication. The kernel is a Gram matrix of normalized indicators of [0,p_i] in ordinary L². On the half of entries with p_i≤p_l the similarity factor is at most one and equals that kernel. Thus the restricted Hilbert–Schmidt error is at most 68e+5e. By Hermitian reflection the full error is at most √2·73e<110e. Consequently

    Tr(SHSH) ≥ −110e (2·3.5+110e) ≥ −900e

by comparison with the positive product trace for H₀. No triangular projection in trace norm is used.

## PG1862C · PROVED · Purity law
Put ρ=4Y, a density derived from a chosen optimal classifier. It is not the input reference. Then

    12/5 − C ≥ (Tr ρ² / 3000)².

Indeed Tr H²−Tr J²=4 Tr K₁K₂ and Tr J²=(261 Tr(SHSH)+180 Tr H²)/49. Hence

    131 Tr H² ≤ (49·2400+261·900)e < 131·3000e.

The reverse triangle inequality gives ||H||₂≥4||Y||₂. For e>1/100 the conclusion follows directly from Tr ρ²≤1. Thus in common dimension m the gap is at least 1/(3000m)² even with arbitrarily ill-conditioned densities. More intrinsically any sequence approaching the endpoint must have effective rank 1/Tr ρ² tending to infinity for every choice of optimal classifier. Appending an irrelevant mixed spectator can dilute purity, so the condition is necessary only.

## PG1862D · PROVED · Type I extension
The same estimate holds for faithful normal diagonal stars over B(K) with finite separate scores on separable K, even when K is infinite dimensional. Here P and Q_j are faithful trace-class blocks. Use their respective eigenbases. The ideal score columns are the completion of bounded upper blocks x in the two norms of x√Q_j and √P x. In coordinates A=x√Q_j this completion is exactly the weighted square-summable matrices with weights 1+p_i/q_l, by finite rectangular truncation. Thus A_j and Z_j exist with the stated Hilbert–Schmidt norms. The bottom classifiers act on A_j A_j* and Helstrom projections still exist by spectral calculus.

All trials at fixed invertible allocation extend by continuity from finite rectangular matrices in this graph norm. The score gradient formula in A is now a graph-dual identity, obtained by Riesz representation on the closed graph in the displayed two-component norm. Test on individual matrix units. The resulting similarity formula is entrywise only. For further detail, multiplication by A_j* in each fixed entry is justified by first summing over finitely many bottom indices. On the scaled side the sums converge by row Schwarz for Z_j and W_j, and on the ordinary side by row Schwarz for A_j, D_j A_j and E_j^(−1/2)V_j. This avoids a domain assertion about R_j A_j itself.

To cancel similarities in B sum the entry products (K₁−F₁)(i,l)(K₂−F₂)(l,i). Both arrays defining this trace and their descaled counterparts are Hilbert–Schmidt so absolute convergence follows by Schwarz. The factors cancel entry by entry. The Schur argument extends by finite compressions, and the remaining trace inequalities are unchanged. Thus a single such infinite type I model also has strictly positive gap. General type III algebras need a different substitute for this purity test. No dimension-free constant follows.
