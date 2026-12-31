# One record for several transitions
## Record check
[Design](DESIGN.md) and [screen](bibliography/). Extend [CE1](../phase-070-compact-estimation/FINAL-MEMO.md) to unbounded quadratic reports for finitely many square-integrable scores. Remove the branch symmetry of [1850](../phase-1850-finite-frontier/FRONTIER.md). All gains below concern a single classical record at one reference point.

## TD1851A · PROVED · Normal prices
Let N be any accessible von Neumann algebra with faithful normal state σ, cyclic vector Ω in its GNS representation. Take d centered Hermitian normal functionals m_j with m_j(x)=Re〈ξ_j,xΩ〉 for self-adjoint x. When these are state derivatives the following is a Fisher trace. Positive weights can be absorbed by square roots. For finite POVMs set

    F = sup Σ_i |m(E_i)|²/σ(E_i)
      = min { y(1) : y positive normal, |m(x)|² ≤ σ(x)y(x) for every x≥0 }.

Ignore zero effects. Indeed each summand is bounded by Σ_j〈ξ_j,E_i ξ_j〉 by Schwarz. For reports t in real d-space the gain functional g_t=2t·m−|t|²σ is maximized on each effect by its posterior score m(E)/σ(E). Thus feasibility means y≥g_t for every t, proving weak duality.

On each integer cube of radius n maximize total gain over POVMs. This maximum exists by pointwise ultraweak compactness of unital positive maps L from continuous functions on the cube into N (closed positivity and unit constraints in a product of compact balls). Finite grids approximate all first and second moments by partitions of unity. Write g_t=Σ_l f_l(t)h_l with continuous real coefficients and fixed normal Hermitian functionals. For an optimizer define

    y_n(x)=Σ_l h_l((x L(f_l)+L(f_l)x)/2).

Conjugate the measurement by √(1−δx) and insert δx at t for any positive bounded x. The right derivative at zero is g_t(x)−y_n(x)≤0 by norm differentiation. Thus y_n≥0 by t=0 and y_n(1) is the cube optimum, increasing to F. A weak-star cluster point in the full dual has mass F and dominates all g_t. Taking its normal part preserves domination and cannot increase mass. Explicitly the canonical normal extension N**→N of the identity has weak-star closed ideal kernel (1−z)N** for a central projection z. Restricting the extended functional to zN** and identifying that summand with N is positive and fixes every normal functional, which factors through this quotient. Weak duality gives equality. No trace or gap enters.

## TD1851B · PROVED · Attainment with one record
Take finite near-optimizers with posterior reports. On the one-point compactification of real d-space extract a subnet as above. The limit defines a POVM by scalar Riesz representation against normal functionals (evaluation on a Borel set is bounded linear on the predual, positive and countably additive ultraweakly). Its σ-law has second moment ≤F by continuous truncations of |t|² taking the truncation value at infinity. Hence no mass lies there by faithfulness.

For each j the linear integrals of t_j against m_j converge. Indeed approximate ξ_j within ε by b'Ω for a commutant operator b', possible since Ω separates N and the projection onto the commutant orbit closure belongs to N and fixes Ω. On any tail outside radius R the approximation error integrated against t_j with any cutoff of modulus ≤1 costs ≤ε√F by effectwise Schwarz and integral approximation. The remaining scalar measure is dominated in variation by ||b'||σ by commuting through effect square roots, costing ≤||b'||F/R. This applies also to the limit. Continuous cutoffs now give convergence. The summed linear integral tends to F, so limiting gain is at least F.

For any POVM the vector measure m has an L² density s against its σ-law μ with squared norm ≤F. Indeed testing simple vector functions gives a functional of norm ≤√F by the finite partition bound. Thus gain for arbitrary square-integrable reports equals

    ∫ |s|² dμ − ∫ |t−s|² dμ ≤ F.

Consequently the limiting record attains F. Equality requires and suffices that reports equal s almost everywhere and the pushforward of any optimal price y under the record equals |s|²μ. Indeed domination for countably many rational reports gives that measure inequality by taking pointwise suprema of densities (faithfulness ensures absolute continuity), then compare masses. Finite attainment can fail. On positive integers with probabilities 2^(-n), score n−2 has variance 2 by differentiating the geometric series twice. The identity record attains 2. Any finite randomized output loses strictly by conditional variance since it cannot determine this infinite-valued score.

## TD1851C · PROVED · Two corners
Suppose conjugation by 2p−1 fixes σ and negates each m_j. Average y under that symmetry. For all u in Np and z in N(1−p), put P=σ(u*u), Q=σ(z*z), A=y(u*u), B=y(z*z). The exact feasibility test is

    2 max_{|n|=1 real} |Σ n_j m_j(u*z)| ≤ √(AQ)+√(PB).

Indeed test (tu+exp(iθ)z)*(tu+exp(iθ)z) for t>0. Optimize the real direction and relative phase. After division by t² the squared right side before minimization is AP t²+AQ+PB+BQ/t². Its infimum gives the display including zero cases. Conversely every positive element is covered by splitting its square root into columns.

In finite matrices write σ=P⊕Q with total trace one and strictly positive blocks, and m_j with upper block D_j/2 and adjoint lower block. These define local affine derivatives by strict positivity. It suffices to test rank-one effects by linear domination of every g_t. Now u,z are vectors, P(u)=u*Pu etc., y=A⊕B, objective Tr A+Tr B and left side becomes max over real unit n of |u*(Σ n_j D_j)z|. Thus relative amplitude is eliminated even for unrelated rectangular links.

## TD1851D · PROVED · Record sizes and bounded errors
Write h=dim(C)²+dim(E)² for the two block spaces C,E. Refine effects into rays (Schwarz can only increase Fisher gain), then pair each vector (u,z) with (u,−z) at half weight. The frame constraints are Σuu*=I_C and Σzz*=I_E. Each pair earns

    g²/(P(u)+Q(z)),   g=| (Re u*D_j z)_j |.

Normalize vectors to unit length with separate weights summing to the total dimension. The compact graph of diagonal outer products and reward has a compact convex hull by finite dimensionality and faithfulness. At optimum all contributing points lie on the dual contact plane. Reward there is linear in the diagonal products, which have total trace one. Carathéodory thus needs at most h pairs.

For a normal unital CP storage map Φ from N into the input algebra, state s, bounded self-adjoint targets X_j and σ=s∘Φ, take m_j(x)=Re s(X_j Φ(x)) on Hermitian x, assuming the same parity. Put b_j=s(X_j²). For reports in the unit cube the minimum worst squared pointer error is

    max_{w in probability simplex} [w·b − min_y y(1)],
    y even normal, y ≥ Σ w_j(2t_j m_j−t_j²σ) throughout the cube.

Indeed errors are b_j minus the corresponding integrated gains by expanding the squared difference in a dilation. The compact convex attainable gain vector set and simplex admit bilinear minimax, then apply the cube proof in A and parity averaging. In finite dimensions retain all d gains in the ray graph with reports negated on the partner. Trace normalization gives at most h+d pairs by the same hull argument. The unrestricted score certificate cannot generally impose this report cap.

## TD1851E · PROVED · Harmonic bound and its failure as a formula
For two links define H_E as the supremum of Σ g²/P(u) retaining only the z frame, H_C conversely using Q(z) and only the u frame. Pure rays contribute zero. By the directional maximization and polar argument of [CI1849A](../phase-1849-coherent-invariant/INVARIANT.md), H_E=(Tr S+||Z||₁)/2 with links P^(-1/2)D_j, and H_C uses Q^(-1/2)D_j*. Indeed optimizing u for a fixed real direction gives the squared norm of its whitened link on z, so normalization of P is immaterial.

For nonzero links put a=g²/P(u), b=g²/Q(z) per pair. Its reward is the minimum of t²a+(1−t)²b over t, also for zero rewards by convention. A common t therefore gives

    F ≤ H_E H_C/(H_E+H_C).

Equality holds exactly when some paired frame saturates both sums and a/b=H_E/H_C on every contributing pair, since the common minimizer is interior and D supplies attainment.

Take D₁=I/4, D₂=iI/4, P=diag(3,1)/8 and Q either P or its reversal. Both H values equal 2/3 in both cases (Z=0). Yet

    F = Σ_i 1/[16(P_i+Q_i)] = 1/3 aligned, 1/4 reversed.

Indeed g²=|u*z|²/16. Weighted Schwarz bounds the pair reward by the sum over coordinates of xy/[16(P_i x+Q_i y)] with x=|u_i|²,y=|z_i|² and zero terms omitted. This homogeneous function is superadditive since before the factor 1/16 it is the infimum over t of t² y/P_i+(1−t)² x/Q_i. Sum using the two frame identities. Matching each coordinate to itself with signed pairs attains the bound. This falsifies sufficiency of the two scalar sector optima even at fixed block spectra. It does not establish a device gain or a universal uncertainty principle.
