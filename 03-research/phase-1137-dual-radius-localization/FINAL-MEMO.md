# CLOSED · Dual radius localization without radial saturation

## Record check

Reopen [1136-2](../phase-1136-radial-spectral-cone/FINAL-MEMO.md) using a true payoff majorant as in [069](../phase-069-normal-envelope/FINAL-MEMO.md). No radial equality assumption. [Checks](checks/) cover rational angular controls. [Search](bibliography/) incomplete.

## DRL1137A · PROVED · Exact optimum for independent rails

Use the one-first sector in 1136C with W=direct sum W_j, W_j=βF_j+u_j u_j*, D_ij=c U C_ij U*, c=1/8. Assign any spectators to a rail with zero signal components. The exact explained optimum is the minimum of Σ Tr Λ_j over positive semidefinite blocks satisfying the following scalar tests at every z>0. Define

    h_j(z)=u_j* (Λ_j+zW_j)⁻¹ u_j,   a_j=1/h_j,
    H(a)=(Σ a_j)²−2Σ a_j².

Require 4a_i a_j≥16c²z for every pair and, whenever the three a_j satisfy strict triangle inequalities, H(a)≥16c²z.

Indeed the dual dominates 2Σ x_ij D_ij−||x||²W for every report. For completeness, the maximum payoff for effects summing to P>0 is concave and homogeneous in P, finite and locally bounded by a constant times Tr P. A supporting linear functional at I therefore gives this majorant (extend to singular P by adding εI with zero report), with trace equal to the optimum. Independent rail sign changes accompanied by report sign changes preserve the problem, so averaging gives block diagonal Λ. The zero report forces positivity. Reports outside the cube add no constraints since clipping each coordinate improves payoff in operator order by −W≤D_ij≤W.

For fixed squared radius z, normalize a test vector v by v*(Λ+zW)v=1. Its three squared signal amplitudes p_j=|u_j*v_j|² satisfy Σ a_j p_j≤1 by Cauchy–Schwarz, and all boundary points are realized with positive real amplitudes by resolvent columns. Maximizing over report directions thus gives the ratio

    m(z)=4c√(z max Σ_{i<j} p_i p_j).

The simplex maximum on each two-index face is 1/(4a_i a_j). At a positive stationary point, Σ_{k≠j}p_k is proportional to a_j, giving p_j=(Σ a−2a_j)/H and value 1/H. This point exists exactly for strict triangles (then H>0). Comparing all candidates proves A. In particular equality m=1 requires a zero of a pair or interior slack. This determines the optimum variationally even for the strict example of 1136C.

## DRL1137B · PROVED · Uniform localization away from zero

In the dilute electron model the three ||u_j||² are bounded above and below, β is bounded and ||F_j||=o(1). All optimal Λ have bounded trace by bounded payoffs and total mass. The functions a_j are holomorphic for Re z>0. Indeed the inverse has strictly positive real quadratic part there. On compact subsets they are uniformly bounded: diagonalize W_j^(−1/2)Λ_j W_j^(−1/2) to write h_j as a positive sum of 1/(s+z), s≥0. On each compact set Re h_j(z)≥c_K h_j(1) by comparison of kernels. Cauchy–Schwarz gives for real z>0

    z ≤ a_j(z) ≤ u_j*(Λ_j+z W_j)u_j / ||u_j||⁴ ≤ C + z(1+o(1)).

Here the lower bound uses W_j≥u_j u_j*. Along any sequence of growing dimensions take a subsequence converging locally uniformly for all three functions by normal compactness. Every limit has a_j(z)/z→1 along the positive real axis at infinity. Hence none of the four limiting analytic slacks 4a_i a_j−16c²z and H−16c²z vanishes identically (leading ratios to z² are 4 and 3).

Fix 0<ε<1. On [ε,3], the set where 1−m(z)≤s for small s is covered along this subsequence by a bounded number of intervals of radius C_ε s^(1/N), with finite N independent of dimension along the subsequence. Indeed the maximizing candidate has scalar slack O_ε(s) by A and the upper bounds on a_j. Each limiting slack has finitely many zeros on the compact interval. Take disjoint small complex disks for its zeros with nonzero boundary modulus. Uniform convergence and the argument principle preserve each multiplicity count. Divide the varying function by its monic product over the enclosed zeros. The quotient is bounded away from zero throughout the disk by the boundary bound and maximum modulus for its reciprocal. Thus one root is within O(s^(1/N)) for N at least every multiplicity. Away from disks there is a uniform positive lower bound in modulus. Real parts of the varying roots suffice as centers. These constants need not be effective.

## DRL1137C · PROVED · Actual and near-optimal report mass

Let the register be an independent common output R_B as in 1135B, R_B≥c₀ I/D. Write g=min spec G, so W≥c₁ gI. Let h be the full truncated dephased deficit. On the one-one sector the POVM compression E has integrated dual slack against R_B bounded by h, since the sector reduces and tensoring Λ with R_B is optimal there. Denote the unweighted first-space slack by S(x)=Λ+zW−2Σ x_ij D_ij, z=||x||².

For z≥ε put A_z=Λ+zW and L_z=ran(A_z⁻¹U). The conjugated slack by A_z^(−1/2) is identity minus a matrix supported on ran(A_z^(−1/2)U), whose top subtracted eigenvalue is at most m(z). Consequently

    S(x) ≥ c_ε g (1−m(z)) I,     S(x) ≥ c_ε g P_{L_z perpendicular}.

The second inequality follows by minimizing ||A_z^(1/2)(v−w)||² over w in L_z. Also the distance of a unit vector of L_z to L_y is ≤C_ε |z−y|/g for y≥ε/2, by transporting it with A_y⁻¹ A_z and using bounded ||W||.

Suppose R_edge=o(log(1/δ)) on a subsequence with positive linear contrast. Then g≥exp(−C max(1,R_edge))=δ^{o(1)} by [1109B](../phase-1109-false-tail-floor/FINAL-MEMO.md), and D²=O(R_edge) by [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md). Take near optimizers of the coherent payoff within o(δ). Bounded coherent increments and O(δ²) truncation give h=O(δ).

After B's extraction let s=√δ and L be the span of L_y for its interval centers (discard intervals missing the compact set). Its dimension is O_ε(1). On the region m<1−s, the integral of Tr E is O_ε(Dh/(gs)). On the remaining z≥ε region the preceding distance bound and squared triangle inequality give

    ∫ Tr [(P_{L perpendicular} tensor I) E(dx)]
       ≤ O_ε(Dh/g + (s^(1/N)/g)² D(M+3)).

Here the total trace measure is D(M+3). Both bounds are o(D). For the embedded V the mass in L tensor B divided by D is ≤dim L/M by its first marginal. Splitting V into the two projections and using positivity and normalization of E shows Tr V*Q V/D ≤ ε+o(1) for Q the second report moment (z≤3). The extracted analytic limits work for every fixed ε. Thus q→0, and 1109D bounds the coherent increment by O(δ√q)+o(δ)=o(δ), a contradiction.

For exact dephased optimizers the same reasoning at s=0 needs no aperture contradiction: all reports above ε are supported on a bounded number of contact subspaces along the extracted subsequence. In the first space alone this gives Tr Q≤ε(M+3)+O_ε(1), hence Tr Q=o(M) by subsequence contradiction. No dimension-free trace constant is asserted.

## DRL1137D · PROVED · Scope

For arbitrary independent rail spectra in 1136C and a reducing register, positive linear matched contrast requires S=Ω(M) and R_edge=Ω(log(1/δ)). This includes the unequal moment-matched example whether or not the radial measurement saturates. No dyadic count, inverse overlap or rail replication is required. The result is asymptotic and does not price finite detector controls.

## Next decision · OPEN

Can a matrix-valued resolvent replace the three scalar functions when the first-port covariance mixes the rails? The possible degeneration of the angular contact equations and a label-dependent vacuum term must both be checked. Register exchange, hardware and priority remain open.
