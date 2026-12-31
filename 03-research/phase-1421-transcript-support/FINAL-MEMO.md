# CLOSED · A transcript support converse
## Record check
[Coverage](bibliography/). DERIVED. Keep [CL1419](../phase-1419-causal-link/FINAL-MEMO.md) with the same prescheduled noiseless binary link, fixed deadline D, passive planes, late word and hard mode budget. The costs below are excess bits per attempted slot above [ER1418](../phase-1418-early-rate/FINAL-MEMO.md), at fixed t=−r. They cannot simply be added to the [DP1420](../phase-1420-delay-penalty/FINAL-MEMO.md) predictive penalty because the arguments charge overlapping entropy deficits.

## TS1421A · PROVED · Conditional inverse masks
Use capital X for flags. Grant all coins Z, independent of X, including future coins for rounding the fractional retained weights to an unfilled binary mask V. Given Z the schedule is fixed. Fill misses to obtain Y=V OR X. As in DP1420B the expected number of filled bits is o(n). The message plus the miss pattern determines Y given Z. Conditioning the entropy calculation there on Z gives

    expected bits ≥ n R* + K − o(n),

where K is the expected divergence in bits of the law of X given Y,Z from independent thinning of Y with survival 3/4. Indeed H(X|Z)=H(X), and the same cross entropy bound uses only expected mask size and success count.

Take k flags starting at i away from the right boundary. Condition on Z and flags strictly before i. Their true k-word law P is the forward kernel from the corresponding posterior row (1,x). The unfilled V window has at most 2^m possible words, where m counts scheduled uses from i through i+k−1+D inclusive. Earlier messages are fixed by causality and every coordinate has reached its deadline. This support statement need not hold for Y.

Write T for independent thinning on k bits. The unique inverse P*=T^{-1}P is a positive law. Indeed the same cone [−4/5,7/10] works for both the forward flag updates from the stationary start and the inverse mask updates of ER1418B. The [check](checks/local.py) tests all cleared inequalities on a multilinear box. Each next mask probability is at least 1/5, so every word has mass ≥5^(−k). For sharper bounds at t=0.90 the check enumerates mask masses at x=±4/5. Their sum on any fixed set is affine in x, so the larger of the two top-2^m sums bounds the mass of any reachable support. The exact products use a common integer denominator, with numerators initially multiples of five, so the division by five at readout is exact. Let d_m be the resulting lower bound on missing mass, zero for m≥k.

## TS1421B · PROVED · Cost of missing support
In the conditioned window let P' be the thinning of the conditional Y law and β the conditional probability that filling changed the window. For the missing set E, P*(E)≥d_m but Pr(Y in E)≤β. Define a signed test f on observed words by applying the transpose of the inverse thinning matrix to 1_E−1/2. For one bit, inverse columns for observations zero and one are (1,0) and (−1/3,4/3), in input order zero, one. Therefore

    E_P f − E_P' f ≥ d_m−β,    |f(w)|≤(5/3)^weight(w)/2.

This yields two bounds for divergence in bits. First, total variation is at least (3/5)^k (d_m−β)_+ by the uniform test range. Merging the positive likelihood difference set and its complement and applying binary curvature gives twice squared total variation. Second, squared root distance Σ(√P−√P')² is at most divergence in bits by −log u≥1−u applied to the square-root likelihood ratio in natural logs. Cauchy on the difference and sum of roots bounds the squared test difference by this distance times twice the sum of the two second moments. Under P each successive conditional flag probability is ≤5/8. Under P' condition first on the mask. Thus the second moments are at most (19/9)^k/4 and (7/3)^k/4 respectively. In all,

    D(P||P') ≥ A_k (d_m−β)_+²,
    A_k=max{2(9/25)^k, 2/[(19/9)^k+(7/3)^k]}.

The expected divergence on this window is bounded above by the sum of its k chain increments of K: condition additionally on Y for the product reference, then forget Y in both laws by log-sum. The β correction to A_k d_m² costs at most 2A_k β. Summed over starts it is o(n) for fixed k because each filled location appears at most k times. This is why the proof tolerates approximate quantum retention.

## TS1421C · PROVED · Capacity penalty
Any affine minorant a−b m of A_k d_m² on integers 0 through k with b≥0 works also above k. Summing the window inequalities charges each divergence increment at most k times and each transmitted bit at most k+D times. Hence for any upper bound U on R*,

    R_D − R* ≥ [a−b(k+D)U] / [k+b(k+D)].

This proof needs no correlation with a future flag. For any D choose k with k>(k+D)U, possible since U=0.459148 suffices by ER1418. Using d_m≥5^(−k) for m<k, the line A_k 25^(−k)(1−m/k) already proves strictness.

Post-design refinement: replace a single cutoff on m by all lines through two integer costs, retaining only valid minorants. The [output](experiments/local.txt) at D=12, t=0.90 and U=0.456300 gives a gap ≥0.0000000620778086 for k=13, contacts 11 and 12. The predictive bound was about 1.73·10^(−15). This remains a small lower bound, not a measured latency cost. For independent fair flags the same classical covering argument uses inverse mask probabilities 2^weight/3^k and U=0.459148. It gives a gap ≥0.0000001002489752 at k=13. Here the block optimum for the classical miss criterion follows by the same entropy and type arguments of ER1418 with iid masks. No quantum converse at r=0 follows since the physical mismatch step there degenerates.

Next test whether the coding limit transfers to an electron source with coherent, noncommuting dynamics rather than further optimizing these small constants. The present link and flag model are ideal. All gates OPEN.
