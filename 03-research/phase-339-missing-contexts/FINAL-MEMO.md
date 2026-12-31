# CLOSED · Sparse identification and its classical price

## Record check

[338-1](../phase-338-known-settings/FINAL-MEMO.md) reopens for trusted occupation effects on a common state. [Search](bibliography/). Priority OPEN. Use [330](../phase-330-blind-parity/FINAL-MEMO.md) signed rays. All statements concern exact population laws, with no setting-dependent preparation or postselection.

## MCT1 · PROVED · Completion

Take two orthogonal packets per arm in disjoint arm spaces over the aperture. Label local settings i=(x,s), j=(y,t) in order 0+,0−,1+,1−. A₀=Z,A₁=X and B₀,B₁=(Z±X)/√2 act on local single occupation and vanish elsewhere. On vacuum, singles and double occupation respectively the signed occupation U=2n−1 of eigenray s is −1,sA_x,+1. Thus U_i=C+sA_x with C=N−1, and similarly V_j on the other arm. Even effects commute across arms. Allow arbitrary states on the continuum CAR algebra.

Write L_i=(1,s[ x=0 ],s[ x=1 ]), d_i=(−1)^x and D=diag(d). L has rank three and left kernel spanned by d. Each probability matrix for fixed outputs u,v is the expectation of (1+uU_i)(1+vV_j)/4. It belongs to the space L T Lᵀ for real 3 by 3 T, since constants also lie in the column span. Equivalently conjugation by D gives zero row and column sums (both spaces have dimension nine). This still holds for reported tables after any common stochastic map on the two bits.

Make a bipartite graph with the four settings on each side and edges for missing pairs. All tables are uniquely determined for every state iff this graph is a forest. Indeed differences after conjugation are flows supported there with zero vertex sums. A leaf forces its edge to zero, recursively. A cycle supports alternating ±1 flow Z. Necessity for ideal counters follows from the physical realization below. A fixed singular readout can erase distinctions, so necessity is not asserted for each such readout.

For any Z with zero sums put M=DZD=L T Lᵀ (use the left inverse of L). Locally prepare one of six Slaters with expectation vectors for (C,A₀,A₁) equal to α e_k, α=±1, k=1,2,3. These are double or vacuum and the four single eigenstates. Use analogous right states β e_l. Mix products with weights

    (1 ± 9 ε α β T_kl)/36

for two preparations, choosing ε positive with 9 ε max|T_kl| ≤ 1. Summing signs gives uniform local marginals, hence zero local means, and cross moments ±εT by summing the four sign pairs. The raw correlations are ±εM and each cell probability is (1±uv εM_ij)/4. These gauge-invariant mixtures of Slaters extend by empty orthogonal complement in the window, or by a common independent even background there. No fixed total charge or particular injected pulse is imposed. Thus the obstruction already holds within convex Gaussian preparations. At most seven edges can be missing, attainable by a spanning tree. Any three deletions work, a missing rectangle fails.

## MCT2 · PROVED · A weaker target

Let H_ij=(−1)^(xy)st. For uniform settings the designated event U=t,V=(−1)^(xy)s has probability h=(1+F)/4 where F=Σ H_ij E[U_i V_j]/16. The two linear terms vanish by the remote sign average. This formula uses ideal local marginals. With joint electronics complete reported cell tables by MCT1 instead of assuming cancellation.

Exactly when W=DHD has zero alternating sum on every missing cycle, h is identifiable. Necessity uses the two mixtures above on that cycle. For sufficiency solve W_ij=p_i−q_j on missing edges by propagating potentials from one root per component along a spanning tree. Each extra edge agrees by its fundamental cycle. Subtracting these potential differences from W everywhere leaves its pairing with the conjugated correlation unchanged by zero sums and uses only observed entries.

## MCT3 · PROVED · Minimal designs lose the unrestricted witness

The [exhaustive check](checks/support.py) visits every subset once using bit 4i+j for observation. It checks consistent potentials by traversal and forest status by edge count versus vertices minus components. The [integer output](experiments/support.txt) gives minimum six observed pairs, 16 designs. For example mask 0x53c gives F from correlations with weights

    (02,03,10,11,20,22) → (1,−1,−1,1,2,−2)/8

where each two-digit label denotes i,j. Sandwiching the coefficient matrix between Lᵀ and L gives zero charge row and column and the lower block [[1,1],[1,−1]]/4 as required.

Post-enumeration check: every minimal **observed** graph is itself a forest (apply the same forest test to the complement mask). Every quantum table on those edges has a classical local model. Sample a root with its measured marginal then each child conditional on its parent from their pair law, arbitrarily on zero-probability branches. Consistent singleton marginals ensure by induction all pairs agree. Draw independent components and arbitrary isolated signs. The resulting eight signs are a preassigned local table. Thus even infinitely many repetitions on these designs cannot exclude unrestricted local models. In the example their maximum F estimate is 1 by aligning every edge sign, twice the usual uniform local ceiling. This prevents importing the earlier audit guarantee.

## OPEN

How few settings retain both exact physical contrast and the unrestricted local bound with bounded scores?
