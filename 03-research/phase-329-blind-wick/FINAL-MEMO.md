# CLOSED · Blind determinantal tests and a relative slope beyond Wick

## Record check

[328-1](../phase-328-upstream-assignment/FINAL-MEMO.md) reopens beyond gauge-invariant quasifree signals. [Search](bibliography/). Priority OPEN. The arbitrary-order test, mixture counterexample and finite allocation were developed after choosing the three-setting comparison. A preliminary denominator threshold was too large and was discarded. No hardware or priority claim is made.

## BWK1 · NO-GO · Two assignments can hide a continuum mixture

Use UAS1 notation. For an arbitrary gauge-invariant state with the same one-body density, let κ be ideal double occupation minus the determinant of the compressed one-body matrix. The reported covariance becomes

    Cσ = h₁h₂[κ−t²(a−b)²].

Independent classical binary channels scale covariance by their slopes. Exchange preserves the double event. Thus a measurement of this term alone confounds gains and κ.

Take the continuum JSL1 source at t=1/2, θ=.1, e=.1, η=.94 on both arms. Write λ=1.003, P=t(a+b), h=(1−2e)η. As a second source mix with equal probabilities, independently per copy, the two continuum quasifree sources with slopes

    λθ ± sqrt(V),    V=(λ²−1)t²(a−b)²/c².

Their average one-body law has slope λθ. Their determinants average to the determinant at this mean minus c²V, since only the quadratic slope term changes on averaging. Thus κ=−c²V. Set h′=h/λ, e′=e+(h−h′)P and η′=h′/(1−2e′). The [check](checks/twins.py) bounds V and the endpoints of these monotone detector parameters within UAS1's ranges. Both slopes lie in the original allowed interval. The reported means match in both settings, and the ideal covariance is multiplied by λ², exactly canceled by the gains. Two means and a double probability specify a binary pair law. Therefore no adaptive schedule using just these two settings distinguishes the two experiments, even though the relative slopes differ. This example is a classical mixture of quantum preparations, not a witness against such mixtures.

## BWK2 · PROVED · Three settings recover the normalized slope

Keep only the one-body law of the continuous family and stable positive affine first-port response, matched across settings. Use the two bright assignments and a third setting with even packet e on port one (the normalized sum of the bright packets). Denote first-port means by μ+, μ−, μ₀. Then

    X=μ+−μ−=2h₁cθ,     Z=μ₀−(μ++μ−)/2=h₁t(a−b),
    θ/t=(a−b)X/(2cZ).

This identity uses no fourth moment or second detector. It holds for the full allowed interval including θ=0. It removes neither the scale ambiguity of UAS2 nor arbitrary setting-dependent response. BWK1 proves necessity of an additional setting relative to the specified exchange pair, not optimality among all two-setting designs.

For independent copies use 40000,40000,20000 shots respectively with one bit per shot. Clip empirical Z below at z=.78·.90·.45·(a_lower−b_upper)>0. Insert the empirical X and clipped denominator and project the ratio onto [−8/9,8/9]. With F=(a−b)/(2c), the root mean square error is at most

    [F/sqrt(80000) + (8/9) sqrt(1/80000+1/320000)]/z.

Indeed the numerator deviation from the true ratio times the clipped denominator is bounded in RMS by the sum of the two errors with these weights. Each Bernoulli variance is at most 1/4 and clipping is contractive toward the truth. The [receipt](experiments/twins.txt) gives MSE below .077191. This counts copies only, assuming reprogrammable settings without lost slots. UAS3's absolute risk with pilots also survives arbitrary higher correlations at fixed one-body law: its discordance bound uses only the sum of occupation means and it requires fresh independent trials.

## BWK3 · PROVED · Blind Wick equivalence through arbitrary order

Let the input be any gauge-invariant CAR state on a complex one-particle Hilbert space, including a continuum aperture. Let K be its positive contractive one-body operator with occupation q(f)=⟨f,Kf⟩ on unit packets. For every orthonormal frame of length m≤k allow passive routing to distinct arms, including separate settings for coherent superpositions. Conditional on the ideal occupation bits Nᵢ, assume independent binary reports with means eᵢ+hᵢNᵢ, with unknown fixed hᵢ>0 and admissible binary probabilities. Independent vacuum loss followed by flips is an example. No common gain or trace-class state is required.

For each arm i measure the single-port mean on unit packets. Extend homogeneously by multiplying by the squared norm of the test vector, with zero at zero. The resulting quadratic form polarizes to Aᵢ=eᵢI+hᵢK. Each pair entry needs only the two directions and their normalized real and imaginary superpositions, with orthogonal completion permitted. For a frame f₁,…,fₘ assemble

    Bᵢⱼ=⟨fᵢ,Aᵢ fⱼ⟩.

The matrix need not be Hermitian. Compare the observed all-click probability with det B. Equality for every frame through k is equivalent to all gauge-balanced normal-ordered Wick identities through k creation and k annihilation operators.

Proof. Write d(S) for the ideal simultaneous occupation moment on the indicated subframe minus its principal K determinant, with empty defect zero. Expanding the conditional product and the determinant row by row gives the measured defect exactly as

    Σ_{S⊆[m]} (∏_{i∈S}hᵢ)(∏_{i∉S}eᵢ) d(S).

At the first failing order only the full-set term remains, so its sign survives. Conversely induction removes every lower term, and the full product of gains is positive. This proves equivalence on orthonormal frames.

To see why this suffices, restrict to any finite-dimensional packet span. The difference between the normal-ordered m-particle form and the exterior power of K is sesquilinear on its mth exterior power by CAR. Its diagonal vanishes on decomposable wedges by orthonormalization, with dependent wedges zero. Expand the diagonal on columns of an arbitrary complex matrix Z. It is a sum of products of conjugated row minors and row minors with the form entries as coefficients. A polynomial vanishing for all complex Z vanishes identically in independent variables Z and W replacing its conjugate, by the invertible complex linear substitution from real and imaginary parts. Choosing coordinate columns separately for Z and W isolates each entry. Thus the full difference vanishes. Every finite list lies in such a span. At all orders, gauge invariance removes unbalanced monomials and CAR reorders the rest, proving quasifreeness by its defining moments. For finite k this is only an order-limited statement.

For the two real bright packets the off-diagonal entries are hᵢt(a−b), each available by putting the even sum packet on that arm in separate settings. Hence the blind defect is measured covariance plus their product. The three-setting slope design need not itself measure both entries. A nonzero defect excludes a single number-conserving quasifree model with the stated response. It does not exclude pairing, correlated detector noise or classical mixtures, nor establish contextuality.

## BWK4 · NO-GO · No fixed counter depth suffices on a continuum

Choose k+1 orthogonal packets in the aperture, k≥1. Start with independent occupations of probabilities strictly between zero and one and vacuum on the complement. Add ε times (−1) to the power of total occupation to each configuration probability, with nonzero |ε| below the smallest original probability. Normalization and all proper marginals are unchanged by cancellation. In these diagonal states every balanced normal-ordered moment through k is determined by those marginals: off-diagonal occupation transitions vanish and repeated indices give zero in an alternating list. Multilinearity extends equality to all rotated packets, including the vacuum complement. Yet the all-occupied probability changes and K does not. Fresh copies of the two continuum states are indistinguishable to every adaptive sequence of passive measurements with at most k counters per copy. This excludes a universal fixed-order certificate, not continuum interaction models with additional structure.

## OPEN

Price finite-sample blind defect detection under a physical interacting channel, separating non-Gaussian state mixtures, pairing and detector cross-talk. Compare existing fermionic shadows and self-calibrating tomography before claiming novelty.
