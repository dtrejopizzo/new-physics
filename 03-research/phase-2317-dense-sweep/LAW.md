# Dense support under a thermal sweep
## Record check
[2316 B–D](../phase-2316-mirror-search/LAW.md) treated a single line. Searches for dense mirrored spectra and sweep with Fano across the record including context found no dense sweep theorem. [Metadata screen](bibliography/). The pilot and the sweep interval are essential restrictions.

## DS2317A · CONDITIONAL · Experiment
Use the nominal single blank of 2316, fixed known positive temperature, fixed c and only commands b=c M_{−s}u/K for real K≤s≤1.5K. Each fresh blank costs one attempted block. The policy can adapt s but sees only these blanks. Choose real smooth compactly supported u in I with unit norm and translates M_{4j}u mutually orthogonal. Indeed take a smooth compact bump positive on [−1/4,1/4], divide by the square root of the sum of squares of its translates by multiples of 1/4 and multiply by 2. Its squared periodization is 4, proving both assertions by integration.

Let L be a sufficiently large fixed multiple of four. Use all full consecutive cells of length 4L starting at the first multiple of 4L above 1.1K and ending below 1.3K. There are m comparable to K. Each cell i with left endpoint x_i has one line k_i=x_i+L or x_i+3L, with unknown sign σ_i. Include a known pilot p at the multiple of four nearest 1.6K. Define

    a=(K log K)^(-1/2),   H=M_p+a Σ_i σ_i M_{k_i},    R=H+conj(H).
    F=1+εR/K   or   F=exp(iεR/K).

Restrict to ||H||∞≤B for a sufficiently large fixed B. Then ||H'||∞=O(K) by the polynomial derivative bound (on radius 1+1/K the polynomial is bounded by B(1+1/K)^{2K} by the reversed polynomial maximum principle, then apply Cauchy on radius 1/K). Small fixed known ε ensures physical profile slack. The target is normalized Hamming error of the m site choices, independent of signs and profile type.

## DS2317B · PROVED · Uniform nonlinear reduction
With D of 2316B and C its thermal multiplier let

    Z=√C (M_s u conj(H)),   Q=K⁴ Pr(click)/(cε)².

Then Q=||Z||²+O(K^−2) uniformly. To see this, scale the capture row by K²/(cε). The survival multiplier is 1+O(K^−2) because |b|=O(K^−1). Its profile-independent part exp(−∫|b|²/2) differs from one by O(K^−2) in every fixed smooth norm, while its remaining difference is O(K^−3) in sup norm. Thus the scaled carrier alone with the smooth survival part is killed to arbitrary order by √C and the remaining survival errors cost O(K^−2) in row norm after retaining the linear term. The linear positive shifts are likewise negligible by 2316B and polynomial coefficient sum. The linear negative shifts give Z up to unit phase. The cubic and higher Taylor remainder costs O(K^−2) in scaled norm.

For phase modulation the quadratic row is O(K^−1) in norm. Its frequencies before shifting by s are pair sums, differences and their negatives, separated from all negative first harmonics by at least 0.5K for large K (differences at most 0.51K, sums at least 2.2K). Its cross term with Z is negligible to arbitrary order. Indeed shifted copies of û separated by d have absolute product integral O_N((1+|d|)^−N) by splitting at half the separation and using Schwartz decay, even with multiplier C. Coefficient sums grow at most polynomially. This proves the reduction including the quadratic square.

## DS2317C · PROVED · Locality and decoding
For frequencies k,l write G_kl for the C-weighted inner product of M_{s−k}u and M_{s−l}u. Off diagonal, for every N,

    |G_kl| ≤ C_N (1+|s−k|)^−N (1+|k−l|)^−N.

Indeed the preceding separation bound gives the second factor alone with exponent 2N. For s≥k the thermal tail gives the first alone with exponent 2N by Cauchy–Schwarz. For s<k replace C by C−1 by orthogonality and use the opposite tail. Take the geometric mean. Diagonals are D(s−k), differing from 1_{k>s} by O_N((1+|s−k|)^−N) by the same tails. Pilot errors are superpolynomial across the sweep.

At s=x_i+2L all lines are at least L away. Replacing G by the sharp diagonal gives

    Q=1+a²(m−i+bit_i)+error,

with cells numbered from one and bit one for the upper line. The off-diagonal and diagonal tail errors are bounded by C a²/L² by summing the preceding bounds with N=3 over distinct integer sites, plus negligible pilot errors. Fix L so this is below a²/8. Since K^−2=o(a²), total error is below a²/4 eventually. Throughout the sweep Q is bounded above by a constant by B and below by 1/2 by pilot separation and positivity of the remaining Gram matrix.

Use ceil(K⁶ log⁴ K) blanks per midpoint and round after subtracting the known offset and dividing by a². The scaled empirical Q has variance O(K⁴/(K⁶ log⁴ K)), so Chebyshev gives O(1/log² K) bit error uniformly. This proves vanishing expected fraction in O(K⁷ log⁴ K) blocks.

## DS2317D · PROVED · Adaptive lower bound
Fix signs for a moment. For two admissible words differing at i, the Q difference is bounded by

    C_L a² (1+|s−x_i|)^−2 + O(K^−2).

Indeed outside the cell both candidate diagonals have the same step, and inside increase C_L. Sum the off-diagonal bound over all other sites, using pilot separation. Therefore the sum over admissible neighbors of squared Q differences is O(a⁴+m K^−4)=O(a⁴). The Bernoulli relative entropy is bounded by squared probability difference divided by the second variance (apply log t≤t−1). By C the sum of outgoing one-step divergences is O(K^−4 a⁴) uniformly. For each word, summing over histories by the likelihood chain rule gives O(n K^−4 a⁴) for the outgoing history divergences, since all comparisons use the same policy on a given prefix. Independent policy seeds may be included.

There exist fixed signs leaving a 1−o(1) fraction of words admissible. For each word choose independent fair signs. At a fixed t each real or imaginary random sum has moment generating function bounded by exp(m a² t'²/2) at argument t' by cosh z≤exp(z²/2). Exponential Markov and a union bound on a K³ point grid give failure o(1) for large B since m a²≤1/log K. Between grid points the crude derivative O(K²) suffices. Average over words and fix signs. Removing bad vertices removes at most o(m 2^m) directed edges.

For each surviving undirected edge the two endpoint errors on its differing bit sum to at least one minus history total variation by the event definition. Total variation is bounded by the square root of divergence (Jensen gives affinity ≥exp(−KL/2), then Cauchy–Schwarz on square roots). Averaging over surviving edges and using the outgoing sum gives mean variation O(√(n K^−4 a⁴/m)). Thus even with the fixed signs disclosed, worst expected error fraction is at least 1/2−o(1) when n=o(K⁷ log² K). This holds separately for each modulation type. Together with C the polynomial power is seven.

## DS2317E · NUMERICAL · Scope
[Exact control](checks/control.py) checks sharp diagonal decoding and cube edge counts only. This result concerns dense support in a fixed sweep family. Arbitrary waveforms, use of the source rail, removal of the pilot, and bare pair minimax rates remain open. In particular this does not transfer a seventh power to the full experiment.
