# CLOSED · Two surviving modes and a low-occupation aperture

## Record check

[Protocol](DESIGN.md), [sources](bibliography/), [BC1–3](../phase-075-band-coherence/FINAL-MEMO.md). Changes from 075 are destructive readout, passive processing and a common budget on sea occupation. The full-line dephased optimum of general instruments in 075 is not the comparator here.

## Experiment

Use BC1's positive-band rails, p_j=2^(-j), t_j=pi/6+(pi/6)2^(-j), v_j=sqrt(p_j), D=diag(p_j), C=(1-c)D+c vv*, 0<c,r<1. Write S(x)=Z cos x + X sin x. Contrasts A_1=C tensor Z and A_2=direct sum p_j S(2t_j) enter the four equal-prior states (|A_i| ± r A_i)/2. Complete orbital dephasing sets c=0. For delayed sign answers E_i (positive minus negative effects on the code) success is

    1/2 + (r/8) sum_i Tr(A_i E_i).

One trial accesses a predetermined finite-dimensional span W of time modes in the aperture, with delta_W=Tr(P_W P_F P_W) <= delta < 1, P_F the negative-frequency projector. Allow any finite adaptive sequence of particle-number-preserving linear mode unitaries with vacuum ports, resolved destructive counts and discarding. All accessible field modes including conditional choices must be in W. At disclosure keep at most two fermion modes plus classical data. No occupied ancillas, nondestructive tests, external coherent memory or later access to the field. The benchmark may have unlimited classical data. The trial below needs only two classical signs for early clicks and a default rule for the empty record. No injected reference. The term passive refers to particle-number-preserving linear processing, with no bound on external work or gate speed.

## PS1 · PROVED · Sharp vacuum comparison

First allow all positive-frequency inputs, no filled-mode overlap. On a single electron there is only one no-click history for fixed private randomness. There is a contraction K from the input code into the two surviving modes along that history on its one-particle sector. Indeed on that sector each no-click step projects away counted coordinates after a one-particle unitary. Discards may be resolved as extra destructive counts with their records ignored, an enlargement for the upper bound. After any click the remaining modes are vacuum, hence only classical answers remain. Thus the coherent branch has effect G=K* K <= 1 of rank at most two. All other effects sum to 1-G and can be given deterministic answer tuples by stochastic refinement. Vacuum and one-particle sectors cannot interfere for the allowed operations. Independent random seeds average these bounds.

Write G_j for the diagonal qubit block at j. In the dephased trace score, the two coherent signed effects in this block lie between -G_j and G_j. Pairing each with a Pauli reflection costs at most Tr G_j in absolute value, by taking diagonal entries in the reflection eigenbasis. A classical tuple a,b has score matrix aZ+bS(2t_j), of top eigenvalue at most 2 cos t_j since t_j <= pi/4. Consequently the total trace score is at most

    4 sum_j p_j cos t_j + 2 sum_j p_j (1-cos t_j) Tr G_j.

The coefficients p_j(1-cos t_j) decrease strictly and sum_j Tr G_j <= 2. Routing block 1 to memory and measuring S(t_j) on every remaining block, reporting the same sign twice, saturates the upper bound. After disclosure measure the requested axis on block 1. Infinite mode counting here denotes a supremum of finite truncations since the discarded probability tends to zero. Hence the exact dephased vacuum ceiling is

    B = 1/2 + (r/2) [p_1 + sum_{j>=2} p_j cos t_j].

In particular general compression in BC1 with unlimited labels can reach full success in the limit, whereas passive vacuum storage retaining only two modes cannot do so for the dephased input.

## PS2 · PROVED · A coherent passive trial

Keep the above reference encoder. E_1,E_2 on block 1 are Z,S(2t_1), and both equal S(t_j) elsewhere. Its coherent score still equals B by diagonality. Let H be the compression of i sum_i [E_i,A_i] onto the first two blocks, extended by zero. The diagonal cancels. Its upper off-diagonal block is

    i c sqrt(p_1 p_2) [I - Z S(t_2)].

Thus Tr H² = 8 c² p_1 p_2 (1-cos t_2)>0. This mixes the **stored** block with a **destructively read** block. Conjugate the answer operators by exp(i a H), realizable by the inverse four-rail unitary before routing. The trace sum has derivative Tr H² at zero by cyclicity. Its second derivative is bounded in absolute value by 8 Tr H² because each double commutator has endpoint terms bounded by Tr H² each and a middle term bounded by 2 Tr H² by Hilbert–Schmidt Cauchy–Schwarz, with both operator norms at most one. Hence a=1/8 achieves success at least

    B + g,     g = r Tr H² / 128.

No coherent conversion to a neutral register is needed. Rail-specific rotations can precede destructive counting. Only the requested two-mode measurement follows disclosure.

## PS3 · PROVED · Uniform adversarial sea comparison

For any W in the experiment, orthogonally diagonalize its compressed sea projector. A basis of its modes is

    w_j = sqrt(1-lambda_j) u_j + sqrt(lambda_j) v_j,

where the u_j are orthonormal in the empty half-line and the v_j for positive lambda_j are orthonormal in the filled half-line. This follows by projecting each basis vector to the two halves and normalizing. Zero eigenvalues need no rotation. Put U=span{u_j}. Compare the same instrument on w_j and u_j. For any one excess electron the change in any success probability is at most sqrt(delta_W).

To see this, first take a pure excess vector f. Rotate disjoint planes (u_j,v_j) taking u_j to w_j with positive cosine and fixing the complement. In the finite CAR of these planes and the residual component of f, the input is a Slater vector with all v_j filled and one additional f. The comparison is a state rotation by the inverse unitary. Expand f in the u_j and an orthogonal remainder. Each term has a different plane occupation pattern, preserved by rotation. In a doubly occupied plane the determinant is one, in a singly occupied sea plane the overlap is sqrt(1-lambda_j). Thus the vector overlap is a convex combination of products each at least the product of all these cosines. Its square is at least 1-sum lambda_j. The maximum effect probability difference for two unit vectors is the square root of one minus squared overlap, by diagonalizing the difference of their rank-one projections on their span. Mixtures follow by convexity. The full adaptive decision is an effect for each preparation and question, so there is no dimension or branch-count factor. The empty-half-line comparison on U satisfies PS1 even if U misses some input amplitude, by treating lost amplitude as discarded. Every dephased competitor therefore scores at most B+sqrt(delta).

## PS4 · PROVED · Strict finite-window separation

Take any 0<delta<(g/4)². For PS2 keep the first n>=2 blocks with 2^(-n)<g/4. Missing electrons receive a default guess. The ideal block-diagonal cut changes success by at most the tail mass even for coherent inputs, since the rotation stays within the retained rails.

Use BC3's time-cut isometry G from the m=2n retained rail map J. Write d_T=||(1-Q_T)J|| and e_T=d_T+1-sqrt(1-d_T²) for d_T<1. Then ||G-J||<=e_T and delta_range(G)<=m e_T² since P_F J=0. Choose finite T so m e_T²<=delta and 4^m 4m e_T<g/4. Existence follows from BC3's derivative estimate. Its matrix-unit bound applies unchanged to the complete passive effect, assigning any fixed decoder on anomalous count patterns and using the same rotations on the occupied sectors. The resulting trial scores above B+g/2 whereas every matched dephased competitor scores below B+g/4. Both can use the same aperture and occupation cap.

## Scope

A small upper bound on aggregate sea occupation is essential to this comparison. No assertion for unrestricted occupied auxiliaries, a thermal input, simultaneous estimation of a continuum, or a realistic bandwidth follows. The lower bound is not a macroscopic guarantee. Next test whether a filled auxiliary can create more than one coherent survival branch, which would invalidate the rank argument outside its stated scope.
