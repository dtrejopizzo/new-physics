# CLOSED · Exact optimization over all off-diagonal late polar unitaries

## Record check

[237-1](../phase-237-common-polar/FINAL-MEMO.md) reopens by summing before optimizing the center. Use [ACP1](../phase-226-channel-polar/FINAL-MEMO.md) for the trial and [IBR1–2](../phase-234-second-rotation/FINAL-MEMO.md) for attainability. [BPH1](../phase-235-block-phases/FINAL-MEMO.md) rules out unconditional pointwise phase removal. [Search](bibliography/). Priority OPEN.

## OGE1 · PROVED · Two branches of the shared-center bound

Let W have zero message diagonal with upper and lower blocks B=bI+u n·σ and C=cI+v q·σ on a qubit reference. Scalars are complex, axes real unit vectors. Define

    B*B=L I+β·σ, C*C=H I+γ·σ,
    r=|γ−β|, z=√((H−L)²+4|uv|² |n×q|²).

The squared optimal ACP1 pass term is at most

    (L+H+max(r,z))/2.

**Proof.** For the same normalized vectorizations a,h,c₀ of the three sender isometries (write f=c₀ to avoid scalar and component ambiguity), the real pairing equals Re〈h,g〉 where

    √2 g = (B a₁+C* f₁, C a₀+B* f₀).

Subscripts now denote message components. This follows from moving W through the inner product in ACP1. With T=[C,B*], S=[B,C*], stack the coefficient arrays of a_i and f_i as in CPO1, scaling by √2. The two left Gram matrices sum to identity by orthonormality of the four outer columns, so denote them by P and I−P for i=0,1 respectively. Cauchy and maximization over all positive contractions give

    4‖g‖² = tr(S*S)+tr(P M) ≤ 2(L+H)+tr(M₊),
    M=T*T−S*S.

The last inequality follows in an eigenbasis of M. Normality of B,C gives diagonal blocks D=C*C−B*B and −D. The upper cross block is [C*,B*], a complex scalar times the Pauli matrix along n×q, of modulus w=2|uv||n×q|. Remove its phase by a block scalar conjugation. In group Pauli notation this yields

    M ≃ τ_z ⊗ ((H−L)I+(γ−β)·σ) + w τ_x ⊗ F,

where F is the unit transverse Pauli matrix when w>0. Since β,γ lie along n,q respectively, F anticommutes with (γ−β)·σ. Thus τ_z ⊗ (γ−β)·σ commutes with the remaining sum, whose square is z²I. For r>0 the two rank-two eigenspaces of the first operator each have zero trace of the remaining sum, by multiplying by their projections (I±τ_z ⊗ (γ−β)·σ/r)/2 and tracing. Hence the four eigenvalues are ±r±z with independent signs, also for r=0 by direct squaring and trace. The same proof works when w=0 by omitting that term. Consequently tr(M₊)=2 max(r,z), proving the result. The [check](checks/envelope.py) independently tests all four power sums on 81 exact examples.

## OGE2 · PROVED · Global phase removal above the benchmark

Retain the ACP1 uniform calibrated phase trial with two ideal signals, two pilots, two independent reference pairs of coherence b in [0,1/2], one fixed-charge qubit link and unrestricted allowed early processing. Normalize the cosine score by 1/(2√2). Require all late polar unitaries to be off diagonal in one common message basis. Both failure unitaries can have independent unit phases in each entry off the diagonal. Write k=2b², K=k², p=1/4+K, m=1/4−K.

Each passing block is an arbitrary two-dimensional unitary, hence has the form A(xI+i√(1−x²)n·σ) by removing a square root of its determinant and choosing the sign for nonnegative half trace. Use D,y,q for the other block. ACP1 gives

    B=b₀I+A(pxI+i l n·σ),  C=c₀I+D(pyI+i j q·σ),
    l=k√(1−x²), j=k√(1−y²), |b₀|,|c₀|≤m.

Indeed the failed unitaries enter with weights m/2 each. Each early failure has absolute off-diagonal entries at most (p+m max(x,y))/2 by the ACP1 row sum u²+v²=p/2 in its weight notation. Thus total failure contribution is at most p+m max(x,y)≤1/2.

* If r dominates, L+H+r≤L+|β|+H+|γ|=‖B‖²+‖C‖²≤1/2 since k≤p and m+p=1/2. Thus the total is at most one.
* If z dominates, the squared bound is the largest eigenvalue of the real matrix with diagonal L,H and off-diagonal lj|n×q|. Increase L,H to (m+px)²+l² and (m+py)²+j² by the triangle inequality. Eigenvalue monotonicity gives exactly the IBR1 squared pass value. Its failure bound is also attained there.

Thus every score above one is matched or exceeded with the same x,y and axes by zero phases and both failure unitaries X. This comparison need not hold below one. Since IBR1 attains one at x=1, the global maximum equals the IBR1 maximum, including the cubic onset and exact switch

    b* = ((√2−1)/16)^(1/4).

This closes the asymmetric limit as well as finite displacements. The [rational enclosure](../phase-234-second-rotation/checks/rotation.py) is 0.401121631461 < b* < 0.401121631462.

## OPEN

A general late unitary need not anticommute with a common message involution. Determine whether diagonal blocks can beat OGE2 under ACP1. No hardware or unrestricted optimum is asserted.
