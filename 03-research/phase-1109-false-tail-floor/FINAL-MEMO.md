# CLOSED · A logarithmic obstruction from false tail reports

## Record check

[1108](../phase-1108-shared-collector-separation/FINAL-MEMO.md) used a small absolute sea error. [1107](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md) compared two source preparations. Here the latter comparison is made behind the former collector. [Screen](bibliography/) incomplete. [Checks](checks/) cover scalar bounds. No priority claim.

## FTF1109A · PROVED · Scope and conclusion

Keep [FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md), K=M+3+D, L=log(1/δ), one interval, one positive band above a sharp filled sea. Use dimensionless frequency ν=ET/(2πℏ), duration one, band width S, upper edge R≥S. The K orthonormal collected modes each see their corresponding active input with amplitude √p, p=1/4, and no other bank overlap. The active inputs are head, selected first rails and register. The orthogonal residual ports have independent Bernoulli occupancies λ_i with η=Σ λ_i=o(1). This independence can be arranged in 1108: rotate the collector to diagonalize its compressed sea covariance and rotate the assigned active input frame in tandem before encoding. The negative-energy projection annihilates the input band, so residual covariance is the collector covariance divided by 1−p.

Compare optimal explained payoffs over all even POVMs of these K modes on the original and fair head-sign randomized sources. Positive contrast Ω(δ) requires

    S=Ω(M),     R=Ω(L).

For a fixed positive band with fixed finite upper-edge to width ratio, the necessary aperture order is therefore M+L. This order is attainable for the collector class below. This is not a lower bound for every local CAR observable, nor a bound on the difference of two architectures' baseline payoffs.

## FTF1109B · PROVED · Quantitative leakage

Let g be any one collected mode and F its Fourier transform in centered dimensionless time. Its positive band mass is at least p. Put H=max(1,R), N=ceil(64H). On the real line |F^(N)|≤π^N by differentiating under the integral and using unit norm. Write b for its negative-frequency mass. Divide [−H,0] into N equal cells. In the middle half of each choose a point where |F|≤√(2Nb/H) by averaging. Ordered nodes are separated by at least H/(2N) per index step.

Interpolate at these nodes. For x in [0,H] the sum of absolute Lagrange weights is bounded by

    (4N)^(N−1) 2^(N−1)/(N−1)! ≤ 64^(N−1)

using (N−1)!≥((N−1)/e)^(N−1). The real interpolation remainder applied to each component gives complex error at most 2(2πeH/N)^N ≤ 2·2^(−N). Somewhere on the band |F|≥√(p/H). The remainder is at most half this since N≥64H and 2^N≥N. Hence

    b ≥ p / (8N 64^(2N−2)).

In particular λ_min ≥ exp(−C H) for a universal C. No eigenfunction asymptotics are needed.

## FTF1109C · PROVED · A penalized output sector

Let P project onto exactly one collected selected tail electron, one register electron and no head electron. In the dephased experiment the mean and signed score operators are block diagonal across the three bank occupation counts. Indeed the source after tracing unused directions is invariant under independent bank phases, the attenuators respect those phases, and residual states are diagonal. Selected rails two and three have no collector overlap. The dephased signed moments restricted to P vanish: the unselected sector traces all rails, the selected sector sees only rail one and the diagonal score entries vanish, and on the head sector a zero-head outcome traces a diagonal effect on the incoming head. For the latter assertion independent single-mode attenuation with diagonal ports makes the all-empty effect diagonal, and Bob is independent of head rail. All scores on the head are off diagonal. This argument uses the Jordan products with the rail-scalar diagonal blocks, not a classical independence assumption on the original coherent source.

Consequently for any report POVM F with second moment Q, its dephased payoff deficit relative to the optimum is at least Tr(P W_d P Q), W_d the collected dephased mean. Pinch by P and replace all reports there by zero to see this. The unselected sector alone has mass (n−M)/(4n)≥1/8 eventually. With exactly residual tail port j occupied and all others empty, its probability weight conditional on this sector is at least λ_j(1−η). The extra electron enters with probability 1−p and Bob's uniform electron with probability p. Thus for a fixed c₀>0,

    P W_d P ≥ c₀ λ_min P/D.

This counts all M possible false tails without dividing their individual weights by M.

## FTF1109D · PROVED · Coherent increment

For any F let q=Tr(PQ)/D. The contribution to the payoff difference from nonvacuum residual configurations is O(tη), t=δ/128. Indeed their total probability is at most η, and the input mean difference and each signed difference have trace norm O(t) by the isometry V, bounded rail matrices and register normalization. All output moments are bounded, uniformly in the port number.

On vacuum residuals, only the selected first-rail coupling survives. Losing A kills it because head and tail losses are orthogonal. Losing B costs O(t/√M) by Weyl traces. When both arrive, each signed coupling and mean coupling maps a head and register subspace to P, with Hilbert–Schmidt norm O(t/√D) by V*V=I and normalization 1/(3D). For each first moment X, X²≤Q by POVM dilation, and Q²≤3Q by cube reports. Hence ||PX||_HS≤√(Dq) and ||PQ||_HS≤√(3Dq). Pairing the off-diagonal blocks bounds the coherent increment by O(t√q). Subtract the dephased deficit and maximize over q≥0. The optimal payoff contrast is at most

    C₁(tη + t/√M + t²/λ_min).

Thus Ω(δ) contrast forces λ_min=O(δ) and B gives R=Ω(L). The S bound is 1107 MAC2 since a collected POVM is local. In particular even vanishing total sea noise can destroy linear contrast if its individual false-tail floor is too large.

## FTF1109E · PROVED · Attainment and limits

In 1108 take k=ceil(8(K+L)), carrier C=128K+8k, and use a physical band with fixed center-to-width ratio 2. Set S=C/2. Then S/2≥32K and the narrower design band fits inside the available band. Use just that subband and diagonalize the sea as in A. The sea error is o(δ). With vacuum ports the dephased optimum is at most apP₀+O(δ²) by the head-only bound, where a=3/4 and P₀=4c²/3 as in 1108. The unselected sector has zero score and the selected mass is O(δ²). The adaptive scheme attains a positive linear increment over this bound. Uniform sea replacement preserves the gap. Any other fixed positive band contains a fixed narrower interval with center-to-width ratio at least two. Center the design there, using the same T scaling with a changed constant so that its dimensionless center equals C and its width covers 64K when possible. For an arbitrarily narrow available band this last width condition may fail at C. In that case increase the dimensionless center to max(C,64K times the fixed center-to-width ratio), which only improves the negative-frequency estimate. This proves the stated order.

## Next decision · OPEN

Does the obstruction survive if the residual covariance is not diagonal in the encoding basis or if the receiver can access extra modes correlated with false clicks? The floor argument cannot simply reveal residual occupations to the receiver. An architectural separation on a noisy dephased baseline alone would not certify coherence recovery. Hardware and priority remain open.
