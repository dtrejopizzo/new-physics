# CLOSED · Exact finite-bias volume law

## Record check

[958-1](../phase-958-cyclic-cubic-frontier/FINAL-MEMO.md) controlled alternating volume only on the variance-maximizing face. We instead use two maps into the same three-dimensional row space. [Design](DESIGN.md), [metadata](bibliography/). Analytic proof. Priority and independent audit pending.

## FVL1 · PROVED · Statement

Use the finite weighted list of trusted spin axes of [956](../phase-956-anisotropic-recovery-curvature/FINAL-MEMO.md), arbitrary accessible memory inclusion, fixed faithful memory marginal and tracial trusted qubit. R(t) is the infimum over instances with delayed prediction bias at least t of the optimal common worst root fidelity. Set A_ij=w_j n_ji with three rows. For 0≤r≤1 maximize

    v + 2r D,    v=Tr Q,    D=√det Q,
    Q=A G Aᵀ,    G real positive semidefinite, G_jj≤1.

For any maximizer define

    t(r) = (2r v + 6r² D)/(1+r² v),
    R(t(r)) = (1+3r² v+6r³ D)/(2(1+r² v)^(3/2)).

The second equation is exact. The curve covers every t from zero to t(1), with t(1)≥1/2. Thus every spin list admits a visible-qubit adverse construction through at least 75 percent prediction success. This is an infimum over families. The hidden memory need not be a qubit. Nothing is claimed here about all higher biases.

## FVL2 · PROVED · Exact reduction of the cubic support function

Keep the real Gram space, k and alternating τ of CCF2. Write u_j for the class of U_j, L_i for the class of B_i, and Q for their three-row Gram matrix. The score moments are v=Tr Q and m=−6τ(L_1,L_2,L_3). We show that the supremum of v+r m/3 is exactly the displayed maximum.

All feasible Q can be realized as row Grams of vectors in the real three-ball. Indeed project any representing vectors onto the span of the three rows. This leaves the rows fixed and cannot increase lengths. Using these projected vectors as Pauli coefficients gives contractions, valid sign guesses by effects (I±U_j)/2. Orient the coordinates so the row determinant is nonpositive. With tracial visible qubit this gives m=6D. Even if one insists on unit vectors, the objective in three-ball coordinates is squared Frobenius norm plus 2r times absolute determinant. In each vector separately the determinant is affine by rank-one variation and the squared norm strictly convex since w_j>0. A maximizing tuple therefore uses only unit vectors.

For the reverse direction take arbitrary memory. If the rows are dependent, m=0. Otherwise choose orthonormal e_1,e_2,e_3 in their span and write c=τ(e_1,e_2,e_3). If |c|≤1 then m≤6D. If |c|>1 define instead

    v_j = (τ(u_j,e_2,e_3), τ(e_1,u_j,e_3), τ(e_1,e_2,u_j)).

Each v_j has Euclidean norm at most one. Its dot product with any unit direction is τ(u_j,f,g) for oriented orthonormal f,g in the row space perpendicular to that direction, by the three-dimensional cross product identity. Cycle u_j to the middle and apply CCF2 with the original symmetry of operator norm one. The rows built from v_j are c times the coordinates of the old rows by linearity. Their squared norm and volume are c²v and |c|³D, dominating v and |m|/6 respectively. Thus no larger memory improves the support function, even away from the maximizing face. This compares the sandwiched moments, not arbitrary raw moments.

## FVL3 · PROVED · Compatibility of the optimized moments

The feasible Q form a compact convex set. At each r>0 all maximizers have the same v and D. Suppose instead two maximizing matrices have different traces. Then their determinants are oppositely ordered. Their difference must be indefinite since determinant is monotone on the positive cone in Loewner order. At least one matrix is positive definite, hence the open segment Q_s is positive definite. For the difference H, put K=Q_s^(−1/2) H Q_s^(−1/2). Differentiating the determinant gives

    D''(s)=D(s)[(Tr K)²−2 Tr(K²)]/4 < 0.

Indeed K has both signs. The sign group contributing the larger absolute sum has at most two entries, and the opposite group strictly reduces that sum in absolute value. Cauchy–Schwarz gives the strict inequality. Strict concavity on this segment contradicts maximality. Equal traces immediately force equal volumes. Compactness now gives continuity of these two values for r>0 by subsequences. At zero only the maximal trace enters the formula and the curve is continuous by boundedness.

At r=1 the maximum v+2D is at least V≥1/3 by ARC1. Hence 3v+12D≥1, giving t(1)≥1/2. The intermediate value theorem suffices. No uniqueness of the optimizing vectors or of the inverse parameter is needed.

## FVL4 · PROVED · Matching operational bounds

For the chosen optimum set a=1/(2√(1+r²v)), b=ra. Since r≤1 and every score has spectrum in [−1,1], aI+bS is positive. The general Young tangent of CCF2 applies to these a,b by the same Hölder proof. The channel of [953](../phase-953-general-modular-recovery/FINAL-MEMO.md) therefore gives, at threshold t(r),

    f ≥ (3/2)(a+b t(r)) − 2[a³+3ab² v+6b³ D].

Here the worst cubic expression is exactly FVL2 because b/a=r. The result simplifies to the claimed R.

Conversely use the optimizing qubit score from FVL2. It has a maximally entangled eigenbasis by the real signed singular value decomposition of its Pauli correlation matrix. Its four eigenvalues z_i have mean zero, second moment v and third moment 6D. Set

    p_i=(a+b z_i)².

Their sum is one, their score is t(r), and Σ p_i^(3/2) gives the claimed R. Thus t(r)≤1. Equality would require a unit eigenvalue and every eigenvalue below one to be a zero of the affine function. This requires r=1 and spectrum entirely ±1, with equal multiplicities by zero trace. In that case use exactly uniform probabilities on the positive pair, giving t=1. In all other cases rational approximation at a fixed threshold is justified as follows. When t(r)<1 the largest eigenvalue exceeds the threshold unless all supported eigenvalues equal that maximum. In the latter case the probabilities are uniform on the top eigenspace and rational. Otherwise add arbitrarily small mass toward a top eigenvector before rational approximation. The [945 hidden permutation converse](../phase-945-centralizer-fidelity/FINAL-MEMO.md) applies unchanged. It requires only a maximally entangled basis and sufficient achieved score, not that the chosen guesses are known to be optimal.

## Checks and limits

For a single axis v=1,D=0 and the branch reaches one. For two perpendicular equally likely axes v=1/2,D=0, giving t(1)=2/3 as in CRF1. For equally weighted orthogonal X,Y,Z the variance is 1/3 and D=1/27 by Hadamard, so t(1)=2/3 and the spectrum (1,−1/3,−1/3,−1/3) reproduces IQR1 on the covered interval. These checks do not replace the dimension-independent proof.

Next determine whether clipping the tangent beyond r=1 creates a genuine higher-dimensional advantage. The finite-bias law concerns abstract recovery and leaves calibration, interacting dynamics and physical realization open.
