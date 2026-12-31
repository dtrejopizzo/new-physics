# CLOSED · One noisy binary measurement on the full aperture

## Record check

[308-1](../phase-308-equal-bits/FINAL-MEMO.md) reopens by allowing all one-copy effects. Use the [JSL1–2](../phase-307-joint-slope/FINAL-MEMO.md) slope family and the [RES4](../phase-304-noisy-scan/FINAL-MEMO.md) covariance argument. [Search](bibliography/). Priority OPEN.

## BAF1 · PROVED · A uniform differentiable two-mode comparison

Let Kθ be the aperture covariance on I=[−1/2,1/2] for occupation 1/2+θu on [−1,1], |θ|≤1/2, zero elsewhere. Factor Kθ=W(I+2θu)W* using normalized frequency measure du/2 and kernel exp(itu)/√(2π). Let P project onto 1,√3u in that measure. Put Cθ=WP(I+2θu)PW*. In the normalized images of these two vectors, orthogonal by parity, Cθ has diagonal a,b and off-diagonal cθ, c=2√(ab/3). Write D=1/(2π).

We have D(1−1/36)≤a≤D by averaging cos(ut)≥1−u²t²/2 and squaring. Also b≤D/36 by |sin(ut)|≤|ut|. The squared Hilbert-Schmidt remainder is bounded by

    ||W(I−P)||²_HS ≤ R = D[(4/45)/320 + 1/(7·448·36)].

Indeed the even residual is the variance of cos(tu), bounded by t⁴ Var(u²)/4 using its Lipschitz constant in u² and the independent-copy variance identity. For the odd residual use the trial approximation tu with pointwise error ≤|tu|³/6. Integrate the time powers. For the derivative only the linear frequency basis vector couples across P, with residual norm 2√(4/15) under multiplication by 2u (subtract its constant component). Consequently

    ||K'−C'||₁ ≤ T = 8√(bR/15)+2R,     ||Kθ−Cθ||₁ ≤ e = R+hT

for |θ|≤h, by summing both cross terms and bounding the residual block by twice its squared Hilbert-Schmidt norm.

For any full Fock effect let p and p̃ be its two probabilities. Then

    |p−p̃|≤e,      |p'−p̃'|≤T+4ce.

The first bound is RES4. For the second, in finite dimension the mixed derivative of a Wick probability in unit rank-one projection directions has absolute value at most two. Resolve the second unit vector into the first and an orthogonal vector. By determinant multilinearity the mixed coefficient only retains its squared orthogonal length: the first differentiation removes the first row and column. In the orthogonal case the density derivative is the tensor of two occupied-minus-empty differences with the compressed state on the rest by repeating RES4. Its trace is zero and trace norm four. Spectral decomposition gives the bound twice the product of trace norms. Integrate on the segment between covariances and use ||C'||₁=2c plus the RES4 first derivative bound on K'−C'.

For infinite dimension compress to increasing finite spans containing both images, with vacuum outside. Probabilities converge pointwise by RES4. First and second derivatives are uniformly bounded by the same estimates since K' is trace class. Thus derivatives converge to the derivative of the limit: any subsequence has a uniformly convergent derivative subsequence by equicontinuity, and integration identifies its unique limit. This controls arbitrary effects, including those implemented by fresh independent ancillas. No assumption of Gaussian measurement is required.

## BAF2 · PROVED · Adaptive binary converse with a final flip channel

Allow any effect on each independent copy, conditioned on previous transmitted reports and independent randomness. Only its single binary outcome passes through an independent symmetric flip of probability .1. No private inter-copy memory, additional reports or access to unflipped history is granted. The response is known and all 100000 slots may carry signal.

For the surrogate, compress the effect to the two modes with other modes empty. Pinching by charge does not change probabilities. Spectral decomposition or integration of spectral threshold projections expresses this as a mixture of block projections independent of θ for the given history. Write their probabilities as p_i. On the one-charge sector the density is Cθ−dI, d=ab−c²θ², while filled and vacuum masses are d and 1−a−b+d. If the one-charge rank is zero or two, |p_i'|≤4hc². For rank one let z be the weight on the even image. Then

    |p_i'| ≤ 2c√(z(1−z))+2hc²,
    min(p_i,1−p_i) ≥ max(0,(a−ab) min(z,1−z)−2hc).

Indeed the complementary projection has weight 1−z, and the off-diagonal contribution costs at most hc (we allow 2hc). In applying the bound one may fold z to [0,1/2] by complementing the projection. Only the absolute slope and probability variance are used.

The noisy variance V(p)=.09+.64p(1−p) is concave and .64-Lipschitz. For mixture weights w_i it is at least Σ w_i [V(p_i)−.64e]. The absolute derivative before noise is at most Σ w_i (|p_i'|+T+4ce). Cauchy therefore bounds Fisher information by the largest ratio

    .64 (|p_i'|+T+4ce)² / [V(p_i)−.64e].

All denominators are positive. The [rational certificate](checks/binary.py) encloses the folded interval by cells of width .001 (only the first 500 are needed), using the left endpoint for the probability lower bound and closest point to .5 for the slope. It uses outward bounds on a,b,c,D and rational square root enclosures. The resulting information ceilings are .005402 for |θ|≤.25 and .006049 throughout. The cos² prior of JSL2 assigns at least half its mass to the inner interval. Applying the integrated score inequality there with the prior-averaged conditional information gives worst MSE above .001633. [Receipt](experiments/binary.txt).

## BAF3 · CONDITIONAL · What the separation prices

EBT2 guarantees MSE below .001529 with one transmitted bit per slot, hence a reduction above 6.3 percent against BAF2. The latter channel is the d=.1,G=.8 member of the response family. The architectures differ: two noisy observations followed by a local carry and a clean link versus one quantum binary outcome followed by a noisy readout. This is neither a separation at equal detector hardware nor a bound against collective quantum memory.

## BAF4 · PROVED · The noise-free benchmark changes the comparison

Remove the final flip. Measure the JSL1 balanced modes at r=1 on alternating copies (50000 each). Report the occupation directly. The difference of sample means divided by 2 times the JSL1 slope coefficient is unbiased. Its variance is at most (a_J+b_J)/(2Nc_J²) by bounding Bernoulli variances by means. Here a_J+b_J≤D+D/36 follows from the unit norm of the even packet and aperture Cauchy on the odd packet (integrate u²/12 over the band with weight 1/(4π)). The JSL1 lower slope bound gives MSE below .001002. Thus BAF2 cannot be exported to a noiseless binary interface. This does not order the optimal noiseless joint and single risks.

## OPEN

Match the number of noisy physical reads as well as transmitted bits, or optimize device-independent information bounds for a specified quantum channel before the measurement. No general uncertainty principle follows from this channel-dependent gap.
