# Local returns, mean leakage and rigidity of near maximizers

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [CU](LOCAL-PARITY.md) at fixed points and CT for general projections. Use the column argument of [CL](LIFT-GAP.md) in the reverse direction. Constants are conservative and chosen after inspection. [Exact arithmetic](checks/recenter.py), [output](experiments/recenter.txt).

## AP1827CV · PROVED · All permutations in CU

Keep CU's physical inputs and missed plane. At every fixed point replace the first orbital by the actual missed unit vector

    u' = √(1−ε) u + √ε exp(iφ) d.

This preserves orthogonality to the v line and all other missed generators. At such a site the correction leakage is zero. Redefine the branch bases from the two components of u'. This changes neither the plane nor the two-axis mean. The local swap phases can be arbitrary in CD's axis estimates.

For ε≤10⁻⁷ with initial independent CK ratios, the normalized input weight floor ρ of CL remains at least .715. For ε≤10⁻⁶ at initial balance it remains at least .997. Indeed the branch probability difference changes by at most 2√ε by diagonalizing the difference of the two rank-one projectors, and the table in [IMBALANCE](IMBALANCE.md) gives floor one minus absolute difference. The branch angle moves by at most arcsin √ε, since replacing each branch by its length increases the absolute overlap. Relabelling the smaller branch folds this angle contractively. The chord distance to the old canonical orbital is at most √(2−2√(1−ε)), but for the stacked derivative one may use the angle itself. For clarity, the replay uses the following slightly sharper comparison. The orbital norm difference after optimizing a common phase is bounded by the chord, and the angular mesh allowance in the heterogeneous case has spare room since arcsin √(10⁻⁷) < .001. At balance use the bound 2−2√(1−ε) ≤ 1.001 ε in the perturbation estimate.

CK's rank argument holds for all positive ratios. The heterogeneous mesh point moves by at most .02+.001 in orbital distance, less than .023, giving gap above 1/8 by AQ. At balance the gap remains above 10/41 from 1/4. With L=8 or 41/10 respectively, the CU proof and replay give positive margins at the same two ε endpoints. Hence **all** permutations, phases and allowed local choices in the fractional family obey strict exclusion through these values. No local flag condition remains in this family. The CK interval refers to the original witnesses.

## AP1827CW · PROVED · A uniform derivative bound on the ideal representative

Use general CD tests with independent CK ratios. Write Y for the ideal projected part of [CN](FRAME-LIFT.md), in either direction. For every one-particle vector w,

    ||∂_w Y|| ≤ 7000 ||w||.

Here the norm is on supported columns and the derivative is the graded commutator. In particular no factor depending on the number of copies occurs.

### Local and two-site parts

For each site the sum of squared norms of its local and incident edge functionals before projection is at most 100². This follows from CL's bounds 1+2√5·3√3 locally and 2√5·√18 times the entry list norm on each edge with total squared list mass ≤6. Projection contracts and preserves site charges. The local derivative outputs are odd at the differentiated site and orthogonal between sites, giving norm ≤100√5 ||w||. For a differentiated edge ij the output is even at i and odd at j. Keep the part centered at i. Different unordered supports are orthogonal and the two orientations cost at most a factor two in squared norm. Thus these outputs cost ≤100√10 ||w|| in norm by AQ and the same incident bound.

### Identity component at the differentiated end

Fix one of eight real orbital coordinates at i in canonical site bases. For scalars z_i combine the i derivatives of projected edges weighted by z_i, taking the identity component at i and summing into the odd column at j. This is the block operation of CL with a different processing map. The map first projects the raw two-site functional onto the common kernel, then differentiates at i on that fixed coordinate and takes the identity component. For common auxiliary ratio s at i and fixed j it is independent of i. Only the kernel projector varies with s. The input orbital vectors and donor columns in the raw functional stay at their true values.

For completeness, the off-diagonal block matrix of the triple projection has norm at most two. With donor i it routes the three donor columns weighted by z_i, of total list norm ≤2√3 ||z||, to the three recipient derivatives per j at cost √15. With donor j it routes the three weighted orbital vectors of list norm √3 ||z|| to the three donor tests per j at cost 2√15. Complex conjugation of routing coefficients preserves these estimates. Thus 74 times the processing norm suffices for both orientations together. The kernels, signs and identity extractions use i first in the graded ordering.

For the stacked derivative H the kernel projection K satisfies K' = −H⁺H'K − (H⁺H'K)* by differentiating HK=0 and K²=K at constant rank. Thus ||K'||≤2·10√5 by CK. Integrating masked inputs as in CL gives processing cost ≤√5(1+2·10√5/4). Summing the eight coordinates by Cauchy gives total identity cost ≤74√8√5(1+2·10√5/4)||w||. Adding the three estimates gives CW.

## AP1827CX · PROVED · An additive estimate for every missed projection

Use the equal-aperture disk center and any rank 2N missed projection R on N copies. Let Q_i be its local blocks. On each site maximize ⟨b_i,Q_i b_i⟩ over balanced unit orbitals, writing q_i for the maximum. Define D=Σ(1−q_i). Compactness gives maximizers. Then

    η² NJ ≤ η² 5N/9 − G/2250 + 2·10¹⁴ D.

Here G is defined below. No bound on any individual q_i or on the operator norm of the leakage is required.

### Recenter the witnesses

On a good site q_i≥49/50 take u_i=Q_i b_i/||Q_i b_i||. The local part of R b_i/||Q_i b_i|| is then exactly u_i. The remainder w_i is entirely off site and has squared length at most (1−q_i)/q_i by ||Q_i b_i||≥q_i. The overlap of u_i with b_i is at least √q_i since ||Q_i b_i||²≤q_i. Consequently its smaller branch amplitude is at least (√q_i−√(1−q_i))/√2 ≥3/5 by resolving along b_i and its orthogonal complement (or comparing branch angles). Thus CK applies. On a bad site put u_i=b_i and w_i=−u_i. The zero vector is a valid vanishing constraint, with the whole correction charged as error.

Take any rank N projection P in ran R orthogonal to all u_i, possible by dimension, and set G=Σ T_i(3−T_i) for its local traces. The CN proof uses only vanishing on retained observables and works even with redundant witnesses. The ideal squared norm is ≤η²5N/9−G/1125. The sum of squared leakage lengths is at most 50D. The repair norm is at most 128000 times the square root of this sum by the centered and identity estimates in CL before division by η. Those estimates use arbitrary w_i once the annihilation constraints vanish.

### Absorb the cross term

Use CS's odd and even decomposition only for good i. The row correction satisfies ||B_i||≤1000 by CK and the incident bound in CW. For good sites put D_g=Σ_good ||w_i||²≤2D. The odd part of the overlap is bounded by

    √(Σ_good ||odd_i Y||²) √(5·1000² D_g).

For the even part pair B_i directly with ∂_{w_i}Y. By CW its bound is

    √(Σ_good ||even_i B_i||²/L²) · L · 7000 √D_g

with L=10. Cauchy, CS and CT bound the combined absolute overlap by 200000√(G D_g), using R_odd≤20(g/ρ)G. On each bad site the derivative sees only incident sectors, so the absolute overlap is at most 1000·100√5. There are at most 50D such sites. Twice the good overlap is at most G/2250 + 4·200000²·1125 D by completing the square. Adding twice the bad overlap and the repair square fits the displayed coefficient.

## AP1827CY · PROVED · Conditional rigidity at vanishing mean deficit

Suppose 3 divides N. Let Δ² be the minimum squared Hilbert–Schmidt distance of R to an independent equality plane of [L](EQUALITY.md), expressed in missed coordinates. Then

    Δ² ≤ 2D + 2G/3.

Indeed each u_i has missed weight at least q_i. On good sites this is the moment inequality ⟨Q³⟩/⟨Q²⟩≥⟨Q⟩ in b_i, by nonnegative covariance of a spectral variable with its square. Choose N/3 sites B of largest T_i. Their total trace is at least Σ T_i²/3, since fractional selection with weights T_i/3 has the same budget. Thus Σ_B(3−T_i)≤G/3. On B, Tr Q_i≥T_i+q_i by R≥P and P u_i=0. Compare R with the projection missing all of B and only b_i on its complement. Equal ranks give squared distance twice the total missing overlap, proving the estimate.

In particular every sequence with D/N→0 and J≥5/9−o(1) has Δ²/N→0, and J→5/9. More quantitatively G≤2250[η²N(5/9−J)+2·10¹⁴D]. This is a mean-square structural statement. A small set of exceptional sites can remain arbitrarily far away in operator norm. Neither small D/N nor exact global optimality follows from high J alone here. The large coefficient limits finite-budget use.
