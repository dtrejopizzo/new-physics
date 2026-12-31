# CLOSED · Sharp dephasing envelope in a four-rail experiment

## Record check

[Three characters](../phase-160-differential-characters/FINAL-MEMO.md), [bypass](../phase-159-bypass-calibration/FINAL-MEMO.md), [sources](bibliography/). Route 160-1 reopens without knowledge of the phase law. Priority OPEN.

## RPL1 · PROVED · Four routings cancel the quadrature bias

Bracket the physical differential phase segment by a shared permutation of both packets and its inverse, after upstream twirling or early pilot mixing and before the independently randomized captures. Treat the phase pattern as fixed before the private draw. Differential phases must attach to hardware paths rather than follow the logical input. All storage controls remain as in SPT1. Use identity and the three double transpositions with equal probabilities. Each weight-two string then maps equally often to itself and its complement. For each of the three labels the complex multiplier becomes its real cosine. The mean over labels is

    f(δ) = [cos(δ₁+δ₂−δ₃−δ₄)+cos(δ₁+δ₃−δ₂−δ₄)+cos(δ₁+δ₄−δ₂−δ₃)]/3.

Thus the data exchange reads g C f(δ) times the requested coordinate divided by six. This changes no diagonal probabilities. Each label occurs in two of the three uniform pilot partitions, so the signed pilot exchange reads g C f(δ)/4. An arbitrarily large common input phase still cancels.

Among random simultaneous permutation wrappers with inverse decoding and unweighted exchange, four choices are necessary to eliminate quadrature mixing for every phase vector. Let p_j be the probability that logical rail one lands at physical j. For an oriented physical pair {i,j} the weight of its sine term is proportional to 2(p_i+p_j)−1, since the orientation is selected by membership of the image of rail one. The three sine functions are linearly independent by orthogonality on the torus. Thus all pair sums equal 1/2, forcing p_j=1/4. This requires at least four permutations. It is not a lower bound for other resources.

## RPL2 · PROVED · Exact worst central sensitivity

Define R²=(4/3) Σ_j(δ_j−mean δ)² in radians squared for real representatives. One may minimize over 2π lifts, since the cosines are lift invariant. The three arguments above, denoted β_l, satisfy Σ β_l²=3R² by orthogonality of the three sign rows with squared norm four. Allow any phase law with E R²≤r². Define d=cos(min(r,π/2)).

For r≤π/2 one has E f≥cos r. Indeed the function of s≥0 equal to cos √s through π² and −1 thereafter is a convex decreasing minorant of cos √s. Its derivative joins continuously to zero and the second derivative has sign sin x−x cos x for x=√s in (0,π), nonnegative by differentiation. Jensen over labels and noise proves the bound. The constant is attained by δ=(±r,0,0,0) with fair sign. For r≥π/2 the class includes a fair ±π/2 shift, annihilating every character. No positive signed lower bound is used in this regime.

Fix the DCH1 captured signal experiment before storage with P=w_A w_B/18 and k=g/(w_A w_B). For a specified unit direction at h=0, maximize worst squared slope divided by null variance over fixed statistics and POVMs with no access to the phase realization. Inputs are fixed up to the simultaneous permutation wrappers. Then the exact value is

    3 P k² d².

For r≤π/2 resolve the three opposite-flip labels, score the same directional Pauli sign on each and zero elsewhere. Its null mean is zero, variance 3P and slope 3Pk E f. For an upper bound use the fair one-rail shift of magnitude min(r,π/2). Every character is d regardless of any permutation, even if its label is retained. DCH2 and score Cauchy–Schwarz give the matching ceiling. For r≥π/2 the erased law alone suffices. The result is a local robust test, not a global inverse for h at unknown scale. The sector measurement need not be passive. The destructive exchange receiver additionally pays the extra flag variance identified in PRI2.

## RPL3 · CONDITIONAL · Finite destructive implementation

Return to BPC3. Replace η_i there by the conditional mean of g_i C_i f(δ_i) over current noise after fixing the history, with g_i=G_A G_B. The bypass correction uses only the unsigned diagonal distribution, unchanged by the phase segment. The BPC2 bound still holds since the double-failure estimate uses 1−|g_i C_i|≤1−g_i C_i f(δ_i) before averaging. Thus the same finite risk and null test follow if G_B≥0.98 and the realized mean of the replaced gains is at least 0.96 for the risk claim. For the null |C_i|≤1/2 still suffices.

For example, if g_i and C_i are fixed conditional on history, both at least 0.99, and the conditional root mean square R is at most 0.20 radians, the effective gain is at least 0.99²(1−0.20²/2)=0.960498. Also G_B≥g_i. This gives the BPC3 squared risk below 0.00078 in 100000 source slots. If gain correlates with instantaneous noise one must bound the product directly. Neither the segment access nor the example parameters have been measured.

## Next question

Can different calibrated settings recover a nonzero complex character when the scalar mean f vanishes? Distinguish actual erasure from cancellation without assuming a known label or full sector readout.
