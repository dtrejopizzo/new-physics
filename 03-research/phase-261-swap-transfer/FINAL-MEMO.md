# CLOSED · Transfer at a forgotten-frame disturbance budget

## Record check

[260-1](../phase-260-unequal-rails/FINAL-MEMO.md) reopens at positive transfer. Use [SDF1](../phase-255-disturbance-frontier/FINAL-MEMO.md) and [DLG1](../phase-259-dispersive-link/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## SWT1 · PROVED · Exact robust support after erasure

Retain URL3's independent fair source swap and inverse on the detector. Discard the bit **before** the code-controlled operation, with no copy accessible to that operation or the distance test. The bath is independent of the bit. Let t,u be the corrected rail probabilities, m=(t+u)/2, r=√(tu), ξ in (0,1] the final depolarizing visibility and p≥m the one-charge probability. The target is the central Bell state and the measured quadratures are X/2,Z/2. All failures are counted with zero transfer. Assume m>0.

The vacuum disturbance floor is δ₀=1−[m+ξ(2r+m)]/4. For budget δ≥δ₀ set B=2(δ−δ₀)/ξ. The exact worst-bath maximum over arbitrary subsequent local code channels equals

    ξ m max tr √G,
    G = M − vvᵀ,   M = [[x,b],[b,y]],   v=(x,y)ᵀ,
    x=b+c,   y=a+b,
    a,b,c ≥ 0,   a+b+c ≤ 1,   (r+m)y+2rc ≤ B.

Here a,b,c are probabilities of central Pauli X,Y,Z errors, unrelated to the bath occupancy notation of URL1. G is the classical covariance of the pair of flip indicators for X and Z under this Pauli distribution. This is an exact finite concave maximization: covariance of a mixture dominates the mixture of covariances, and tr √G is concave by the infimum formula (tr D+tr D⁻¹G)/2 over positive definite D, from matrix Cauchy and D approaching √G.

**Proof.** The unnormalized pass state after the discarded swap is [pI+rXX−rYY+mZZ]/4 by URL3's equalized populations and real cross term. The normalized signal marginal is maximally mixed. Conjugating the local channel input and output by the same Pauli while changing the two outer code signs accordingly preserves transfer. It preserves distance because paired Pauli conjugations fix this pass state and the target, and the failure blocks are orthogonal to the target. Averaging is feasible by convexity and produces a central Pauli channel, as in SDF3 without the axis interchange. Its gains on X,Y,Z are 1−2x,1−2(a+c),1−2y. The output Bell weight is

    [p+ξ(r(1−2x)+r(1−2(a+c))+m(1−2y))]/4.

Thus vacuum p=m is worst for distance and gives exactly the displayed constraint. The SDF1 unweighted Gram has diagonal blocks 4x(1−x)I,4y(1−y)I and cross block 4(b−xy)XZ. A block unitary removes the unitary factor XZ, leaving 4G tensor identity. With signal density I/2 the score is ξ p tr √G. SDF1 gives a single attaining polar completion for every bath since only p changes. Vacuum minimizes this nonnegative score and bounds every protocol from above. This proves both directions.

Full transfer ξm requires G=I/4 by the diagonal variance bounds and strict trace square-root concavity, hence uniform Pauli weights. Its budget is 1−m/4. When r=0 at the floor one may choose c=1/2, a=b=0 and obtain ξm/2, also maximal since y=0.

## SWT2 · PROVED · A change of optimal error allocation near the floor

For fixed 0<r≤m put s=r if m≤2r. Otherwise choose s>0 solving s(m+r+s)=4r², so s<r. Set

    h=m−r+2s,    W=[[2r,−s],[−s,h]].

Then as B decreases to zero the optimal transfer is

    ξm √(B tr W⁻¹) (1+O(B)).

Indeed W is positive definite (h≥2r in the first regime and h≥r+2s in the second). Since h≤m+r,

    tr WG ≤ tr WM = 2rc + (m+r)b + h a ≤ B.

Matrix Cauchy bounds (tr √G)² by tr WG times tr W⁻¹. For sharpness choose M=B W⁻²/tr W⁻¹. Its diagonal and off-diagonal entries are proportional to h²+s², 4r²+s² and s(2r+h), respectively. In the first regime their diagonal excesses are h(h−r)−r² and r(2r−m). In the second the second excess is zero by the defining equation and the first is nonnegative since h≥2r. Thus valid probabilities result for sufficiently small B, and the budget is exhausted since either h=m+r or a=0. As v is O(B) and M is positive definite of order B, G lies between (1−O(B))M and M. Eigenvalue monotonicity gives the claim. Equality in the limiting Cauchy bound requires the normalized M to be proportional to W⁻², so the limiting allocation is unique by compactness after scaling by B. In particular the X error drops out at leading order for m≥2r. This is not a finite-budget exclusion of X errors. At m=r the coefficient reduces to the SDF3 small-error law with e=B/(4r).

## SWT3 · PROVED · Positive-transfer separation

For URL2's t=0.9025, u=0.81, detector efficiencies 0.99 and ξ=0.98 use a=c=1/300 and b=1/75. The [check](checks/swap.py) verifies using (tr √G)²=tr G+2√det G that worst transfer exceeds 0.192 and disturbance equals 4175387/24000000 < 0.174. Retaining the shared bit in the scored record instead requires distance above 0.17407 at the adverse corner even without any transfer constraint by URL2–3. The resource distinction is access to the bit in the distance test. Erasure does not reduce the branchwise disturbance. The score is transfer, not success probability.

## OPEN

The post-swap rule excludes using the bit inside the code channel and erasing it only afterward. Resolve that larger class or compare the retained-record frontier at budgets where both architectures are feasible. No experimental or priority claim follows.
