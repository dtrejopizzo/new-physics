# CLOSED · Local recovery geometry beyond isotropy

## Record check

[955-1](../phase-955-isotropic-query-recovery/FINAL-MEMO.md) gave a frame norm bound. Here the extremal variance of the actual sign guesses replaces that relaxation. [Design](DESIGN.md), [metadata](bibliography/), [exact control](checks/curvature.py), [receipt](experiments/curvature.txt). Independent priority and upstream proof review pending.

## ARC1 · PROVED · Exact variance parameter

Use the fixed faithful memory, tracial trusted qubit and arbitrary inclusion of [953](../phase-953-general-modular-recovery/FINAL-MEMO.md). Ask one of finitely many spin questions along unit vectors n_j with positive weights w_j summing to one. Let R(t) be the infimum over instances of the best common worst root fidelity at delayed bias at least t. The squared frontier is R(t)². Define

    M = Σ w_j n_j n_j^T,
    V = max Σ_ij w_i w_j (n_i·n_j) G_ij,   G real positive semidefinite, diag G=1.

For the score S=Σ w_j (n_j·σ) tensor U_j with optimal sign symmetries as in 942, the reference mean is zero and the second moment is bounded by V. Indeed G_ij=Re ψ(U_i U_j) is a Gram matrix for memory reference ψ. This bound over signs is sharp already on a visible qubit.

To prove sharpness write G as the Gram matrix of real unit vectors u_j in a common finite space. The objective is the squared Frobenius norm of L=Σ w_j n_j u_j^T. Taking its dual norm and exchanging two maxima gives

    √V = max_{H≥0, Tr H=1} Σ w_j √(n_j^T H n_j)

over real 3 by 3 H. Indeed maximize first over u_j for a fixed Frobenius-unit matrix D paired with L. The answer is Σ w_j ||D^T n_j|| and H=DD^T. Padding the Gram vectors to at least three coordinates permits every H. Taking D=√H in three dimensions therefore suffices, with arbitrary unit choices on zero terms. Use these maximizing u_j as Pauli directions on the visible qubit. The resulting S is locally Bell diagonal by signed singular value decomposition of L as in FME1. Its four eigenvalues z_i have mean zero, mean square V and |z_i|≤1. No simultaneous measurability of the delayed sign choices is imposed.

Taking u_j=n_j gives Tr M²≤V. Scalar Jensen on the dual formula gives V≤||M||. Thus V≥1/3 with equality exactly for isotropic designs M=I/3, since Tr M=1.

## ARC2 · PROVED · Sharp local coefficient with explicit errors

For 0≤t≤V/2,

    1/2 + 3t²/(16V) − t³/(32V²) ≤ R(t)
    R(t) ≤ 1/2 + 3t²/(16V) + 3t³/(32V²).

For the lower bound take the product-reference spectral law Q of S. The measured tangent argument of GMR2 with a=1/2 and b=t/(4V) gives

    f ≥ (3/2)(a+bt) − 2 ∫ (a+bs)_+³ dQ(s).

Here b≤1/8 so the positive part never clips. Use zero mean, second moment ≤V and third moment ≤V by s³≤s². Expansion gives the first inequality.

For the upper bound use the four Bell eigenvectors from ARC1 with proportions p_i=(1+t z_i/V)/4. These are positive, normalized and have score t for the chosen guesses. The optimal bias may be larger, which is admissible. The hidden permutation converse CRF3 bounds the root value by Σ p_i^(3/2). For irrational proportions first increase t slightly while keeping it below V, then approximate by rational probabilities retaining strict feasibility and take the limit. Apply Taylor expansion of (1+x)^(3/2) at zero with quadratic coefficient 3/8. On |x|≤1/2 the third derivative has modulus at most 3√2/4, giving remainder ≤√2 |x|³/8. Averaging at x=t z_i/V and multiplying by 1/2 yields the bound since the mean absolute cube of z is at most V and √2/16≤3/32.

Consequently the exact limit of (R(t)²−1/4)/t² as t decreases to zero is 3/(16V). Isotropic designs uniquely maximize this coefficient as a class. This does not prove global optimality at all scores. At V=1/3 the coefficient 9/16 agrees with the expansion of IQR1.

## ARC3 · NO-GO · Identical second-order frame, unequal recovery

Use orthogonal x,y,z axes with weights 1/2,1/4,1/4. Compare three equally weighted directions

    (1, cos θ, sin θ)/√2,     θ=0, 2π/3, 4π/3.

Both give M=diag(1/2,1/4,1/4) by the trigonometric sums. In the first case only diagonal terms survive in ARC1 so V=3/8. In the second every pairwise dot product off the diagonal equals 1/4. All entries of G are at most one, and taking every u_j equal realizes V=1/2.

At t=1/10 (55 percent success threshold) ARC2 gives orthogonal root at least 4543/9000 and tilted root at most 4033/8000. The squared frontier gap is at least 3414127/5184000000 by the exact control. This separates worst-case guarantees, not observed performance of a particular receiver. It does not refute the isotropic theorem. The full weighted frame operator fails to determine the anisotropic frontier even in three questions.

Next test whether V and the frame together suffice at higher order by resolving the third score moment on the variance-maximizing face. Keep physical and calibration gates open.
