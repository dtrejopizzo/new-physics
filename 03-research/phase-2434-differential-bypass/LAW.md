# A fifth orbital with residual density interactions
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [SB2433F](../phase-2433-site-bypass/LAW.md). Use its capped shell family and notation X=Nb², q=4s/(8s+3), 0<s<1/2 and U from FM2424E.

## DB2434A · CONDITIONAL · Experiment
Select four signal modes, add one initially empty orbital C and allow arbitrary passive five-mode rotations before and after one isolated pulse, then complete occupation counting. Clean passive settings remain available. In units of ℏ the integrated diagonal generator is
    (π/2+ξ)D_L + (π/2−ξ)D_R + n_C[(χ+η)N_L+(χ−η)N_R].
Site numbers and double projectors are as in IC2432B. These commuting terms allow arbitrary temporal profiles of the stated areas. Assume |ξ|≤w≤1/20, |η|≤d≤1/20 and |χ|≤1/10 in radians. Take worst case over unknown iid joint laws on this box independent of signal and settings, identical on the matched pilots. The bounds are known. Do not assume independence within a trial. No flags, intermediate gates or feedback. This prices density interactions only.

## DB2434B · PROVED · Route the distinguished mode through storage
Load the star and clique pairs into hp and jr respectively, with h=C, j=L↑, p=(L↓+R↓)/√2 and r=(L↓−R↓)/√2. Leave R↑ empty. Measure the exact determinant ((h+j)/√2)∧p. Its pulled-back amplitudes on hp, hr, jp, jr in that order are
    exp(iχ) cos η/√2, i exp(iχ) sin η/√2,
    (i exp(iξ)+1)/(2√2), (i exp(iξ)−1)/(2√2).
The hj amplitude is zero. In particular a purely common coupling introduces no forbidden split amplitude. The hp,jr projector entry equals
    exp(iχ) cos η (−i exp(−iξ)−1)/4.
Its mean modulus is at least (1−2/10−1/20−d²)/4>0.18 by comparison with zero errors, using the chord bound and 1−cos η≤η²/2. This survives correlated errors. A displacement of the common phase need not be known.

Apply the JX2428D five-phase filter. The split block of the averaged probability is bounded by twice the partner split projector plus d² times the distinguished split projector, by squared triangle. Thus the projected DL-weighted second moment is O(D+d²D^(3/2)) by JL2429B. Use the two independent pilot groups of JX2428E to estimate visibility and rotate the cross argument. The constant margin above bounds the pilot cost by O(1/(Mb²)). This does not require estimation of the three-variable noise law.

## DB2434C · PROVED · Competing upper bounds
Alternatively keep C empty. Apply SB2433E's two-root loading with fixed nodes ±w, even without knowing the law. For w=0 use the zero node and any distinct allowed second node. The second derivative bound gives forbidden squared mass at most w⁴/4 and the same transfer margin as SB2433E. Use pilot rotation again. Choosing the better bound gives ρ=min(w⁴,d²). By AP2423E and the two projected moment estimates the extra cross risk is O((√D+√ρ D^(3/4))/√X). The first term is absorbed by the projected exchange bound. In addition to HS2422F's two cutoffs impose D≤(X/ρ)^(1/(4s+3/2)) when ρ>0. With zero estimation at small budgets the upper order is
    min(1,U+(ρ/X)^q).
Here and below zero signal or pilot budget gives constant order. This choice between designs concerns rates, not optimal finite constants.

## DB2434D · PROVED · A least-favorable order for all rotations
For positive widths let ξ be uniform on [−w,w], η uniform on {−d,d} and χ uniform on {1/20,1/10}, independently. Both auxiliary interaction areas are nonnegative. Decompose each output determinant pulled through the final passive rotation into the five orthogonal pair types LL, LR, RR, CL, CR. The input isometry pulls their two-forms back to four signal modes and then into incident space. After any projection P denote the resulting vectors by v₁,…,v₅ and their summed squared norms by E_P. Orthogonality after compression is not required. The physical projected vector is
    A+exp(iχ)B,
    A=i exp(iξ)v₁+v₂+i exp(−iξ)v₃,  B=exp(iη)v₄+exp(−iη)v₅.
Averaging over χ gives squared norm at least (1−cos(1/40))(‖A‖²+‖B‖²) by the two-point characteristic function. SB2433B and JL2429F give a lower bound c w⁴ on the first three coefficient Gram eigenvalues. The remaining two have minimum 1−cos(2d)≥c d². Consequently expected projected mass is at least c'ρ E_P uniformly over settings. Pointwise it is at most 5E_P.

For comparison apply independent fictitious one-body phases on L,R,C. The five types have distinct torus characters, so the integral of each projected squared length is E_P. Every resulting vector is decomposable or zero after the exterior isometry pullback and has norm at most one. AP2423B's minor inequality remains valid for such subnormalized vectors by homogeneity. As in SB2433C, the normalized projected mass functions lie in a compact set of nonnegative trigonometric polynomials with fixed finite frequency set and mean one. Their integrated product has a positive minimum: a nonzero polynomial is positive on some open set if nonnegative, and another cannot vanish on that open set by successive univariate polynomial uniqueness. Hence for the star, opposite clique and mixed projections E_star E_clique ≤ C E_mixed. This includes arbitrary mixing of the empty input orbital.

## DB2434E · PROVED · Full statistical lower bound
For the AP2423A sign alternatives the change in a two-click cell comes only from incident total two. For either transfer its expected squared magnitude over random directions is ≤C b²t⁴ E_star E_clique/(DL) by isotropy, the pointwise bound in D and Jensen over the offsets. Its sign-mixture baseline contains at least cρ E_mixed/m from the split singles, where m is the clique mode count. Thus the expected chi-square per cell is O(b²t⁴/(ρ D^(3/2))) by D, treating zero factors by continuity or the zero numerator. Sum both transfers by squared triangle. The pulse vanishes on retained zero and one sectors, so their effects are passive cells after the combined rotations. AP2423C applies also to five outputs with an initially empty mode. Higher click cells do not change. The ten double cells and all other records therefore satisfy the same order of information bound. Conditioning on pilot-dependent settings is allowed because the hard noise law is independent of the random directions.

Taking D the ceiling of a large constant times max(1,(X/ρ)^(1/(4s+3/2))) in the AP2423C sign test yields lower order min(1,(ρ/X)^q). The ideal four-mode bound U still holds because the extra orbital is initialized independently in vacuum. This proves matching worst-case order in C, including ρ=0 by the ideal lower bound alone. The hard law is one admissible example, not a claim of equal loss for each distribution.

## DB2434F · PROVED · Regimes
At d=0 ideal order survives bounded common coupling for all w. For fixed w,d>0 the worst case restores passive order. The two sufficient designs exchange dominance in their noise terms at d=w². With fixed w>0, s=1/8, b=N^(−1/4), M=N and d=d₀N^(−a), 0<d₀≤1/20, a≥0, the risk exponent is min(1/14,1/16+a/4). Thus a≥1/28 recovers ideal order. The result uses one diagonal pulse and independent matched calibration trials. It does not price routing, loss, residual tunneling or a known correlation constraint between the three offsets.

## DB2434G · NUMERICAL · Checks
[Controls](checks/control.py) test normalization, the Gram margin and crossover by rational arithmetic. No experimental or priority claims.
