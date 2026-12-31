# CLOSED · Same environmental spectrum, different sharp rates

## Record check

[1083 EFL1–4](../phase-1083-environment-floor-law/FINAL-MEMO.md) price a floor. [1082 CPF2–4](../phase-1082-coherent-purity-frontier/FINAL-MEMO.md) construct a coherent tetrahedral extension. Here the entire marginal is fixed. [Search](bibliography/) incomplete. [Checks](checks/) test scalar inequalities only.

## FTS1 · PROVED · Two envelopes

Keep EFL1's faithful finite tensor setting, tracial accessible mean, three labels, zero separate loss and complete defect at most 0<δ≤1. Prescribe environment spectrum (a,q,...,q) with a=3/4, q=1/(4n), n≥1 tail levels. The supremum of J(N)−J(M) has orders

    accessible dimension 3:       min(δ,nδ²,δ²+1/√n),
    unrestricted dimension:       min(δ,nδ²).

All constants are absolute. The latter order is attained already at dimension 3n. At n growing as δ^(-4) these give quadratic and linear order respectively. The extra accessible register changes the allowed correlations, not merely the basis. The same three sign targets and tetrahedral restricted experiment (up to an independent uniform register in the restriction) suffice.

## FTS2 · PROVED · Upper bounds

EFL1 at floor q gives the second upper bound for every system dimension d. For the first split W and G from EFL3 into the two sectors (head, entire tail). Pinch the full POVM in those sectors. Its Hermitian slack G' is the pinching of G since scores and dual act on the system. With g=Tr W₀ G', W₀=I/d tensor σ, the two diagonal blocks of W₀ are separately scalar. Since the slack integral R' is also block diagonal, Tr W₀ (G')²≤Tr W₀ R' R'*≤5r g by NRM1. EFL2–3 applied to the original W and pinched record therefore give gain at most 160rδ².

For the removed terms let W_T be the tail compression. Then W_T≤d I tensor qI by block Cauchy–Schwarz in a system basis, since the sum of its d diagonal blocks is qI. Write the head-tail block as B=L_H L_T* using block rows of √W. Its trace norm is at most √d ||B||_HS≤√d √a √(dq), by rank and the operator norm of L_T. The removed payoff is at most 6r ||B||₁ since ||H||≤3r. This proves the asserted bound for d=3 and, more generally, an O(r(δ²+d/√n)) bound.

## FTS3 · PROVED · Three accessible levels

Use NRM2's common sign scores c C_ij with c=1/8. Couple the head to one tail level of mass q. Their combined mass m=a+q has normalized smaller eigenvalue q/m≤1/4. Apply CPF4 at normalized budget δ and leave all remaining levels product. The scalar graph approximation of CPF2 combines with zero spectator residual by EFL4, giving defect ≤δ. Reading the sector and using the coherent decoder gives at least a constant times min(δ,nδ²,1/√n), since m is bounded above and below. For n≥2 also pair the tail levels using EFL4's flat baseline, leaving the head product. At least 1/6 total mass is paired, giving order δ². The larger witness yields the required bound by min(x,y+z)≤min(x,y)+z. At n=1 the first alone suffices.

## FTS4 · PROVED · Conditional concentration

Adjoin an accessible n-level register l to the three rails. In each equiprobable l block define the mean as follows, before multiplying by 1/n. Put

    τ=δ²/256,   t=δ/128,   b=q+τ(1−1/n).

The head block is a I/3. Tail j has block (q−τ/n+τ 1_{j=l}) I/3. The only off-diagonal environmental blocks connect head and l, both t C_23/3. Averaging gives exactly the prescribed σ because C_23 is traceless. The accessible marginal is uniform. The matrix is between 3/4 and 5/4 of its block diagonal part since b≥τ and t²≤ab/16. CPF2's Jordan sign construction therefore gives faithful label states with the common scores repeated on all l, and the restricted family factors with the uniform register. The extra register alone has no phase information.

Measure l and use CPF3 on the head and l pair with h=min(1,t/(4b)), using the ordinary tetrahedron elsewhere. Multiplying the normalized pair gain by its mass gives

    (8c²/9)(t h−2b h²) ≥ (c²/9) min(t,t²/b).

As b≤q+δ²/256, this dominates a constant times min(δ,nδ²).

**Complete defect including off-register transitions.** At ratio s>0 use the graph norm of CPF2 and the same scalar approximation. For an arbitrary accessible matrix between register indices l and m write X for its three-by-three entry repeated across the environment. Suppress the common 1/(3n) scaling in both graph norms. Write D_l for the diagonal environmental weights times rail identity and U_l for the off-diagonal part with entries t C_23, so the mean block is D_l+U_l. Input graph norm squared is (1+s)||X||_HS². The residual is measured by applying the inverse graph quadratic form to

    2s/(1+s) [ X(D_m+U_m) − (D_l+U_l)X ].

By order inversion the form costs at most 4/3 times that for diagonal blocks, whose denominators at row i and column j are D_l(i)+s D_m(j). The diagonal differences are supported at at most two tail levels with magnitude τ and denominator at least τ min(1,s) whenever nonzero. Their squared cost before the scalar multiplier is at most 2τ ||X||_HS²/min(1,s). The off-diagonal difference is on disjoint entries with denominator at least a min(1,s); its Hilbert–Schmidt norm is at most 2√2 t ||X||_HS by the triangle inequality. Thus the squared relative residual is at most

    (16/3)(2τ+8t²/a) ≤ δ²,

using s²≤(1+s)³ min(1,s). Different register pairs are graph orthogonal since W is block diagonal in that register. The bound holds after summation and for every ratio, hence by QMR1 for all finite product references. This finishes FTS1.

## Limits

The upper bound implies d at least of order δ√n for fixed-fraction linear gain as δ tends to zero. The sufficient dimension 3n is larger. Determine the cost of encoding the active tail index coherently or with fewer classical flags. These are finite sector experiments. No transport, hardware or priority claim follows.

## FTS5 · PROVED · Post-design improvement to the sharp dimension scale

The preceding dimension gap can be closed. Use only M=ceil(nδ²) selected tail levels and an accessible register of size D=ceil(√M). Choose M Hilbert–Schmidt orthogonal unitaries U_j on this register from the D² cyclic shifts times diagonal D-th roots of unity (distinct shifts have zero trace overlap, equal shifts reduce to a geometric sum). Define the isometry

    V x = Σ_j U_j x tensor |j⟩ / √M,   P=V V*.

Here Tr_tail P=I_D and Tr_register P=(D/M)I on the selected levels. Replace the classical register construction above as follows. Suppress the factor 1/(3D) and rail identity on diagonal blocks. The head is a I_D. The tail is qI−(τ/M)I_selected+τP. The tail-to-head coupling and adjoint are specified by the head-to-tail map t C_23 tensor V. The marginal on the environment is unchanged by the two partial traces and traceless coupling. The system remains tracial. The selected baseline q−τ/M is positive since M≥nδ². On the range of V the weight is b=q+τ(1−1/M), with b≥τ. Thus the same faithful Jordan construction applies. Identifying that range with the head register implements the pair decoder on rails tensored with the identity on the register. The complement uses the ordinary tetrahedron. The gain calculation is unchanged with this b.

For the graph estimate let X act on rails and register, repeated on the environment. Use the uncoupled mean for order inversion. Its scalar baseline commutes with X. On the selected tail the commutator τ[X,P] has two disjoint blocks between P and its complement, with graph denominator at least τ min(1,s). Their total squared Hilbert–Schmidt norm is at most 2τ²||X||_HS² by Tr_tail P=I (the norm on the right is before repetition). For the coupling U one has Tr_environment U²=2t² C_23² tensor I_D, so both XU and UX have norm at most √2 t ||X||_HS. Their entries link head to tail only, retaining denominator at least a min(1,s). This recovers exactly the FTS4 bound for all X. Thus d=3D suffices.

In the linear regime nδ≥1, obtaining any fixed sufficiently small fraction of δ requires and suffices in order

    d ≍ max(1,δ√n)

as δ tends to zero, by FTS2 and this construction. The lower bound applies to the least sufficient dimension; no monotonicity in every integer dimension is assumed. At n=δ^(-4) this reduces the sufficient order from δ^(-4) to δ^(-1). The register resource is accessible Hilbert dimension, not classical bits, detector bandwidth or a prepared number of electrons. Next test whether classical register correlations alone incur a larger dimension price.
