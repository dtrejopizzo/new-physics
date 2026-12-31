# CLOSED · One winning orientation requires three losses
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1486-4 at s=.4. After the proposed three-setting channel comparison failed, the proof was changed to exploit disk slopes and strengthened to every pair. Use the 1485 receiver class including arbitrary vacuum bypass, global passive rotations and complete simple-wedge refinement. Count single-copy central Fisher trace at the worst isotropic bath. An orientation means an additional fixed endpoint sign after the noisy gate and before the same readout. It never means a change in the probe. All orientations use the same preparation and receiver except this sign.

## AS1487A · NO-GO · Matched classical triple
Average three of the four translates and retain their indices. At one detector outcome let the four ideal sign intensities be p with tangent v. Multiplying the three channel rows by 60 gives vectors (11,3,3,3) and its two permutations among the first three positions. A symmetric matched pairing uses all six indicator rows of unordered pairs, scaled by 7 for pairs inside the triple and 3 for the rest, also divided by 60. Both column sums are (17,17,17,9)/60. At p=(1,.01,.01,1) and v=(0,1,−1,0), summing (row·v)²/(row·p) gives 320/921 for the noisy triple and 100/303 for the pairs. The tangent has zero matched marginal slope. Equivalently normalize both experiments by the common matched mass along this path. This refutes the proposed conditional Fisher order on arbitrary four-vectors. It is not a disk realization or a failure of all passive comparisons.

## AS1487B · PROVED · A pointwise compensation inequality
For a fixed refined detector outcome indexed by ideal sign i let E_i be its pulled-back code effect. Put h_i equal to its two informative diagonal entries summed, g_i equal to the disk gradient divided by H, and p_i equal to central probability divided by C (1478 notation). These variables are new relative to A. Then

    ||g_i|| ≤ h_i,    p_i ≥ (112/199)h_i,    ||g_i+g_j|| ≤ p_i+p_j   (i≠j).

The first two follow by positivity and informative weight P/C. The last follows because every equal mixture of two distinct ideal signs is passively simulable by 1477 A, so the 1485 B-channel slope bound applies even with bypass. The same inequalities hold after charge refinement, with blind sectors contributing no slope.

Use bars indexed by j for mixtures with weight u=11/20 on j and w=3/20 on each other label. Set L=u/w, t=u−3w=.1, q=87/199, α=tq/u, R=1/(1−α). The local excess is X_j=||ḡ_j||²/p̄_j−h̄_j, with zero fractions at zero mass. Suppose X₀>0 after relabelling. Choose unit e along ḡ₀. Write d_i=e·g_i−p_i. Then d_i+d_j≤0 for distinct labels. Since d defined here as e·ḡ₀−p̄₀ is positive, the only positive d_i must be d₀: any other winner would be outweighed by its three opponents. Thus

    0<d≤t d₀≤tq h₀≤α h̄₀,      e·ḡ_j−p̄_j≤−(u+w)d₀≤−7d   (j≠0).

Consequently ||ḡ₀||/p̄₀≤R and X₀≤Rd. Also the slack h̄₀−e·ḡ₀ is below Rd by positivity of X₀. Since all h_i−e·g_i are nonnegative, changing mixture weights amplifies this slack by at most L. For every j≠0 we obtain

    p̄_j−||ḡ_j|| ≥ (7−LR)d = Dd,      h̄_j≥h̄₀/L≥d/(Lα).

Here D>0. Using monotonicity of x²/(x+Dd) for x≥0 gives
    −X_j ≥ h̄_j Dd/(h̄_j+Dd) ≥ d/(1/D+Lα) = Md.

The [certificate](experiments/local.txt) verifies M>R and M/R>1.47. Thus any positive excess forces at least 1.47 times that loss in each other orientation. If no excess is positive the pair sums are already nonpositive.

## AS1487C · PROVED · Global cost and remaining symmetry
Let r_i be Fisher trace divided by 4/199. Completeness gives integrated h̄_i=2 and r_i−1=∫X_i/2 by the probability and gradient scaling. For any two labels the pointwise inequalities imply X_j≤−(M/R)X_i when X_i≥0. When X_i<0, a positive X_j is at most −(R/M)X_i, so the former inequality holds everywhere. Integration therefore yields

    r_j−1 ≤ −(M/R)(r_i−1)    for every j≠i.

This proves every pair average is at most one and answers the triple question negatively. A randomized orientation with largest probability at most M/(M+R) also cannot beat one even retaining the choice. Any single nontrivial sign symmetry of either the readout up to relabelling or the ideal disk up to orthogonal parameter rotation gives equal traces in a pair, hence excludes gain. For such restricted strategies the 1482 shrinking-prior and passive matching arguments yield exact leading constant 199. The upper bound holds at each history when the current instrument has the stated symmetry. This strengthens the previous four-setting result without claiming a general comparison of decision losses.

## AS1487D · OPEN · Single orientation
A strictly winning orientation must break every nontrivial endpoint sign symmetry and lose under all three other choices. The inequalities still allow one such winner. They exclude neither a noncovariant finite receiver nor a general impossibility proof using the shared wedge constraints. Next test realizability of the required orientation imbalance using the common exterior-square embedding.
