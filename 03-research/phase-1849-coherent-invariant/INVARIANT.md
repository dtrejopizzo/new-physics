# A two-transition invariant
## Record check
[Design](DESIGN.md), [sources](bibliography/), [1847](../phase-1847-angle-law/ANGLES.md), [1848](../phase-1848-coherent-branches/COHERENCE.md). Reopen 1848-1,2,5. First optimize local classical Fisher information. Then require bounded reports and equal errors separately in the physical branch model.

## CI1849A · PROVED · A general transition law
Fix finite complex spaces C (common) and E (rare), densities P,Q strictly positive on them, and arbitrary maps A_j:E→C, j=1,2. For 0<ε<1 take the block state (1−ε)P ⊕ εQ. Hermitian velocities have zero diagonal blocks and upper blocks √P A_j/2. These are valid local affine directions for every positive ε, with no uniform neighborhood assumed. Let I_ε be the supremum of summed classical Fisher informations of one POVM at this state. Define

    S=A₁* A₁ + A₂* A₂,
    Z=A₁* A₁ − A₂* A₂ + i(A₁* A₂ + A₂* A₁),
    H=(Tr S + ||Z||₁)/2.

Then I_ε→H as ε decreases to zero. No rank bound other than fixed finite dimensions is used. Weights can be incorporated by multiplying the two links by square roots of weights. This is not an assertion about assigning bounded reports in all models.

For a rank-one effect vector (u,z), put h=√P u. Its two signed derivatives are Re⟨h,A_j z⟩ and its probability is (1−ε)||h||²+ε⟨z,Qz⟩. Dropping the rare contribution bounds its gain by 1/(1−ε) times the largest eigenvalue of the real Gram matrix of A₁z,A₂z. Indeed the two real projections have squared sum maximized along a top left singular vector in the realified space. That eigenvalue is

    g(z)=(⟨z,Sz⟩+|⟨z,Zz⟩|)/2.

Refining effects cannot lower Fisher information by Cauchy–Schwarz. For general outcome spaces take the matrix density against the trace measure, split by columns of its square root, and integrate the same argument. The rare vectors resolve identity. Their absolute diagonal sum for Z is ≤||Z||₁ since the sum or integral of their outer products times phases is a contraction by isometric compression of multiplication. Conversely choose an orthonormal eigenbasis of a unitary maximizing |Tr(U Z)| by polar decomposition (extend the polar isometry in finite dimension). This basis saturates the diagonal sum. Thus I_ε≤H/(1−ε).

For each such basis vector z_k choose a real-optimal unit vector h_k in C. Choose any fixed α>0 small enough that α² Σ |P^(−1/2) h_k⟩⟨P^(−1/2) h_k|≤I. Use pairs of effects with vectors (±α P^(−1/2)h_k,z_k)/√2, completing on C by the unused positive effect. Cross terms cancel. The summed gain is

    Σ g(z_k)/[1−ε+ε⟨z_k,Qz_k⟩/α²] ≥ H/(1−ε+ε||Q||/α²).

This proves the limit with explicit finite-ε control. The optimum uses a single record. No collective copies are used.

## CI1849B · PROVED · Basis invariance and information deficit
Put B_±=A₁±i A₂ and G_±=B_± B_±*. Then Z=B_−* B_+ and ||Z||₁=||√G_− √G_+||₁ by polar decomposition on the supports. This is root fidelity for unnormalized positive operators. It is invariant under independent common and rare basis changes. A real orthogonal change of question axes multiplies the two circular links by phases or interchanges them, also preserving H. For a single direction the proof of A with second link zero gives limiting optimum Tr A_j* A_j. Hence the limiting sum lost to the shared record is

    Tr S−H = (Tr S−||√G_− √G_+||₁)/2.

It vanishes exactly when G_−=G_+. Indeed the minimum over unitary U of ||√G_−−√G_+ U||₂² (Hilbert–Schmidt) is 2Tr S−2||√G_− √G_+||₁ by the same trace duality. Zero forces equal positive squares and conversely. This comparison uses the pair of transition derivatives, not the fidelity of two prepared hypotheses.

## CI1849C · PROVED · Arbitrary branch phase and visibility
Keep the preparation and dephasing construction of 1848A but take any fixed angle φ from 1847A. Use c₁=|+,0⟩, c₂=|−,0⟩, e₁=|+,1⟩, e₂=exp(−iφ)|−,1⟩ in the sum/difference basis. Write a=(1+λ)/2, b=(1−λ)/2, P=diag(a,b). The identity branch maps the three basis vectors to c₁,e₁,e₂. The phase-flipped branch maps them to c₂, exp(iφ)e₂, exp(−iφ)e₁. The output reference is qP ⊕ rI with q=1−2r. The two tangent upper blocks are v P M_j/2, v=1−r, where

    M₁=diag(1,exp(−iφ)),       M₂=[[0,1],[exp(iφ),0]].

Use A_j=√P M_j with an overall velocity factor v, ε=2r, Q=I/2. At b=0 remove the unused common coordinate. The trace Tr S is two and

    Z = λ diag(1,−1) + i [[0,h],[conj(h),0]],
    h=a+b exp(−2iφ),      d=|h|=√(1−(1−λ²)sin² φ).

The singular values are d±λ by squaring, with d≥λ. Hence H=1+d. This is a trace-norm description independent of the basis used for the calculation.

## CI1849D · PROVED · Bounded equal-risk attainment in the limit
The optimal worst squared noise J² for the two original transition observables satisfies

    v−v² L/q ≤ J² ≤ v−v² L²/(q L+2r),      L=(1+d)/2.

The first bound is the average-risk bound from A because optimal unrestricted report gains cannot exceed Fisher information. To prove the other, take θ with h exp(iθ)=d (any θ if d=0), and for s=±1 set

    z_s=(1,s exp(iθ))/√2,     n_s=(1,s)/√2,
    m_s=(M₁+s M₂)z_s/√2,     u_s=m_s/√2.

The real Gram of A_j z_s has diagonal 1/2 and off-diagonal s d/2. Thus ||√P m_s||²=L. The components of m_s have modulus at most one, its first entry is independent of s and the second changes sign. Hence Σ u_s u_s*≤I. Use the four rank-one vectors (±u_s,z_s)/√2 and complete on the common sector as in A. Each pair has total probability qL/2+r. The optimal reports are

    ± [v L/(qL+2r)] (1,s).

Indeed Re⟨√P u_s,A_j z_s⟩ is L/2 times the corresponding sign coordinate. The report magnitude is at most one since qL+2r−vL=r(2−L)≥0. The two gains coincide and equal v² L²/(qL+2r), proving the upper bound. At b=0 compress the construction onto reference support.

The bound width is 2r v² L/[q(qL+2r)]≤2r/q², uniform in λ and φ. Therefore

    lim J² = (1−√(1−(1−λ²) sin² φ))/2.

This gives 1847's homogeneous angle limit at λ=0, 1848's perpendicular limit at |sin φ|=1, and zero for full coherence or parallel questions. Purely changing the flag basis cannot change the result.

## CI1849E · NO-GO · The limiting scalar is not a finite-population law
Fix 0<d<1. Take λ=0 and cos φ=d versus λ=d and φ=π/2. The limiting scalar and preparation agree. At sufficiently small positive r the first has exact squared noise v−v² L by 1847 (full dephasing), and the second has v−v² L²/(qL+2r) by the corner regime of 1848C. The second exceeds the first by v² L·2r(1−L)/(qL+2r)>0. This also shows why D's finite bounds must be distinguished from its limit.

## CI1849F · PROVED · Diffuse observed labels
For an arbitrary probability label space with measurable λ,φ and constant r, take the direct integral of the experiment, with the label available in the measurement algebra. The lower and upper bounds of D integrate for the squared worst risk: the average lower bound is fiberwise after finite report rounding, and the equal-risk construction is measurable using a Borel phase choice and the positive completion effect. Its joint reports can include the label. Uniform width gives limiting J² equal to the expectation of (1−d)/2, without summing modes or requiring discrete labels. This covers a continuum of flags, not inaccessible coherent superpositions of different external labels.

## Check log
2026-12-31. The upper off-diagonal in C is a+b exp(−2iφ) from M₁* P M₂ plus its adjoint. A preliminary positive exponent conjugated this entry. Its modulus was unchanged, but the sign matters in the implementing basis of D. At θ chosen as above, Re(h exp(iθ))=d as required.
