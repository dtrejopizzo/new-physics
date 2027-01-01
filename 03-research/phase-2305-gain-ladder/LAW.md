# A doubly logarithmic gain requirement

## Record check
[2304 D–G](../phase-2304-shrinking-codes/LAW.md) supply the lattice noise lemma and the switched upper construction. [2301 G–H](../phase-2301-digital-slew/LAW.md) give the group integration method. [Screen](bibliography/) is preliminary. The rectangular family and gap exponents below were selected in the analysis. No priority claim.

## GL2305A · CONDITIONAL · Menu convention
Use 2304A with fixed K, slew S, action, B≥200 and η>0. A preset is a pair (L,Δ) of uniform grid size and absolute lattice step. The menu is fixed before the experiment but may depend on n. Within each of n matched blocks use a common preset on the two rails, allowing arbitrary legal nodal values, adaptive between blocks. The menu does not count voltage words. Both terminal bits and blanks are available. Use the filled half-line for the converse. For a separate gain-only assertion allow any dyadic clock per gain, with knots anchored at the aperture origin. No within-pulse gain changes, shifted grids or uncharged analog offsets.

## GL2305B · PROVED · Order
Write J=n^(1/10). To have worst expected half trace loss ≤C₀/J for fixed C₀, at least Ω(log log n) presets are necessary. For nested dyadic clocks at least Ω(log log n) distinct gains are necessary even if each may use many clocks. Conversely O(log log n) pairs with this many gains suffice for sufficiently large fixed K by 2304G. These are order bounds, not a prescription for finite n.

## GL2305C · PROVED · A missing interval
Assume a candidate menu has at most log J pairs (otherwise the pair lower bound is immediate). In the nested version only count distinct gains. Choose

    (log J)^8 ≤ i ≤ J^(1/10),    j=floor(J/(D i)),    r=i²,

with i integer and D≥1 a large fixed constant chosen last. Suppose no inverse step λ=1/Δ falls in

    [j i^(−1/4), j i^(3/4)].

Below this interval every active preset has L≤Sλ by the first nonzero step. The union of its grid knots across all such presets therefore has at most O(j log J / i^(1/4))=o(j) knots. For nested dyadic clocks use just the finest legal coarse grid, so no bound on the number of clocks is needed. Zero-only commands convey nothing. Refine this common partition by the uniform j-grid. The result has at most 2j pieces of length at most 1/j. The piecewise affine approximation of 2302F applies on all pieces, giving every coarse capture row distance ≤C/j² from a common space of dimension ≤4j. Above the interval each fine row v has norm ≤C/(j i^(3/4)). Its bit effect dominates c||v||²I by 2304D: the exponential survival distortion is O_K(Δ²) even without a lower bound on L. All constants below are independent of i,j,n and D.

## GL2305D · PROVED · Two separated orbital scales
Use the positive-frequency band construction of 2300E with 32i bands of width 100 to choose an i-plane of low packets with aperture singular values ≥1/√2 and derivative norm ≤3200i on its unit ball. Require orthogonality to the baseline g of 2295D before and after restriction. With 32j bands choose a j-plane of high packets with corresponding derivative bound 3200j and concentration, orthogonal on the line and in the aperture to g and the low plane, and orthogonal in the aperture to the affine space of C. Indeed at least half the dimensions survive concentration, then at most 2+2i+4j linear constraints are imposed. Use orthonormal line bases. Let e_l, l=1,...,r be the tensor basis of the low square and define H_l=vec(U_l)/√j in the high square for independent Haar U_l in U(j). Each H_l has both marginals I/j on that plane.

Take a=κ/i, b=κ/j with κ=10^−4. Mix the baseline pair projector with weight 1−a²−b² and the r unnormalized outer products of a e_l+b H_l each with coefficient 1/r. This is positive of trace one. Joint derivative energy is ≤100+2·(3200√2 κ)²·2<200 by squared triangle bounds. Pair transmission exceeds one half already from the baseline. The incident marginals are parameter independent by cross-plane orthogonality. In particular rail-alone records cannot reveal the hidden family.

## GL2305E · PROVED · Separation after transmission
Write X for the matrix of high columns H_l. Under the prior E||X*X−I||_F²=r(r−1)/j²: the diagonal is fixed, and distinct column inner products have second moment 1/j² by unitary invariance (phase and permutation symmetry give isotropic second moments). Thus ||X||op≤2 except on probability o(1) uniformly over C's range. Call this the good set.

Decode to nearest normalized transmitted target within the good set, using arbitrarily accurate measurable finite nets if needed. For two good matrices X,Y their target half trace separation is ≥c ab ||X−Y||_F²/r. Indeed compression to the low-high off-diagonal block eliminates the baseline and diagonal terms. Each restricted tensor embedding has minimum singular value ≥1/2, so trace norm there is at least ab/(4r) times ||X/p_X−Y/p_Y||₁, where p denotes pair transmission. The latter matrix has operator norm ≤8. Its squared Frobenius norm equals r(1/p_X−1/p_Y)²+||X−Y||_F²/(p_X p_Y) since both matrices have squared norm r. Use nuclear norm ≥ squared Frobenius norm divided by operator norm. This accounts for unknown, possibly varying aperture loss.

## GL2305F · PROVED · Fisher trace in the gap
Let p be the joint click probability at fixed settings, with derivative only from the rank-one product part as the marginals are fixed. For capture rows v,w write x_l for the overlap of their product with e_l and y_l that with H_l. Then the varying term is

    η²/r Σ_l |a x_l+b y_l|²,

and p dominates it because the remaining scalar sea terms are nonnegative. Each other outcome probability is at least p by the action bound as in 2301G. Denote by h_v,h_w the norms of the high overlap vectors. For the real orthonormal skew-Hermitian generators acting on U_l, Bessel gives Σ_X |∂_X y_l|²≤h_v² h_w²/j. Summing over the r independent tangent blocks and differentiating the display gives

    ||∇p||² ≤ C b² h_v² h_w²/(r² j) Σ_l |a x_l+b y_l|².

On coarse settings h_v,h_w≤C/j² by C and D. Dividing by p bounds Fisher trace by C b²/(r j⁹), including zero events by continuity of the probability derivatives. On fine settings p≥c||v||²||w||². Moreover Σ|x_l|²≤||v||²||w||² and Σ|y_l|²≤r||v||²||w||², with r b²≤a² since i²≤j eventually. Therefore fine Fisher trace is ≤C a² b²/(r² j) times ||v||²||w||². Zero rows carry no information. Blank outcomes are independent of the family.

## GL2305G · PROVED · Adaptive contradiction
Conditional scores have mean zero. For any adaptive history the total Fisher trace divided by r j³ is bounded by the sum of

    C n/(r² j^14),     C n/(i^11 j^10).

These follow by inserting C in F and using r=i². Both tend to zero uniformly for fixed D: the first is O_D(i^10/J^4), the second O_D(1/i). For decoded unitaries V_l apply the Haar integration of 2301H in each independent group and sum. With real Frobenius pairing,

    j E Σ_l ⟨V_l,U_l⟩ ≤ √(total Fisher trace · r j) = o(r j²).

This uses the original unconditioned prior, not integration over a truncated group. Consequently E||X−Y||_F²≥r eventually, and discarding the bad true set costs at most 4r times its probability. By E and nearest decoding the Bayes risk is ≥c ab≥c κ² D/J for all sufficiently large n. Choose D large enough to contradict C₀/J. Thus each interval in C must contain an inverse step.

## GL2305H · PROVED · Count
Start at i₁=ceil((log J)^8) and iterate i_{k+1}=i_k^6 while within range. There are Ω(log log J) terms since the allowed logarithms range from about 8 log log J to (log J)/10. The upper endpoint for the next interval is at most (J/D)i_k^(−3/2), below the current lower endpoint ≥(J/(2D))i_k^(−5/4) for large i_k. Thus these requirements are disjoint. Since log log J=log log n+O(1), this proves B. For arbitrary nonnested clocks the argument counts pairs, not distinct gains when many grids share a gain.

## GL2305I · OPEN · Limits
[Checks](checks/control.py) verify exponents and finite dimension inequalities. The proof assumes exact calibrated gains and does not show a practical crossover. Next test information loss when the gain is an unknown nuisance shared by each block, including the cost of a calibration reference.
