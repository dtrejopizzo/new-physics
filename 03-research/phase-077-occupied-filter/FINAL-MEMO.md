# CLOSED · An occupied sea port can change the passive ceiling

## Record check

[Design](DESIGN.md), [sources](bibliography/), [PS1](../phase-076-passive-storage/FINAL-MEMO.md). Only the dephased ensemble is considered. Optimizing the passive benchmark itself tests a potential confounder for coherent advantages.

## OF1 · PROVED · Exact filter frontier

Use the BC1 countably many positive-band blocks with arbitrary positive summable probabilities p_j totaling one and 0<t_j<=pi/4. Conditional on block j, question i and sign, the normalized qubit states are (I ± r S_i)/2 with axes Z and S(2t_j). Put q_j=cos t_j and b_j=p_j(1-q_j). PS1 with the blocks reordered gives vacuum success

    1/2 + (r/2) [sum_j p_j q_j + max_j b_j].

The first term inside brackets uses purely classical answers. For a target j let b_* be the largest b_k for k distinct from j. Both maxima exist because b_j tends to zero.

Mix a chosen unit rail z of block j with an occupied sea orbital f by a real two-port unitary. The counted output is sqrt(a) f + sqrt(1-a) z, 0<=a<=1. The other output is sqrt(a) z - sqrt(1-a) f. If the excess occupies z, both outputs are filled by antisymmetry. For any orthogonal excess the count occurs with probability a and the excess remains. More precisely f wedge z becomes counted wedge other, while f wedge x for x orthogonal to both has click component sqrt(a) counted wedge x. Thus the click gives the target filter K=diag(1,sqrt(a)) in the basis z,z-perp, identifying the uncounted port with z. Retain this target qubit if present. For all other blocks the click weight is a and one counts them in their classical bisector bases.

With no click the uncounted port is certainly filled. Discard it and measure the orthogonal target rail. Its occupation identifies a rank-one target outcome with input effect (1-a)|z-perp><z-perp|. Otherwise the excess lies outside the target. Route the best distinct block to the two-mode memory and measure the remainder classically. The no-click weight outside the target is 1-a. At most two modes cross disclosure and the history is classical. These are one-body rotations, destructive counts and conditional routing.

The resulting optimal score within this architecture is

    1/2 + (r/2) [sum_k p_k q_k + max_{0<=a<=1} J_j(a)],
    J_j(a) = p_j F_j(a)/2 + (1-a)b_*,
    F_j(a) = sqrt(4a + (1-a)^2 q_j²) - (1+a)q_j.

To verify direction optimality let d be the Bloch vector of z, and n_1,n_2 the target axes. For each question the signed score trace after the click is the trace norm of K S_i K*, attained by measuring its sign. Its determinant is -a and trace (1-a)d dot n_i. Thus the sum of the two trace norms is at most 2 sqrt(4a+(1-a)² q_j²) by concavity of square root and the largest eigenvalue 2q_j² of the sum of axis outer products. The no-click contribution is (1-a) times the sum of absolute dot products, at most 2(1-a)q_j by maximizing over the four signed sums. Both bounds hold with equality for the bisector, also at the endpoints. Subtracting the target classical trace score 4q_j and using PS1 normalization gives the formula. The other blocks contribute exactly the stated baseline plus the no-click improvement.

For q=q_j the second derivative of F_j is

    -4(1-q²) / [4a+(1-a)² q²]^(3/2).

Hence the frontier exceeds both endpoints, and therefore the full vacuum optimum, iff

    b_j/2 < b_* < p_j (1-q_j²)/q_j.

Indeed J_j(0)=b_*, J_j(1)=b_j and the inequalities are exactly positive left-end derivative and negative right-end derivative. The unique optimizer then solves p_j F'_j(a)=2 b_*. At a threshold equality the corresponding endpoint is optimal by strict concavity.

## OF2 · NO-GO · Original weights in this architecture

For p_j=2^(-j) and the original angles, b_2<b_1/2. Targeting block one fails the left inequality. For any other target q_j>=cos(5pi/24)>3/4. The last inequality follows from cos(5pi/12)=(sqrt(6)-sqrt(2))/4>1/8 by the half-angle formula. Thus p_j (1-q_j²)/q_j < 7/48 < (1-1/sqrt(2))/2=b_1, since 17/24>1/sqrt(2). This fails the right inequality. Consequently a single filter of this specified type cannot improve the original dephased ceiling. General occupied protocols remain open.

## OF3 · PROVED · Counterfamily in a finite window

Keep BC1 angles and put p_j proportional to 2^(-j)/(1-q_j) for j>=3, with unnormalized p_1=1/(1-q_1) and p_2=1/(1-q_2). This is summable since the angles stay above pi/6. Then b_1=b_2 dominates the tail. Target 1 passes both strict inequalities. In fact a=1/2 already improves the vacuum ceiling by

    Delta = (r/2) [J_1(1/2) - b_1] > 0

by strict concavity and equal endpoints. This is a change of source weights, not an improvement claim for BC1.

Choose one smooth normalized negative-band orbital supported in [-2b,-b] as f. It is filled in the common sharp sea. Keep n positive-band blocks including the first two with tail probability below Delta/4. Assign default guesses outside these blocks. The lost score is at most the tail mass. The whole finite protocol acts on m=2n+1 modes including f. Apply the BC3 time cut and polar correction to all m columns, both positive and negative. The same CAR effect norm estimate 4^m 4m e_T holds independently of their occupations and tends to zero. Choose T finite making it less than Delta/4. The finite-window success then exceeds the ideal positive-input vacuum ceiling by more than Delta/2. The aggregate sea occupation tends to one by norm convergence of the columns. This does not violate PS4, whose cap is small. One may also impose any cap strictly above one by choosing T sufficiently large. No injected excitation beyond the original electron is required. Mixing opposite frequency bands may require work.

## Next dependency

The original weights resisted this one-port architecture. Determine whether the all-receiver low-occupation perturbation can be made linear in occupation by working with the positive-band excess restricted to captured modes. This would also reduce the aperture penalty in PS4.
