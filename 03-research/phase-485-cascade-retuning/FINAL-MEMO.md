# CLOSED · Retuning a mismatched passive cascade

## Record check

[484-1](../phase-484-cascade-action/FINAL-MEMO.md) reopens with fixed stage offsets. [Search](bibliography/). Priority OPEN. The radius four weight, mismatch budgets and scan transfer were selected after design. A factor-two projection normalization estimate was too loose. Orthogonality gives the sharper bound below.

## CRT1 · PROVED · Exact preparation correction

Keep CAB1 with 44 positive amplitudes l_i. Write λ_i=l_i²/2 and a_i=(λ_i−22)/(λ_i+22). All deviations are fixed across attempts. The calibration device alone is perturbed. In normalized action time, extend its emission map formally to the positive half-line as in PTC1. Its Laplace transform for a unit excitation at stage i is, up to a common sign,

    √(2λ_i)/(p+λ_i) ∏_{j>i} (p−λ_j)/(p+λ_j).

Indeed solving the scalar ODE in action time gives the first factor from initial data and each subsequent factor by eliminating a zero-initialized stage between input and output. All states decay by triangular stability, so integrated flux equals initial squared norm.

Set z=(p−22)/(p+22). Remove the factor √44/(p+22) from all transforms. Plancherel gives the circle norm with measure dθ/(2π) because on p=iω the absolute angular derivative is 44/(ω²+22²). The stage functions become

    k_a(z)=√(1−a²)/(1−az),    b_a(z)=(z−a)/(1−az),
    u_i=k_{a_i} ∏_{j>i} b_{a_j}.

In the space of square summable nonnegative Fourier coefficients, the orthogonal complement of b_a times this space is spanned by k_a. In fact multiplication by b_a is isometric by its unit boundary modulus, and its range equals that of z−a since 1−az has bounded analytic inverse. Orthogonality to (z−a)z^n forces consecutive coefficients in ratio a. Iteration gives the u_i as an orthonormal basis of the complement of B times the space, B=∏ b_{a_i}.

Let V be the normalized CAB2 target in these coordinates. Prepare the normalized coefficient vector of the orthogonal projection onto the u_i, i.e. take inner products against V and normalize. Only the first 44 Taylor terms of each u_i are needed because V is polynomial. For the unnormalized target these polynomial coefficients are

    V⁰_k = (−1)^k Σ_{i≥k} binomial(i,k)c[i] 2^(−i)/(√44·10^65),

by the Laplace transform of the CAB2 monomials. The full squared norm exceeds 1.112 by exact integration. This correction needs known stage constants but no knowledge of the incident pulse.

## CRT2 · PROVED · Balanced mismatch certificate

Assume |a_i|≤.01 and |Σ a_i|≤.001. Thus l_i/√44 lies between √(99/101) and √(101/99), with the additional aggregate constraint. The projection residual norm equals the nonnegative Fourier part norm of V/B by unitary boundary multiplication. Bound it by the absolute Laurent sum weighted by 4^n, which dominates the nonnegative coefficient norm and is submultiplicative by convolution. On the annulus .01<|z|<100,

    z^44/B = exp(Σ_{m≥1} (Σ_i a_i^m)(z^(−m)−z^m)/m).

At radius four the exponent has weighted norm at most

    L = .001(4+1/4) + 22[(.04)²/(1−.04)+(.0025)²/(1−.0025)].

The first-order term is suppressed by aggregate balance. Since z^(−44)V is strictly negative in frequency, multiply it by z^44/B−1 and bound the latter norm by L/(1−L). The [check](checks/retune.py) uses the CAB2 integers and √44>6. The residual δ is below .000067257. After normalizing the projection the squared distance is 2δ²/(1+√(1−δ²)), hence distance ≤1.001δ. A further fixed unit-vector preparation error ≤.0001 in Euclidean norm keeps total half-line amplitude error below .0002. The new action is Σ 44(1+a_i)/(1−a_i) ≤1936·101/99.

Without retuning a sufficient bound is |a_i|≤.0000007 with the same preparation error. To see this vary one stage at a time. Its upstream contribution is multiplied by b_a with derivative bounded on the circle by 2/(1−a²), since |1−z²|=2|Im z| and |1−az|²≥(1−a²)|Im z| for real a (square both sides to get remainder ((1+a²)Re z−2a)²). The stage's own kernel has derivative norm 1/(1−a²) by differentiating the inner product √((1−a²)(1−b²))/(1−ab) in both arguments at b=a. Downstream factors are isometries. Combining the two derivative bounds by Cauchy–Schwarz on the upstream and local input norms gives √5/(1−a²)<3. Telescoping gives the stated tolerance. These sufficient radii are not optimal thresholds.

## CRT3 · PROVED · Transferring amplitude error to the budget

Restrict to [0,1]. The perturbed release is at least (√.896−.0002)²>8/9. Normalizing both restricted amplitudes increases their distance to at most h=.0002/.94 because both norms exceed .94 and squared distance equals squared norm difference plus the product of norms times squared normalized distance. The coordinate change back to physical time is isometric with the square-root Jacobian. For every event, the square roots of its conditional probabilities differ by at most h by reverse triangle inequality on that event.

In [CTS3](../phase-482-causal-tag-supply/FINAL-MEMO.md) replace every nominal lower mass p by (√p−h)² and upper mass by (√p+h)², before multiplying by sample size. All lower roots used exceed h. This applies also to the exterior tolerance by contraposition. The deterministic witness geometry and monitor estimates still concern the original g. The [receipt](experiments/retune.txt) gives projection billionths followed by outward millionths for unsafe selection, nominal rejection, timing miss and combined risk at .90, .91 and .92 balanced efficiency. The checker rounds roots outward at 12 decimal places and bounds exponentials by Taylor sums with geometric remainder for upper bounds. With .90 tag detection and .90 balanced efficiency combined failure is below .099533 in the BCD3 availability class, counting 100000 attempts. Preparation calibration and determination of a_i are external design inputs, without allocated measurement trials.

## CRT4 · NO-GO · A common drift defeats the unchanged release certificate

Set all a_i=−.01 with nominal preparation. Then rates scale by 99/101 and the entire nominal emission is time-dilated, so release equals the nominal integral up to 99/101. CAB2 gives an upper bound (99/101)·1.0005²/1.112<8/9. Thus individual tolerances alone cannot guarantee the required tag probability for the unchanged preparation. This does not exclude retuning or alternative estimators.

## OPEN

Can common systematic drift be absorbed by a preparation designed for an interval of rates without separately measuring all 44 stage constants? Time-varying distortions and propagation delays remain outside this fixed proportional model.
