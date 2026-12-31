# CLOSED · Quantitative localization for moving controls
## Record check
[Screen](bibliography/). DERIVED. Extend [1546 B–F](../phase-1546-band-exponent/FINAL-MEMO.md) using the same variables, trial class and spectral normalization. The logarithmic smoothing order and matching geometric example are post-design. Fix H,D and 0<a≤π/2 with 0<r*<1. Write c=b/2 and h=(log c/c)^(2/3) for c>1. All implicit constants may depend on the fixed problem. This is an asymptotic argument, without a numerical onset.

## TL1547A · PROVED · Polynomial barrier losses
In 1546 C both o(c) terms can be taken O(log c) uniformly for r in any compact subinterval of (0,1). Keep p=1−x², ρ=χ/c² and z=atanh x.

For the reverse estimate in that proof take ε=η=c^(−2). The edge estimate costs a constant in exponential factor, the flux prefactor is polynomial, and the propagation length atanh(1−ε) is O(log c). Replace the crude C(η) term by the actual integral of |k_η'/k_η|. This is O(log c) because |(1−x²)(x²−ρ)| has a bounded number of monotonicity intervals for ρ≤3 and c^(−1)≤k_η≤3. The exterior mass estimate loses only a factor of order c². This proves the reverse bound.

For the forward estimate set k=√[(1−x²)(x²−r²)] on [r+c^(−2),1−c^(−2)]. Use inward variable s=−z and normalize sign to y(1)>0. Then y and y_s are nonnegative, y_ss≥c²k²y. Thus F=y+y_s/(ck) satisfies

    F_s ≥ (ck−|k_s/k|)F.

The integral of |k_s/k| is O(log c) by unimodality and k bounded below by a constant times c^(−1) on the shortened interval. The omitted portions of c I(r) are O(1) by the square root at r and inverse square root at one. At the inner end F grows at most polynomially by the normalized sup and derivative bounds of 1546 D. At the outer end F≥y(1). This proves the forward endpoint bound. The exterior argument of 1546 C has uniform constants on the stated compact set.

A local consequence is useful. For any fixed P>0 choose L sufficiently large. For every mode ρ≤r²,

    sup_{|x|≥r+Lh} |y(x)| ≤ c^(−P)

for all sufficiently large c. Indeed on [r+Lh/2,r+Lh] the transformed potential is at least a positive uniform constant times Lh, and the z length is at least Lh/2. The cosh comparison of 1546 C gives a decay factor ≤2 exp(−C c(Lh)^(3/2)) against a polynomial prefactor. Here c h^(3/2)=log c. Monotonicity and parity finish the estimate.

## TL1547B · PROVED · Synthesis at a moving spectral threshold
Let k=⌈log c⌉, d=K h with fixed K sufficiently large, and r=r*+4d. On the x scale take a central maximal physical envelope of duration r*+d, multiply by a constant to obtain physical area a, then convolve with 2k+2 centered unit-mass boxes each of radius d/(2k+2). The support is now |x|≤r*+2d. Since A'(r*)>0, both actuator inequalities have slack at least a fixed positive multiple of d. For derivatives in x of orders j≤2k the uniform bounds are C[(2k+2)/d]^j by differentiating different boxes as signed measures. The same estimates with a larger fixed base hold after multiplication by x.

We give details of the spectral projection error since pointwise convergence for fixed smooth trials is insufficient. For a discarded mode ρ≥r² put R=(ρ−x²)^(−1) on the support. There

    |R^(j)| ≤ C [d(1+ρ)]^(−1) j! (C/d)^j.

Indeed the factors √ρ±x stay separated from zero on complex circles of radius d/2 about the support, and for large ρ their product has modulus comparable to ρ. Apply the elementary Cauchy derivative bound. Set W=C₀ k/d with C₀ large enough for the box bounds and for 2k C/(dW)≤1/2. In the norm max_{j≤m} ||g^(j)||∞ / W^j for m≤2k, multiplication by R costs at most 2C/[d(1+ρ)] by Leibniz and a geometric series. Multiplication by p and p' costs a bounded factor. Applying L₀ costs C W² while reducing the available derivative count by two. Each iterate remains supported in the same interval. The box convolution has enough continuous derivatives for all integrations.

Iterating the identity of 1546 D exactly k times thus bounds each discarded coefficient by

    C [C₁ k²/(c² d³)]^k (1+ρ)^(−k).

Here C₁ is independent of K for all sufficiently large c. Choose K so the bracket is at most exp(−20), using k≤2 log c. The sum of the C¹ errors is then O(c^(−15)): the eigenfunction factor is O(c⁴(1+ρ)²), and Σ(1+ρ)^(2−k)=O(c) by χ_n≥n(n+1). As in 1546 D subtract the affine endpoint interpolant of the retained projection. Its C¹ size is at most exp(−c I(r)+O(log c)) by A and the O(c) mode count. Restore the area by a factor 1+O(c^(−15)). This preserves the slack and gives

    log q_s(b) ≤ −b I(r*) + O(b h).

Indeed I is locally Lipschitz inside (0,1) by the substitution in 1546 G. The same projection and endpoint procedure applies componentwise to bounded linear combinations of the trial and x times the trial, without needing area normalization for the latter.

## TL1547C · PROVED · Two-sided price and shape control
For every feasible sequence with log Q_b ≤ −b I(r*)+C b h, choose r=r*+K' h with K' sufficiently large depending on C. The derivative of I is strictly negative and bounded away from zero locally by differentiating the integral in 1546 G (its integrand derivative is negative on the interior). The reverse estimate in A makes the mass in ρ≥r² exponentially small in b h. Take P=8 in A. Summing the low modes gives sup norm O(c^(−7)) on |x|≥r+Lh by Cauchy–Schwarz. The full control has L² norm O(c^(−7)) there. Its fixed slew bound implies sup norm O(c^(−4)) there by integrating a one-sided triangle at its maximum, since the two exterior intervals have lengths bounded below.

Conversely choose the low-mode threshold r=r*−2Lh with the same L. If log Q_b < −b I(r)−b h, the same reasoning forces sup norm O(c^(−4)) outside the central duration r*−Lh. Then the norm area is at most A(r*−Lh)+O(c^(−4)) by the slew bound from both boundaries. This is less than a for large c, impossible. Thus

    0 ≤ log(q_s/q_v) ≤ O(b^(1/3) (log b)^(2/3)).

The first localization also implies that for the stated near-optimal sequences the norm is everywhere at most the central maximal envelope of duration r* plus O(h), because the envelope changes Lipschitzly with duration. Its integral L lies in [a,a+O(h)]. Let M=|∫u|. In the normalized arc-length clock the energy is L². Zero-speed portions may be deleted: with s(t)=∫₀ᵗ|u|/L, push |u|dt/L to uniform measure and use velocity L u/|u| at the generalized inverse. The integral equation is unchanged since q is constant on flat intervals. By [1543 C](../phase-1543-sharp-geometry/FINAL-MEMO.md), L²−M²=O(h). With e along the mean, ∫|u−e|u||² ≤2H(L−M)=O(h). The L¹ norm error relative to the central envelope is O(h) by the one-sided bound and its area a. Its squared L² error is O(h) by boundedness. Hence the distance in L² to the fixed-axis central envelope is O(√h).

## TL1547D · PROVED · A matching angular deviation within this price window
This order cannot generally be improved over that entire window for 0<a<π/2. In B choose the even trial g with physical area a+J h instead, for fixed J sufficiently large and then K large enough for slack. Use the vector (g,√h x g,0). Its norm is at most (1+h)g and the physical slope norm is bounded by D times the scaling factor of the unscaled envelope times (1+C h), by squaring the two components and using |dx/dt|=2. Thus increasing K pays for both corrections. Project and impose idle endpoints as in B, keeping each component within O(c^(−15)) of its trial. Reflection symmetry preserves zero transverse mean. The mean length is a+J h+o(h). The interaction estimate of 1545 A gives the absolute difference between the final real quaternion part and the cosine of this length at most (∫|v|)²/2≤h(a+o(1))²/2 for the transverse component v. Choose J sin a>a²/2. The real part is positive and below cos a for large c. A common rotation of the control axes now ensures displacement at least 2a. The tail satisfies the same upper price window by B.

The two time components are orthogonal by parity, with squared norms tending respectively to a positive constant and, after division by h for the second, to the positive second spatial moment of the squared envelope. The smaller eigenvalue of the two-axis Gram matrix is therefore of order h. Projection onto any constant axis leaves L² error at least a fixed multiple of √h. This is not a claim about exact minimizers.

## Decision
A bounded price ratio and any actual advantage remain OPEN. Separate radial support losses common to both control classes from the cost of transverse corrections near exact minimizers. All four gates and independent priority remain open.
