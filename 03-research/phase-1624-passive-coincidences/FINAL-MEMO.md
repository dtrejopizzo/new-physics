# CLOSED · A passive receiver with full coincidences
## Record check
[Screen](bibliography/). Reopen [1623 D](../phase-1623-survival-calibration/FINAL-MEMO.md). The finite shrinkage coefficients and neighborhood below were selected after analysis. Priority OPEN.

## PC1624A · PROVED · Passive Fisher ceiling
First fix the vacuum comparison with equal power t on all rails, vacuum downstream dots, known phase and the [1602 A](../phase-1602-pooled-loading/FINAL-MEMO.md) two-disk family. Use the four real Cartesian coordinates of z. The only informative sector has both electrons, probability t² independent of z, with normalized state identical to the input. Indeed losing either electron traces away each complementary coherence. The other sectors are parameter independent. Condition on survival for now.

Allow passive number-conserving interferometers after attenuation, extra independent Slater inputs, occupation measurements, feedback within a slot and classical history between slots. Refining to all terminal counts gives rank-one effects with decomposable two-particle vectors. As in [1456](../phase-1456-passive-gap/FINAL-MEMO.md), reverse a fixed branch from its final determinant. A one-body unitary rotates the wedge. Empty projection projects every factor away from the counted mode. Occupied projection contracts by that mode then wedges it back. Contraction preserves simplicity by taking all but one orbital orthogonal to the functional. Contract occupied ancillary orbitals and project away empty ports to obtain the input vector. Zero branches drop out. Mixed preparations and forgotten labels only reduce Fisher information by conditional averaging of the score. Completeness holds on the full six-word sector, including the two unused words.

For an unnormalized effect vector with coefficients a_ij define
    w=|a12|²+|a34|²+|a14|²+|a23|²,  c=|a13|²+|a24|²,
    x=2|a12 a34|,  y=2|a14 a23|.
At the center the probability is w/4 and squared gradient norm is (x²+y²)/16. Skip w=0. We have x+y≤w and |x−y|≤c by the reverse triangle inequality applied to a12 a34+a14 a23=a13 a24, the minor identity for a wedge. Thus
    (x²+y²)/(4w) ≤ (w+c)/8.
Summing gives trace at most 6/8=3/4, as the six diagonal sums are each one. Without decomposability use x+y≤w alone to get trace ≤1. Both estimates multiply by t² per attempted slot. Conditional Fisher traces add under classical feedback by zero conditional score means.

## PC1624B · PROVED · Sharpness and local separation
Take the four Walsh rows (++ ++), (+− +−), (++ −−), (+− −+) divided by two, and keep all six unordered output pairs. Their input vectors are wedges of rows. The [minor enumeration](checks/local.py) gives two rows of effects with w=1 and signed responses (1/2,−1/2), two with w=1/2 and (−1,0), two with w=1/2 and (0,1). Responses are the signed products 2a12 a34/w and 2a14 a23/w. Thus every pair attains equality in A.

Before mixing, independently rotate the two disk coherences by uniform quarter turns, retaining the settings. This is possible with rail phases ((α+β)/2,(α−β)/2,0,0) giving characters α and β. Write u for the four-coordinate score at zero, obtained by rotating each response into its measured quadrature. Under the central law E uuᵀ=(3/16)I by the six rows and phase averages. Hence the smallest Fisher eigenvalue reaches the trace ceiling divided by four. The unrestricted complementary measurement in 1623 reaches I/4, since each disk is selected with probability 1/2 and its two axes equally often. Thus the optimal central minimum eigenvalues differ by a factor 4/3, including failures at equal t.

This local trace gap persists on a continuous neighborhood. The unrestricted randomized measurement pairs opposite scores, giving trace ≥1 after conditioning by averaging 1/(1±u·z) for each pair, in real coordinates. For any passive effect, |u·z|≤max_j |z_j| by x+y≤w. Thus for max_j |z_j|≤1/10 its trace contribution is bounded by the central one divided by .9, yielding passive trace ≤5/6 even for settings selected at the true parameter. This comparison concerns Cartesian information with fixed phase in vacuum. It cannot be transferred to Fisher information for X=zz* at zero, where the map has zero derivative, or to the thermal experiment by total variation alone.

## PC1624C · PROVED · Unequal powers and unknown affine phase
Use exactly the 1623 A physical stream, no ancillary particles, all 100000 slots, fresh Walsh settings each slot. In the vacuum comparison use the score u of B, zero outside double occupation. Put p=l², g=h²/p for powers in [l,h]. The vector W=16u/(3p) satisfies in complex notation
    E W_i=(λ_i/p) exp(iφ_i) z,    E W_i W_iᵀ ≤ (16g/(3p)) I
where the second expression uses real coordinates and λ_i=√(Π_j t_ij). Indeed each double-outcome probability is the sum of a phase-independent diagonal part bounded by h² w/4 and a term λ_i(w/4)u·z_rot. The central score integrates to zero over phase settings for each outcome. Its third moments vanish by simultaneous reversal. Using the central second moment of B proves both formulas. No equal-power calibration is used by the estimator.

Consequently the box-only method of 1623 B–C applies with v=64g/(3p) in its variance polynomial. Explicitly H averages W_i W_j* (W_l* W_k) over distinct ordered i+k=j+l. Its mean is U sX, s=||z||² and 1≤U≤g⁴. With b=(1+g⁴)/2 clip (1−2c)I+cH/b spectrally to [0,2]. The squared bias before clipping is (1−2c)²+(1−2c+cUs²/b−s)². Add c²B(s)/b² from 1623 B with the changed v. This uses independent vacuum samples and the same weighted-support variance argument. Finally add 16·10^−9 to risk for the occupied correlated field by [1612 C](../phase-1612-causal-standard/FINAL-MEMO.md). This transfer uses bounded loss only.

## PC1624D · NUMERICAL · Same finite budget
[Outward bounds](experiments/local.txt) use 400 strength cells and the same c grid as 1623. The complementary column is from that phase.

| Power | Passive c | Passive upper | Complementary upper |
|---|---:|---:|---:|
| .105–.110 | .45 | .462964 | .424394 |
| .100–.110 | .43 | .912620 | .824498 |
| .095–.110 | .31 | 1.413796 | 1.354495 |
| .075–.080 | .37 | .912834 | .743310 |
| .070–.080 | .24 | 1.512717 | 1.404212 |

Every passive bound improves on marginal risk two. The first guarantees at least 76.8518 percent reduction from that benchmark. The two upper columns cannot establish a strict ordering of minimax risks. In particular the earlier marginal improvement is not evidence that an interacting analyzer is required. No analyzer switching time or fault tolerance is certified. Next test the phase-invariant statistical comparison after eliminating the unknown affine phase, where information starts at fourth order. All gates OPEN.
