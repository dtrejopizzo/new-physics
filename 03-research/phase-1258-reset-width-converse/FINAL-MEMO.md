# CLOSED · Emission leakage forces a coefficient gap

## Record check

[Design](DESIGN.md), [screen](bibliography/), [SL1257A](../phase-1257-single-ladder-efficiency/FINAL-MEMO.md), [shared optimum](../phase-1241-shared-reference-risk/FINAL-MEMO.md). Keep N launches, fixed p>0, d/√N→λ>0, stable equatorial phase and sine reference. Condition on flags with n survivors and a known translation of the reference into 0,…,W (grant the decoder this translation). Consider invariant instruments with an irreversible outgoing occupation bit y per survivor. On tracing the other pointer outcomes for the y marginal, the law for symmetric weight J and starting charge q is the classical recursion

    x uniform among n-bit strings of weight J,
    z_i=q_{i−1}+x_i,  y_i=1{U_i≤t_i(z_i)},  q_i=z_i−y_i,

with independent uniform U_i and nondecreasing t_i from t_i(0)=0 to t_i(W+1)=1. Schedules may depend on flags and independent coins fixed in advance, but not on previous readout values. This includes SL1257A: summing the Fourier pointers forces identical incoming bits in bra and ket at each step, leaving squared emission amplitudes. The emitted bits must be measured or decohered, not coherently returned. Allow all subsequent decoding of the remaining records consistent with invariance. This is a restriction on the acquisition channel, not a universal memory assumption.

## RW1258A · PROVED · A necessary charge response

Take k=floor(n/16), n large. Let Y be the sum of the first k emissions and X the sum of the first k input bits. Use the same uniform thresholds across coupled runs. Starting one charge higher with the same bits, the two memories stay one apart until an additional emission makes them equal forever. Let G be the indicator that this happens through step k. The difference in Y is G.

On any path with x_i=0, flipping that bit to one for i≤k increases Y by zero or one and by at most G. Indeed if the original pair had not met before i, the flipped lower path at i sees exactly the higher path's pre-emission weight and agrees with it thereafter. If they already met then G=1 and the injected unit can produce at most one excess emission. These facts allow arbitrary flat spots.

First take independent fair bits. Flipping one coordinate from zero to one contributes one quarter of its mean output difference to Cov(Y,X). Since E[G | x_i=0]≤2 E G,

    Cov(Y,X) ≤ k E G / 2.

Conversely f(x)=E[Y | X=x] is nondecreasing by coupling uniform subsets by inclusion. Conservation gives q+x−W≤f(x)≤q+x. For independent copies X,X' the covariance equals half the mean of (X−X')(f(X)−f(X')). Fix W≤K√N and n≥pN/2. Choose a constant b with b√k≥W for all sufficiently large N, for example 9(K+1)/√p. The events X≥k/2+b√k and X'≤k/2−b√k each have probabilities bounded below by a positive constant by the fair binomial central limit theorem. On their intersection the product is at least 2b²k and elsewhere nonnegative. Hence E G≥γ(K,p)>0 uniformly in the schedule and q<W. This tail argument is asymptotic and may have a small constant.

## RW1258B · PROVED · From charge response to lost phase precision

Compare (q+1,J) with (q,J+1). Draw x uniformly at weight J and add one uniformly selected zero for the second experiment. Its Y differs from the unflipped lower output by at most G and is unchanged if the selected slot exceeds k. Conditional on x and thresholds the probability of selecting a slot through k is at most k/(n−J). Consequently the difference Δ_J of the two mean outputs lies in [0,1] and for J≤3n/4 is at least (3/4) E[G | J]. Averaging over the fair binomial J recovers the preceding fair-bit experiment. Outside [n/4,3n/4] the mass vanishes exponentially. On this interval √(P_n(J)P_n(J+1))≥P_n(J)/2 for large n. Thus the weighted sum of Δ_J² with these affinity weights is bounded below by a positive constant, by Cauchy-Schwarz and RW1258A.

For either fixed input weight Var Y≤2k. Reveal the first k bits without replacement and then the k thresholds. Each bit revelation changes the two conditional forecasts by at most two: couple the remaining subsets by one extra bit, for a total of at most two changed slots. A threshold change alters the immediate emission by at most one, and the resulting opposite memory difference can only cancel that change later. The conditional variance of each martingale increment is therefore at most one for a bit and 1/4 for a threshold by the range bound. Summing proves the stated estimate.

For the two Y laws let H² be the sum of squared differences of their square roots. Center Y at the midpoint of their means, factor the probability difference and use Cauchy-Schwarz to obtain Δ_J²≤H²(8k+1). The distinction between adjacent sectors therefore costs order at least 1/N after averaging.

Indeed twirl the input over total weight as permitted by invariance. For each adjacent edge (q+1,J),(q,J+1) of the harmonic functional, the attainable matrix element of a first-moment contraction is bounded by the affinity of the corresponding Y laws. To see this, dilate each Y branch separately and bound its matrix element by the product of branch norms, even allowing Y to be read out. The ideal optimum aligns every edge. Thus excess uniform risk, and hence excess worst risk above the ideal minimax value, is at least

    Σ_l r_l r_{l−1} Σ_{J<n} √(P_n(J)P_n(J+1)) H²_{l,J},

with q the translated l−1. The sine adjacency sum tends to one. The flag event n≥pN/2 has probability tending to one. Therefore for every fixed K the lower limit of N times excess risk is strictly positive. Combined with SL1257B, W/√N→∞ is necessary and sufficient for optimal leading precision in this monotone pointer family. It does not follow for arbitrary single-ladder instruments.

## RW1258C · PROVED · Polynomial penalty for the specific stationary reset

For SL1257A, t(z)=h_z²/(h_z²+h_{z+1}²), L=W+2. On [1,W] the odds lie between 1/16 and 16 because adjacent products i(L−i) differ by factors at most two. The derivative of log odds is 4[1/(z(z+1))+1/((L−z)(L−z−1))]. Multiplication by t(1−t) gives adjacent differences at least 1/(1000L²), also true at the two endpoints by direct substitution. Whenever a gap survives, the next common threshold therefore closes it with probability at least that amount. Thus E[G | J]≥1−exp(−k/(1000L²)) for every J. Substituting in RW1258B yields a lower bound of order N⁻¹ min(1,N²/L⁴) on excess risk for this reset, with constants depending on p. This lower bound covers any decoding, without asserting sharp constants.

[Exact checks](checks/reset.py) test coupling on deterministic threshold paths and the stationary finite differences. The [receipt](experiments/reset.txt) records their scope. The proof for all widths is analytic.

## OPEN

Can coupling the reset to previous outcomes or retaining coherent emissions evade this bound with fixed normalized dimension? The unrestricted gap between the early-access construction and the minimal representation remains. Device costs, noise and external priority are open.
