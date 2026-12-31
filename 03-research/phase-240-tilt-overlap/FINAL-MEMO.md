# CLOSED · The asymmetric outer bound loses at least order d

## Record check

[239-1](../phase-239-tilted-flags/FINAL-MEMO.md) reopens with the common center and all outer slices. Use [OGE1](../phase-238-outer-envelope/FINAL-MEMO.md) and TFL1–2 notation. [Search](bibliography/). Priority OPEN.

## TOV1 · PROVED · Uniform mismatch at the gain scale

Keep the ideal ACP1 trial with zero message partial trace of the passing unitary and arbitrary failed flags. On any compact b interval inside (0,1/2), there exist positive constants ε,c such that for settings scoring above one with 0<d/e<ε, the pass contribution is at most

    √λ + m − c d,

where λ is the TFL2 squared outer bound before adding the failed flags. Constants need not be effective. This statement concerns normalized cosine score.

**Proof.** Otherwise take a sequence of advantages with d/e tending to zero and pass deficit o(d). Use unit reference axes n,q, Pauli matrices N,R along them, s=|n×q| and F along their normalized cross product. TFL2 forces s bounded below since 2K²s²>m³. Write

    B=A(px I+i l N), C=D(py I+i j R),
    l=k√(d(2−d)), j=k√(e(2−e)),

where A,D are phases. Use reference-by-environment matrices a_i,f_i for the two outer vectors as in OGE1 but scaled by √2 so the stacked arrays M_i=[a_i;f_i] obey M₀M₀*+M₁M₁*=I. All matrix error estimates are in Frobenius norm. Put t=√(d/e).

Let g be the unscaled normalized-vector pairing argument for (B,C), and g_V for a local failure unitary V. The common center h has norm one. The pass score is the real pairing with g plus m/2 times each local pairing. Since ‖g‖≤√λ and ‖g_V‖=1, the assumed deficit implies

    λ−‖g‖²=o(d),   g−√λ h=o(√d),   g_V−h=o(√d)

by expanding squared distances. Also √λ=p+O(d) by TFL2 and the gain requirement.

In OGE1 the Gram difference has diagonal blocks −ΔI,ΔI and upper cross block E, where

    Δ=L−H=m²(e−d)(2−e−d), E=[C*,B*]=2i conjugate(AD) l j s F.

Thus Δ is comparable to e. Its eigenvalues are ±z with z=√(Δ²+4l²j²s²). Write Π± for the spectral projections. The exact lost squared norm times four is

    z (‖Π− M₀‖² + ‖Π+ M₁‖²),

by the trace expression in OGE1. Hence both wrong components are o(t). The positive eigenspace has upper coordinate E times the lower divided by z+Δ, and the negative one has lower coordinate −E* times the upper divided by z+Δ. Consequently

    a₀=O(t),   f₁=i AD τ F a₁+o(t),   τ=2l j s/(z+Δ),

with τ comparable to t. Also a₁a₁* and f₀f₀* tend to I by the isometry conditions.

The diagonal entries of each V are O(t) by the TFL1 penalty and the TFL2 excess bound O(d), since e−d is comparable to e. Write V with top row (v,b₁) and bottom left entry b₂. The lower component of h thus differs by o(1) from conjugate(b₁) f₀/√2 in the same scaled array convention, by the local pairing. Center orthogonality to the first outer isometry and a₀=O(t) imply a₁ f₀*=o(1), since |b₁| tends to one.

Now compare the upper components of g and p g_V. Setting u=Apx−p b₁ and w=conjugate(D)py−p conjugate(b₂) gives

    (uI+i A l N)a₁ + (wI−i conjugate(D) j R)f₁
       − p v a₀ − p conjugate(v) f₀ = o(√d).

Use R F=i G with G the Pauli matrix along q×(n×q)/s, whose dot product with n equals s. Substitution yields

    [uI+i A(l N+j τ G)+i AD τ w F] a₁ − p conjugate(v) f₀ = o(H₀),
    H₀=√d+|u|+t|w|+|v|.

Indeed j t=O(√d) and the discarded diagonal term costs O(t|v|). The two row families are asymptotically orthonormal, so the bracket and v must separately be o(H₀) by right multiplication by their adjoints' corresponding row bases. Taking scalar and F coefficients gives u,t|w|=o(H₀). But the N coefficient has modulus l+j τ s≥l, comparable from below to √d. This contradicts the definition of H₀. The [sign check](checks/overlap.py) tests the constructive term for perpendicular axes. The argument also covers e bounded away from zero.

## TOV2 · PROVED · Strict separation

Let b₀ be the perpendicular root 2K²=m³ of TFL2. There exists δ>0 with no advantage for b≤b₀+δ in this entire passing-traceless class. Otherwise a sequence approaching b₀ from above has G=2K²s²−m³ tending to zero, d/e tending to zero, and available excess at most d G/(2pm²)=o(d) by TFL2. This contradicts TOV1. Below and at the root TFL2 already excludes advantage.

## OPEN

No numerical δ is certified. The exact switch with tilted flags and the effect of nonzero passing partial trace remain unresolved. Seek a finite-displacement estimate using the two complementary graph projections.
