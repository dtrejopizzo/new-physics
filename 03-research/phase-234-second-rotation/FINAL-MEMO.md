# CLOSED · Two independent rotations

## Record check

[233-1](../phase-233-global-switch/FINAL-MEMO.md) reopens with a second independent rotation. Use [ACP1](../phase-226-channel-polar/FINAL-MEMO.md) and [CSP1](../phase-232-central-spectrum/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## IBR1 · PROVED · Exact all-sender score

Keep the ACP1 ideal uniform phase trial, two signal copies, two pilots, two independent reference pairs of coherence b in [0,1/2], one fixed-charge qubit link and unrestricted local number-conserving processing. Normalize the mean cosine by 1/(2√2). Write k=2b², K=k², p=1/4+K, m=1/4−K. Choose failed-sector polar unitaries X and passing unitary with zero diagonal blocks and upper and lower blocks respectively

    xI+i√(1−x²)n·σ,    yI+i√(1−y²)q·σ,

for x,y in [0,1], real unit axes n,q and Pauli vector σ. At y=0 and q along X the lower block is iX. Restoring X instead gives the separate GSW1 comparison for n along Z. Relative phases matter because the failed sectors also contribute.

ACP1 gives W with off-diagonal blocks B=wI+i l n·σ and C=vI+i j q·σ, where w=m+px, v=m+py, l=k√(1−x²), j=k√(1−y²). Put L=w²+l², H=v²+j², a=1−(n·q)². The optimized score is

    p+m max(x,y) + √[(L+H+√((L−H)²+4l²j²a))/2].

Indeed each failure matrix has off-diagonal entries (p+mx)/2 and (p+my)/2, whose larger entry attains its norm on orthogonal basis vectors. For the pass term use CSP1 concavity in the center state on message and reference with reference marginal I/2. Orthogonally flagged local purifications and outer columns realize mixtures, compressible to twelve environment dimensions. Message Z negates W, absorbed by negating both outer columns, so average to diagonal blocks (I±T)/4. Complex conjugation followed by reference Y fixes W since Y conjugate(σ) Y=−σ componentwise. This operation on all columns and reference indices preserves the real pairing and averaging removes the traceless part of Hermitian T. Message X combined with a reference half turn perpendicular to both axes takes W to its adjoint, preserving the objective by exchanging outer columns. This negates scalar T. Thus I/4 is optimal.

The center projections in ACP1 vanish by block off-diagonality. Tracing the message in W W*, W* W and W² gives the slice Gram diagonal blocks (L+H)I/2 and cross block (BC+CB)/2 up to transpose. The latter equals, before transpose,

    (wv−lj n·q)I+i(wj q+vl n)·σ.

Both squared singular values equal LH−l²j²a. The Gram eigenvalues are (L+H)/2 ± √(LH−l²j²a), each twice. Summing square roots and dividing by 2√2 proves the formula. Perpendicular axes maximize it.

## IBR2 · PROVED · Sharp switch and cubic onset

Order x≥y by symmetry. Set d=1−x, e=1−y and D=(1/2+md)². The radical contribution is the square root of the larger eigenvalue of the matrix with diagonal L,H and off-diagonal lj√a. Direct expansion gives

    D−L=2md,    D−H=m(d+e)(1−m(e−d)).

Both are nonnegative. Strict improvement over one thus requires and suffices that F=l²j²a−(D−L)(D−H)>0. At d=0 the score is one. At m=0 perpendicular axes and x=y=0 give strict gain. Otherwise optimize a=1 and take d>0. With α=2K²/m²−1,

    F/(2m²de)=(1+α)(1−d/2)(1−e/2)−(1+d/e)(1−m(e−d)).

For α≤0 this is nonpositive since m≤1/4. For α>0 take d=e² and send e down to zero to obtain limit α. Hence the sharp switch is b=((√2−1)/16)^(1/4), also for the union with GSW1 by its higher switch. The [exact check](checks/rotation.py) brackets it between 0.401121631461 and 0.401121631462. At b=.41, x=.99, y=.85 and perpendicular axes the score lies between 1.000470779659 and 1.000470779660 while GSW1 peaks at one.

As α decreases to zero from above, the displayed quotient is at most α−e/4−3d/(4e). Thus gain requires e≤4α and d≤4αe/3. With ordered eigenvalues λ₊,λ₋ the excess equals

    F / [(D−λ₋)(√λ₊+√D)].

Here D−λ₋≥D−H≥3me/4, giving O(α³). Conversely e=α/4 and d=e² give quotient at least α−(1+α)(d+e)/2−e ≥ α/2 for sufficiently small α. Then D−λ₋=O(e) by the diagonal differences and lj≤2K√(de). The other denominator factor stays bounded. This gives matching order α³, equivalently cubic in b minus the switch by the positive finite derivative there.

## OPEN

Allow independent scalar phases multiplying the blocks. The symmetry proof may fail. Neither unrestricted optimality nor hardware feasibility follows.
