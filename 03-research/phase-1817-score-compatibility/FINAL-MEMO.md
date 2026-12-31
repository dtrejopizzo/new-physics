# CLOSED · The previous collective ceiling is uniformly unattainable

## Record check
[Design](DESIGN.md), [screen](bibliography/), [dual](../phase-1815-pooled-deficit/FINAL-MEMO.md), [comparison](../phase-1816-allocation-frontier/FINAL-MEMO.md). Reopen on joint compatibility of the score tests. Priority OPEN.

## SC1817A · PROVED · A second test

Use AF1816 at m=2, η=4/5, N independent positive-band copies with vacuum aperture loss, fixed passive retention of 2N modes and arbitrary joint decoding. Evaluate the real disk derivative at the center. Set h=η²/2 and r=4. The diagonal weights per copy are h for each intact branch, h/4 per single and h/8 for vacuum. In PD1815A let X be the full score minus the pulled-back record score. Its state norm squared is at most Nη²−I. Use the rank 2N projection P there, put R=Pᵀ, and write Q for the four-by-four diagonal block of R on a given copy. Let G be the original summed dual so ⟨G,X⟩ρ=2Nh.

Within each copy use indices 0,1 for A and 2,3 for B. Write i' for the other index of the same branch. The local single-particle block of the same-copy terms of G is 4W where

    W_{i',j'} = −(−1)^(i+j) P_ij   for opposite branches,

and all other entries vanish. Indeed the first term C_i ρ a_j* ρ⁺ fills j, swaps branches and removes i with the two ordering signs and weight ratio four. The second term needs an intact input. W is Hermitian. Write Q in blocks A,Z,Z*,B (here A,B denote matrices). Then W² has blocks adj(ZZ*) and adj(Z*Z), by the two-by-two cofactor identity, using R=Pᵀ for complex modes.

Let V_i annihilate i only on a local single input, with the usual fermionic ordering. Form a second dual H by replacing C_i in the PD1815A formula by Σ_k W_ik V_k on that copy, leaving the coefficient P_ij unchanged. Its pairing with X is zero. Indeed the corresponding missed-mode commutator [X,b] equals [S,b] and has only intact-to-single transitions, orthogonal to single-to-vacuum transitions, including across distinct copies by charge. This replacement needs no change to the right multiplication step in that proof.

## SC1817B · PROVED · Exact norm identities

Put T=Σ Tr QW², E=Σ Tr (Q−Q²)W², with sums over copies. Then

    Re ⟨G,H⟩ρ / h = −T,
    ||H||ρ² / h = (T + (71/25−1) E)/4 + Σ |Tr QW|²/2.

For same-copy indices the second dual acts by −QW on singles and 2 Tr QW on vacuum, zero elsewhere. Its mean vanishes so distinct copies contribute orthogonally. These blocks give the stated pairing and squared norm terms Σ Tr Q²W²/4 and Σ |Tr QW|²/2. For different copies the donor input of H must be single, versus intact for G. Ordered charge changes separate donor and recipient, and for each donor orbital and added recipient orbital the transitions are orthogonal for distinct index pairs. The recipient factor from PD1815B is 1+r/2−r²(1−η)²/4=71/25. The donor weight is h/4. Summing squared coefficients gives E because the off-copy blocks in a projection column have squared Gram matrix Q−Q². This proves both formulas.

## SC1817C · PROVED · Uniform deficit

Write z_c=2||Z||²_F per copy, z=Σ z_c, δ=N−z, and b=Σ Tr(Q−Q²). From Q²≤Q, ZZ*≤A−A²≤I/4 and likewise for B. Hence z_c≤1 and W²≤I/4. The block positivity estimate of AF1816C gives 2z≤Σ Tr Q²=2N−b. Thus b≤2δ. PD1815B now yields

    ||G||ρ²/h ≤ 2(2N−b−z)+5z+(71/25)b ≤ 7N−(33/25)δ.

Also E≤b/4≤δ/2 and |Tr QW|≤z_c by Frobenius on off-diagonal blocks. Since Σ Tr(Q−I/2)=0, subtract I/4 from W² in the following difference,

    T−z/2 = Σ Tr (Q−I/2)(W²−I/4) ≥ −δ/2.

Indeed ||Q−I/2||≤1/2 and the positive matrices I/4−W² have total trace δ. Consequently T≥N/2−δ. Taking t=4/5, the coefficient of T is negative, so B gives

    ||G+tH||ρ²/h
    ≤ 7N−(33/25)δ + (−2t+t²/4)(N/2−δ)
       + t²(23δ/100 + (N−δ)/2)
    = (33/5)N − (33/625)δ.

The pairing remains 2Nh. Cauchy–Schwarz implies

    I/(Nη²) ≤ 1 − 2/(33/5 − (33/625)δ/N) ≤ 23/33.

The bound survives recorded random settings by averaging and general records by the partition argument of PD1815A. Compared with the independent optimum 25/36 the ratio cannot exceed 276/275. Thus even an increasing batch cannot approach 5/7. This does not show a positive gain. In fact if δ=0 the plane separates by copy since b=0, each Z has both singular values 1/2 and A=B=I/2. The retained plane then exactly complements the missed one inside the signal space, and AF1816B gives at most 25/36. Whether a sequence with small positive δ/N closes the remaining gap is open.

## SC1817D · NUMERICAL · Controls
[Replay](checks/local.py) adapts the 1815 occupation basis to compute the two extra Gram tables on two copies. All [8192 entries](experiments/local.txt) agree, including sign and vacuum factors. The checks use real basis elements. Complex extension follows by sesquilinearity. No hardware or novelty clearance. Next test the intact-sector constraints on the residual dual, especially near balanced local planes.
