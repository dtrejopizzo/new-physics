# Matched output losses and imperfect source rotations
## Record check
[Source screen](bibliography/), [disk](../phase-2678-complement-disk/LAW.md), [calibration](../phase-2679-rotation-calibration/LAW.md). Reopen RC2679 with vacuum ports and fixed imperfect quarter turns. The passive reference changes to matched detector loss. No claim against the lossless reference at 80 percent transmission. Priority open.

## LD2680A · CONDITIONAL · Channel
Use CD2678 and RC2679, radius b=0.1, 90900 samples, 9100 standards, |w−1|≤0.01, WT=2000. After either receiver's mode conversion, before occupation readout, independently mix each counted mode with an empty port at common particle transmission η. Each measured bit then flips independently with common probability p. Both parameters are fixed in a specified cell of width 0.002 each for the pointwise comparison, or unknown throughout the range for the joint minimax test. This cell is prior apparatus information, not estimated from the trial budget. The passive oracle knows exact values. No lost trial is removed. These losses do not model attenuation before pairing.

For the paired protocol let the kth input turn have angle kπ/2+δ_k with fixed |δ_k|≤0.01 rad, common to standards and unknowns. Add independent jitter as in RC2679E (RMS about an arbitrary common phase ≤0.2 rad). The turns affect only the specified input coherence, not the spectator. Other controls and the independent-copy assumption remain ideal. Passive access may choose arbitrary full-line modes adaptively between trials.

## LD2680B · PROVED · Detector action
The vacuum dilation maps |1,0〉 to sqrt(η)|1,0〉+sqrt(1−η)|0,1〉 up to phases and fixes vacuum. Tracing the unused port gives diagonal click effect ηn. Distinct ports give product effects by evenness. After flips the conditional click mean is p+d n with d=η(1−2p). Thus the coincidence slope is multiplied by d² whenever both input marginals are constant. This holds for either receiver: each single output occupation is quadratic, and the disk changes no two-point function including anomalous terms. The measured signed parity mean before cycling is consequently c+Re(a z), with

    d²·0.999599·0.98 ≤ |a| ≤ d².

The offset need not be known. The lower bound uses CD2678D and the jitter phasor bound, the upper uses positivity on the unit disk before detector noise.

## LD2680C · PROVED · Passive oracle
The ideal center floor of RC2679B and opposite slopes give a component of weight w₀ (projected wedge norm squared) with probabilities (1+t,2−t,2−t,1+t)/6 for |t|≤b, plus a parameter-independent nonnegative remainder. For w₀=0 there is no information. Otherwise the gradient of t has norm ≤1. Applying the stochastic detector channel, this component has marginal s=p+d/2, coincidence q=s²−d²(1/12−t/6) and other probabilities s−q twice and 1−2s+q. Dropping the nonnegative remainder in denominators and bounding w₀ by one gives trace at most

    H(t)=d⁴ [1/q + 2/(s−q) + 1/(1−2s+q)] / 36.

Convexity gives the maximum at ±b. The adaptive score and prior argument RC2679C gives L=4/(2400+100000 max H) as a lower bound on worst squared error. For cell enclosures let subscripts l,h denote lower and upper bounds. d increases in η and decreases in p, s increases in both. At either endpoint put A=1/12−t/6. Use d_h in the numerator and lower denominators s_l²−d_h² A, s_l(1−s_h)+d_l² A, (1−s_h)²−d_h² A respectively. F checks positivity.

## LD2680D · PROVED · Calibration with image term
The four-phase average of sign times 2i^(−k) now has mean

    μ(z)=αz+β conjugate(z),
    α=a mean_k exp(iδ_k),   β=conjugate(a) mean_k (−1)^k exp(−iδ_k).

Hence |β|≤0.01d_h² by subtracting 1 in the alternating sum. Also |α|≥g=d_l²·0.999599·0.98·0.99995 by the cosine bound. The two real output rows can be nonorthogonal. Use |α|+|β|≤1.01d_h² for the operator norm. In particular |μ(1)−μ(w)|≤0.0101d_h². The smallest singular value is at least g−0.01d_h², strictly positive in the stated range.

Let Y,Z denote independent sample and standard averages. Their mean squared fluctuations are at most 4/n and 4/m. Use the regularized inverse h of RC2679D with floor g and project Yh(Z) to the disk. Conditional centering of Y removes its noise cross term. Apply the stable division inequality to α and use the triangle inequality in mean square on

    z(αh(Z)−1)+β conjugate(z) h(Z).

Since |α−μ(w)|≤0.01|α|+|β|, a direct bound would pay twice for β. More sharply compare using α as above but keep the single standard bias inside the square root. This yields

    U = [4/n + b² ( sqrt(4/m+(0.02d_h²)²) + 0.01d_h² )²] / g².

An alternative bound treats β conjugate(w) as an additive error in the L² triangle inequality, leaving only α(1−w) inside the root. Thus also

    U' = [4/n + b² ( sqrt(4/m+(0.01d_h²)²) + 0.02d_h² )²] / g².

F uses U' with the root rounded up to 0.0234. No assumption that the distorted response is complex linear is needed.

## LD2680E · PROVED · Information lost by parity
Consider separately the exact full-line disk without jitter or flips, 0<η≤1. The paired setting has constant ideal marginals 1/2 by the maximally mixed one-body matrix and zero anomalous moments. Its ideal parity slope has norm one and zero intercept. Thus after thinning the center coincidence is η²/4, marginal η/2 and word slope norm η²/4. The sharp passive center trace is H(0) by the attaining plane of RC2679B. Its coincidence is η²/6 and word slope norm η²/6. Each paired center probability is at most 3/2 times the corresponding passive one: for 00 the common term 1−η is nonnegative, and the single-click probabilities only decrease. Thus keeping both bits gives at least 3/2 times the optimal passive center Fisher trace for every positive transmission in this ideal limit.

Parity alone has center intercept of magnitude (1−η)² and slope norm η². At η=1/4 its trace η⁴/[1−(1−η)⁴] is below even the passive coincidence contribution η²/6. This refutes universal superiority of parity compression. It does not extend the finite-aperture risk comparison to arbitrarily small transmission.

## LD2680F · NUMERICAL · Matched risk
[Code](checks/control.py), [results](experiments/control.txt). First interval attempt with width 0.01 returned a worst bound ratio above one (about 1.078). Subdivision after inspection into 2000 closed cells of width 0.002 covering η∈[0.8,1], p∈[0,0.04] gives U'/L<0.96 in every cell with its own floor g. At known η=0.8,p=0.04 the ratio is below 0.89. These are sufficient bounds for matched hardware. The cell guarantee does not supply one universal estimator without detector specifications.

Post-design extension · A single estimator works for joint minimax risk over the whole rectangle. Use U with d_l=0.736 and d_h=1, rounding the square root up to 0.029. For the passive lower bound fix the admissible point η=0.8,p=0.04, granting its exact parameters to the passive arm. The resulting ratio is below 0.95. This compares worst cases over the rectangle. It does not give a pointwise comparison at every detector with that one floor.
