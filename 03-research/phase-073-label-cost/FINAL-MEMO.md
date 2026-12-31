# CLOSED · Exact angular price at one qubit

## Record check

[Design](DESIGN.md), [antecedents](bibliography/), [HM3](../phase-072-hybrid-memory/FINAL-MEMO.md). The resource change is a hard cap L on classical values across the disclosure time. Only the encoder sees the central coordinate. There is no other side channel.

## LC1 · PROVED

Let t be uniform on [0,w] in radians, 0 < w <= pi/2 (w=1 in HM3). Write S(u)=Z cos u + X sin u for Pauli matrices Z,X. With equal question and sign probabilities the qubit states at t are

    (I + sign r S_i(t))/2,   S_1(t)=S(0), S_2(t)=S(2t),   0<r<1.

The index i is disclosed after compression. On the input algebra of essentially bounded matrix fields the optimal sign success with one qubit and L >= 1 classical labels is

    1/2 + (r/2) sin(h)/h,     h = w/(2L).

### All-instrument bound

Fix any encoder. For each label j and question i the decoder is a self-adjoint contraction D_ji (difference of the two outcome effects). A linear functional on this interval is maximized by a reflection, by diagonalizing its Hermitian coefficient and taking eigenvalue signs, assigning either sign on the kernel. Thus we can bound the optimum using only reflections, including ±I.

The Heisenberg branches T_j map M_2 to matrix fields with sum T_j(I)=I. They give pointwise completely positive maps almost everywhere since their finitely many Choi matrix fields are positive almost everywhere. Evaluate at t and suppress this argument. Direct averaging over signs gives success

    1/2 + (r/8) sum_ji Tr[S_i T_j(D_ji)].

For the Schrödinger adjoint of each branch let C_j be its Choi matrix in input-output order, using the unnormalized maximally entangled vector. It is positive, sum Tr C_j=2, and the sum for label j is Tr(C_j H_j) with

    H_j = S_1^T tensor D_j1 + S_2^T tensor D_j2.

If both reflections are traceless, their Bloch vectors have angle 2s_j in [0,pi]. Squaring H_j gives 2I plus U tensor V and its adjoint, where U=S_1^T S_2^T and V=D_j1 D_j2 have eigenvalues exp(±2it) and exp(±2is_j) by the Pauli product rule. Hence its norm is 2 max(|cos(t-s_j)|,|cos(t+s_j)|)=2 cos(t-s_j), since the difference of the squared cosines is sin(2t) sin(2s_j) >= 0. When at least one reflection is scalar, simultaneous diagonalization bounds the norm by 2 max(cos t,sin t) from the two possible signed sums. These estimates allow label probabilities to depend arbitrarily on the state.

Let delta(t) be distance to the nearest available centre, assigning one centre s_j to a traceless pair and both endpoints 0,pi/2 to a scalar-containing pair. The trace budget gives success at most 1/2 + (r/2) cos delta(t). Within [0,w] each ordinary centre covers length at most 2x at radius x, and both endpoints together cover at most 2x. Thus

    Prob(delta <= x) <= min(1, 2L x/w).

Using 1-cos delta = integral from 0 to delta of sin x dx and nonnegativity up to pi/2, the mean cosine is at most

    1 - integral from 0 to h of (1-x/h) sin x dx = sin(h)/h.

This also controls shared independent randomness by averaging deterministic protocols.

### Match and limit

Divide [0,w] into L equal intervals with centres s_j. At t in cell j send j and rotate the qubit about Y by angle -t, so the axes are S(-t), S(t). After disclosure measure S(-s_j) or S(s_j). This is a measurable unitary field with a deterministic central label, hence an allowed instrument. Both conditional sign successes equal 1/2 + (r/2) cos(t-s_j). Cell integration gives equality. At L=1 no label is needed, but the encoder still uses t. For all these widths the advance-disclosure deficit differs from r w²/(48 L²) by at most r h⁴/240 by Taylor's theorem for sine. The exact cost is strictly positive for every finite L.

## LC2 · PROVED · Which preparation data survive?

Given the central coordinate, the tracial preparation Gram matrix of the two centered axes has diagonal one and off-diagonal cos(2t). Thus the labelled Gram field determines t by half the inverse cosine. The minimum over qubit preparations of the sum of the two variances is 1 - |cos(2t)|. Indeed one subtracts from 2 the maximum squared projection sum over the Bloch ball, the largest eigenvalue of the sum of the two axis outer products. The nonzero eigenvalues agree with those of the two-vector Gram matrix. Equality requires a unit Bloch vector in the top eigenspace, including the degenerate orthogonal case.

The unlabelled tracial Gram matrix alone fails. Replace the angle by the constant t_0 with cos(2t_0)=sin(2w)/(2w), retaining the same centre algebra and uniform measure. The global Gram matrices agree. One stored qubit with no label now reaches full success by measuring the requested fixed axis. In the varying model LC1 forbids this. Even the full distribution of minimum variance sums need not determine cost outside the uniform family. Compare constant t=pi/8 with an equal split between pi/8 and 3pi/8. The variance minima agree everywhere, but the second model requires two labels for exact retention. With one label the traceless norm bound averages to at most cos(pi/8) by the cosine addition formula and the scalar bound is identical. Rotation to a common midpoint attains that cosine. Thus orientation information lost by the absolute value can matter.

## Scope

The width extension and equal-minimum counterpair are post-design analytic controls. This is a continuum central field with arbitrary coherent control. It is neither a chiral propagation model nor a bandwidth certificate. Next determine how the preparation structure enters beyond central mixtures, using the standard-form action of the commutant or a physically embedded CAR inclusion.
