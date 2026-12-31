# CLOSED · Separating coherence within a batch from storage between batches

## Record check

[854](../phase-854-balanced-reference-pooling/FINAL-MEMO.md) BRP1 cancels transverse cross terms. Replace the two transverse signs by a complete axial average. Unlike [146](../phase-146-passive-rail-code/FINAL-MEMO.md) the coherence used to process each block survives until the block is finished. [Search limits](bibliography/), [checks](checks/diagonal.py), [receipt](experiments/diagonal.txt). This is a sufficient tolerance, not an optimized threshold.

## DSP1 · PROVED · A population recursion for the complete data law

Use the [851](../phase-851-delayed-signal-audit/FINAL-MEMO.md) audited batches and [853](../phase-853-relational-terminal/FINAL-MEMO.md) coherent audit correction. Change only completed data carries. Each order has its own local z, the secondary axis. After the primary pointer count K is available, dephase the carried spin j≤8 in the z basis. A uniform rotation by 2πk/17 about z for k=0,…,16 with forgotten k suffices, because distinct weights differ by at most 16. The operation preserves the joint law of K, j and secondary weight s. It may equally be implemented by recording s in an inaccessible environment. It requires the trusted interaction frame before terminal transport.

Initialize each pool at spin zero. Given diagonal accumulated state |J,m> and incoming |j,s>, perform the usual total spin measurement and discard multiplicity. The new weight is m+s and the probability of sector L is

    |⟨L,m+s | J,m ; j,s⟩|².

Indeed the product has this definite weight and each coupled sector contains that weight at most once. Thus even conditional on earlier K and sector records the updated state is a mixture of weight eigenstates. By induction, complete dephasing between all additions, including immediately before the common terminal rotation, is immaterial. More generally any channel fixing the individual weight projectors in each retained sector has no effect on these diagonal states. This is a statement about the deliberately dephased scheme. It does not equate its full distribution to the alternating-sign protocol.

A classical simulation of this pooling stage stores two integers per pool, conditional on access to the incoming s. That access would require a trusted readout in the interaction frame. The physical no-readout construction still needs reliable sector labels and up to 92321 mutually distinguishable levels per pool. It does not require their off-diagonal phases to survive storage. Neither the intrabatch pointer nor the gates producing each new sector may be replaced by arbitrary dephasing.

## DSP2 · PROVED · Unbiased diffusion budget

After each of the M=5770 additions per order allow one stochastic update m+s → m+s+ξ within the same new sector. Assume output diagonal, conditional mean zero and conditional second moment at most v for ξ given the history including the new weights and sectors. Assume independent pools and independence from future signal batches, with no feedback to the input, K or the audit. The per-update allowance covers all storage until the next addition or terminal use. At the extremal weights unbiased steps must vanish. A symmetric unit step with probability v in the interior and holding at boundaries is one example.

Let m_i,J_i denote the post-update pool variables and s_i,j_i the incoming ones. On diagonal input the exchange cross term of the Casimir has expectation 2m_(i−1)s_i since transverse means vanish. Consequently

    E[J_i(J_i+1)] = E[J_(i−1)(J_(i−1)+1)] + E[j_i(j_i+1)] + 2 E[m_(i−1)s_i],
    E[m_i²] = E[m_(i−1)²] + E[s_i²] + 2 E[m_(i−1)s_i] + E[ξ_i²].

The mean weight accumulates unchanged. The weight variance increases over the independent noiseless sum by V=sum_i E[ξ_i²]≤Mv by martingale orthogonality. For the terminal polarized reference of spin R=32 the conditional readout mean is m_M and its variance is [J_M(J_M+1)−m_M²−m_M]/(2R) by RST1. Subtraction of the recursions shows that the expected reference variance is the sum of the fresh per-batch reference variances **minus** V/(2R). Hence the total variance price is exactly (1−1/(2R))V on the unscaled sum. No assumption that individual sector probabilities are unchanged is needed.

## DSP3 · PROVED · Finite risk comparison

Use the BRP3 independent-reference upper bound before label errors. There are two pools, each with coefficient sqrt(2)/(2MncL) on its secondary sum in the final vector. Here n=8, c=10/11 and L is the midpoint from DSA3. Thus the extra term in 100000 times risk before projection is bounded by

    (100000/92320) · 2(1−1/64)v/(8 c² L²).

The BRP3 bound is applicable because its tightened variance proof simply dropped the nonpositive alternating cross sum, precisely the zero-cross baseline here. Bias and the audit law are unchanged. For v≤0.03 the added term is below 0.01. Including the conservative 0.004 terminal label allowance gives a constant below 3.937 versus the individual adaptive lower bound above 3.94. The gap is small. This is a worst-risk statement on the certified pointer phase class and under the separate population assumptions. The random-cut test does not certify storage noise. Independently choosing the 17 rotations costs 11540 draws, or they can be replaced by a trusted dephasing operation. The comparison excludes their physical cost and the cost of maintaining the stored population labels.

## DSP4 · NO-GO · A small second moment alone is insufficient asymptotically

Consider increasing equal pool sizes, fixed n=8, noiseless intrabatch phase path and exact normalization L=1. Let x=1/2,y=0. In the pool with x as secondary coordinate, subtract one with probability p=0.03 independently at each step whenever the pre-update weight is strictly positive. Otherwise hold. This operation stays within its sector, has conditional second moment at most 0.03 and violates zero drift. Leave the other pool untouched.

The incoming secondary weights are bounded iid with mean μ=nc x/sqrt(2)>p. The actual accumulated weight is bounded below by the sum of incoming weights minus all Bernoulli proposals. By the strong law this lower process grows linearly almost surely, so after a finite random time every proposal is applied. Therefore m_M/M tends to μ−p almost surely and in mean by boundedness. Terminal readout is conditionally unbiased for that weight. The combined raw x estimate has limiting bias −p/(sqrt(2)nc), while the y estimate has mean zero. The raw norm is below four by BRP2, so at radius 1/2 disk projection can reduce squared distance by at most a factor 81. Jensen thus bounds limiting inferior projected risk below by p²/(162 n² c²)>0. The example precludes general inverse-count scaling from the second moment alone. It does not prove failure at exactly 100000 slots.

## OPEN

The experiment needs a verified population-preserving basis and a bound on directional bias. Test cancellation of biased nearest-neighbor transitions by relabelling or independent storage checks. No thermal, device or independent priority verdict follows.
