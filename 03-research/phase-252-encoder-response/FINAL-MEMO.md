# CLOSED · Irreversible encoding at fixed readout

## Record check

[251-1](../phase-251-reflection-envelope/FINAL-MEMO.md) reopens by optimizing every encoder, retaining only a fixed detector in the first step. Use [MAL2](../phase-244-memory-algebra/FINAL-MEMO.md) and [EPL1](../phase-246-effective-plateau/FINAL-MEMO.md) for the cut and input coordinates. [Search](bibliography/). Priority OPEN.

## ENR1 · PROVED · Exact encoder support for any fixed decoder

Keep b=1/2, conditional pre-pilot cosine, arbitrary signal-to-memory channel before D_v and a fixed paired POVM afterward. Let X,Y be the two Hermitian first-moment coordinates of that POVM pulled back through D_v (sum of effects weighted by the cosine and sine of their labels). For any memory density matrix ρ take the two by two complex covariance Gram matrix

    G_ij = tr ρ (X_i−μ_i I)(X_j−μ_j I),    μ_i=tr ρ X_i,    (X₁,X₂)=(X,Y).

The optimal score over all encoders equals

    max_ρ (tr √G)/2.

Indeed in the middle, even and imaginary odd signal basis the two input quadratures have only middle-to-outer entries and their adjoints of magnitude 1/4, with positive sign by orientation. Dilate the channel by stacking its Kraus matrices into an isometry with columns h,e,w in that order. The score is Re(〈e,Xh〉+〈w,Yh〉)/2 with identity on the environment. Project the two target columns off h. Their Gram matrix is G for the reduced state of h. Singular value decomposition maximizes the real pairing at the trace norm over orthonormal outer columns, with completion on kernels. Every ρ admits such a purification, and the environment can be discarded before storage. For a unitary qutrit encoder the same formula holds with ρ restricted to pure states because the two-dimensional orthogonal complement suffices. Mixing unitary channels cannot improve their optimum by linearity.

## ENR2 · PROVED · Parity reduction without assuming encoder symmetry

Suppose in storage parity coordinates (first, symmetric, antisymmetric) X has even block A and odd scalar c, and Y has only an even-to-odd column g and its adjoint. Diagonalize A with eigenvalues l₁,l₂ and use the same coordinates for g. The optimum is half the maximum over probability triples (p,q,t) of

    √[p l₁²+q l₂²+t c²−(p l₁+q l₂+t c)²]
    + √[(|g₁|√p+|g₂|√q)²+t‖g‖²].

For any center with those populations the first variance is fixed. The second is bounded by the second radicand by dropping the mean and using positivity of the even block. The trace of the square root is bounded by the sum of the two standard deviations since det G≤G₁₁G₂₂. All bounds are attained by taking an even rank-one block with amplitudes of moduli √p,√q aligned with g and an incoherent odd population t. Then Y has zero mean and both cross moments vanish. In particular nothing requires t=0.

## ENR3 · PROVED · Strict separation for one receiver and a family exclusion

Consider a fixed square decoder. Write P₀,P₊,P₋ for the three parity basis projections and J for the swap between the last two basis vectors, zero on the first. For a,b in [0,1] use effects

    +E: (1−a)P₀/2 + bP₊,      −E: (1+a)P₀/2 + bP₋,
    ±W: (1−b)(P₊+P₋ ± J)/2.

These positive effects sum to identity. J is diagonal in the original storage basis while P₊−P₋ is purely off diagonal there. Hence X=diag(−a,vb,−vb) and Y=(1−b)J. For a≥d=vb>0 put B=a²−d² and w=1−b. By ENR2 the optimum is half the maximum over 0≤p≤1 of

    √[d²+Bp−max(0,ap−d(1−p))²] + w√(1−p).

Indeed the last two populations can minimize the absolute mean without affecting the second radicand.

At a=3/5,b=3/10,v=1 the unique optimum has probabilities (8/57,65/114,11/38). Dropping the squared mean penalty gives a strictly concave upper bound whose stationary point satisfies B²(1−p)=w²(d²+Bp). The [check](checks/response.py) verifies that the stated probabilities attain it at zero mean. Both last populations are strictly positive. For a pure center let z be the product of the conjugate second amplitude and third amplitude. Zero Y mean requires Re z=0 and the vanishing cross moment requires Im z=0 since 〈XY〉=2i d w Im z. This contradicts |z|>0. Compactness gives a strict gap against all unitary encoders, persisting by continuity also for some v<1. A rank-two center realizes the optimum by ENR2. No extra resource crosses the cut.

Nevertheless this entire family cannot beat C=3√3/8. For fixed v the optimized score is convex in (a,b) as a supremum of affine payoffs. At b=1 only one quadrature survives, with score at most 1/2 by ENR1 and ‖X‖≤1. At (0,0) the same holds for Y. At (1,0) the formula by direct variance maximization gives (1+√p)√(1−p)/2, maximized at p=1/4 with value C. Convex interpolation proves the bound.

## OPEN

The unitary restriction is unsafe for fixed receivers. It remains possible that a different unitary strategy matches the unrestricted global optimum. Use ENR2 on parity detectors with a tilted even block and variable fourth effect, or ENR1 without parity. Priority and hardware realization remain open.
