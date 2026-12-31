# CLOSED · A noisy control bit and an operational comparison

## Record check

[262-1](../phase-262-late-erasure/FINAL-MEMO.md) reopens with bit errors. Use [SWT1](../phase-261-swap-transfer/FINAL-MEMO.md) and [URL1](../phase-260-unequal-rails/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## NFR1 · PROVED · Any residual reliability suffices for strictness

Keep DFE2's interior assumptions and fair frame. The actual bit undoes the swap correctly. Only the copy available to the subsequent code operation passes through an independent binary symmetric channel of error ε. All bit records are excluded from both final tests. Take 0≤ε≤1/2 by relabeling. For a fixed central Pauli channel use the same mirrored polar scheme of DFE2. The averaged pass state conditional on the observed bit being zero has signal weights

    P'=(1−ε)P+εQ,    Q'=εP+(1−ε)Q.

Indeed the bit is fair and branch probabilities of passing coincide. Its two branch marginals are exchanged by the swap. The other observed bit gives the mirrored state. The central channel commutes with the swap, so the central distance is exactly as in SWT1 after averaging, independent of the bit error. The transfer optimization for this fixed channel is DFE2's sum of two norms with P',Q' replacing P,Q: the same compact convex minimax argument applies since the weights transform linearly. At the unique minimum-mass point of the hull the difference is multiplied by 1−2ε. Hence DFE2's strict proof still holds for every ε<1/2. At ε=1/2 the observed bit is independent of all physical inputs, so the average code channel is available under early erasure. This comparison does not cover an erroneous inverse swap.

## NFR2 · PROVED · A finite gap at two percent error

Set transmissions t=0.96, u=0.06, detector efficiencies 0.961,0.061, output visibility ξ=0.98 and ε=0.02. Thus m=0.51, r=0.24, and both incident noise occupations lie in [0,0.001]. Use central distance budget δ=0.70345, giving B=0.15 in SWT1. This is a high disturbance budget. The two efficiencies can be realized in the matched ideal port model with source efficiencies t/0.961 and u/0.061, all strictly below one. No claim of a calibrated apparatus follows.

For early erasure write v=(x,y) and G=M−vvᵀ as in SWT1. Take

    H=[[2.796,−0.932],[−0.932,3.425]],   w=(0.21053,0.132).

For H positive definite,

    2 tr √G ≤ tr H⁻¹ + tr HG ≤ tr H⁻¹ + tr HM − 2 wᵀHv + wᵀHw.

The first step is matrix Cauchy and arithmetic-geometric mean, the second drops a nonnegative square. The affine expression is maximized after dropping the total probability cap by putting all available B on the largest positive coefficient per unit cost among the three errors. Multiplying by ξm/2 gives **L < 0.35712** at vacuum for any early strategy meeting the budget there: the SWT1 twirl and converse already apply to vacuum alone.

For late coding choose Pauli errors (0,0.172,0.04375) on X,Y,Z, using the full budget. Thus x=0.21575,y=0.172 and covariance entries are A=x(1−x), D=y(1−y), C=y−xy. From URL1, P≥0.48·0.999 and Q≥0.03·0.999, by retaining only the transmitted contribution to each correct probability. Accordingly P'≥0.471·0.999 and Q'≥0.039·0.999. For positive weights p,q the response without ξ is

    √(Ap²+Dq²+2pq√(AD−C²)) + √(Aq²+Dp²+2pq√(AD−C²)).

Both partial derivatives are positive. Take the polar completion at the displayed lower weights and mirror for bit one. Its attained linear functional supports the norm sum there and has those partial derivatives by differentiability. It therefore works without knowing the bath and even for ε≤0.02: the derivative in the larger weight is at least the other by convexity and exchange symmetry. The [rational check](checks/noisy.py) certifies **L > 0.37950** uniformly. Thus the gap exceeds 0.02238 in transfer, not in success probability.

## NFR3 · CONDITIONAL · A 100000-shot vacuum challenge

Assume the above parameters and independent trials in calibrated vacuum, independent uniform input phases, trusted central budget compliance and the ideal two-copy signal code of ENR1. Phase labels are revealed for scoring only. Test early erasure against the displayed noisy late strategy. Measure (I±X)/4,(I±Z)/4 with respective cosine and sine labels on charge one, scoring cos(estimate−phase) and zero on failure. Its expectation is L/2 by ENR1. The conditional second moment is exactly 1/2 since opposite pairs each sum to I/2. Pass probability is at most m+0.001(2−2m)<0.511 even on the bath rectangle.

Report late if the sample mean exceeds 0.1845. For either tail with separation g from the corresponding mean bound, the error is at most

    exp(−100000 g²/[2(0.511/2+2g/3)]) < exp(−5) < 0.01.

Indeed centered scores have modulus ≤2 and variance ≤0.511/2. For either sign expand the exponential at positive s<3/2, bounding moments of order j≥2 by variance times 2^(j−2) and j!≥2·3^(j−2). This bounds the log moment by variance times s²/[2(1−2s/3)]. Multiply across independent trials and use Markov with s=g/(0.511/2+2g/3). The check verifies both exponents. This is a prospective power calculation, not an experiment. The early upper bound applies to the vacuum challenge, not necessarily to every bath. The test does not certify calibration or disturbance from the score data. It supplies neither a macroscopic gain nor a full shot budget including calibration.

## OPEN

Price uncertainty in the nuisance settings and central budget, including the trials needed to establish them. The thermal bath challenge and the bit flip of the actual inverse operation remain distinct tests.
