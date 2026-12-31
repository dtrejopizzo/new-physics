# CLOSED · A passive separation at two physical reads and one bit

## Record check

[310-1](../phase-310-matched-reads/FINAL-MEMO.md) reopens with passive vacuum extensions only. [Search](bibliography/). Priority OPEN. Use the continuous [JSL1](../phase-307-joint-slope/FINAL-MEMO.md) slope family mθ(u)=1/2+θu on the unit half-band, |θ|≤1/2, and zero outside. Inputs are independent aperture copies. Risk means worst expected squared slope error.

## PBR1 · PROVED · Uniform pair constraints

In each slot choose any two orthonormal one-particle vectors on the unit aperture plus vacuum rails. No feedback between the simultaneous reads. Write K for the two-by-two compressed covariance, p₁,p₂ its diagonal, S its trace and d its determinant. The true coincidence probability is d by Wick. Let x=p₁' and y=p₂', differentiating at fixed design. Put D=1/(2π), so S≤D by the full covariance trace. Use M from JSL2. Both absolute slopes are at most √M. More sharply, with t=|x|/√M,

    p₁(0) ≥ F(t) = 15π M t²/(1+√(1−t²)).

Indeed the even aperture weight z obeys t²≤4z(1−z), and JSL2 gives x²≤2p₁(0)(1−z)/(15π). Thus for |θ|≤h, p₁≥max(0,F(t)−h|x|), improved to F(t) if θx≥0.

Use [BAF1](../phase-309-binary-aperture/FINAL-MEMO.md) with upper bounds b=D/36, c=√(4Db/3), residuals R,T and e=R+hT. Let C be its rank-two surrogate compressed to the same output pair. The compression from the surrogate plane is a contraction with squared absolute determinant w≤1. Then

    |S'|≤c+T,    d≤Db+D e,
    d'=−2θ w c₀² + error,    |error|≤D T+e c,

where c₀≤c is the actual surrogate coupling. For the trace derivative, the plane derivative has eigenvalues ±c₀, so its trace against a positive contraction lies in [−c₀,c₀]. The compressed surrogate determinant is w times its original determinant. For the determinant difference integrate the derivative along the segment: the adjugate norm is at most D since each endpoint is positive of trace at most D. For the derivative difference use tr(adj K (K'−C'))+tr(adj(K−C) C'). In dimension two adjugation is linear and preserves singular values as a multiset. This proves the bounds also at singular matrices.

## PBR2 · PROVED · Immediate one-bit lower bound

Grant a known independent symmetric flip probability .1 per detector. Allow arbitrary dependence on the public message history and independent seeds for both design and encoding. Only the immediate binary message survives each slot. In particular no setting, timing or other private state may carry an unreported outcome forward. Condition on random seeds to reduce to truth tables. Up to complement and port swap the nonconstant events have these probabilities:

    11       .01+.08S+.64d
    00       .81−.72S+.64d
    XOR      .18+.64(S−2d)
    first    .10+.80p₁
    10       .09+.80p₁−.08S−.64d.

These follow by flipping each true bit independently. For the first three the smaller event/complement probability is at least .01, .19 and .18 respectively by the flip table or S≤D. Differentiate with PBR1 and |d'|≤2hc²+DT+ec. The last two probabilities are below .5 by S≤D. For the first-port event use its slope .8x. For 10 the slope is .72x−.08y−.64d'. If θx≥0 use the triangle bound and stronger probability floor. Otherwise the leading determinant term opposes .72x, so the absolute slope is at most

    max(.72|x|,1.28 h c²)+.08√M+.64(DT+ec).

The [certificate](checks/passive.py) partitions t into 1000 rational cells, using the left endpoint for increasing F and the right for |x|. It uses π>3.14 in F and outward rational square roots. For each event it divides the squared upper slope by q(1−q) at the corresponding lower floor for the smaller probability. Constant messages have zero information. The resulting conditional Fisher ceilings are .006225 on |θ|≤.25 and .006579 throughout.

By the JSL2 integrated score argument with density 2 cos²(πθ), the inner interval has prior mass at least half. The conditional scores are martingale differences. At 100000 slots the prior risk, hence worst risk, exceeds **.001471**. This remains a lower bound for unknown fixed independent symmetric flip probability in [.09,.10] by selecting .10. Known calibration and all slots for signals were granted.

## PBR3 · CONDITIONAL · One private bit suffices

Use the two balanced modes of JSL1 at r=1 and the immediate [EBT1](../phase-308-equal-bits/FINAL-MEMO.md) carry on their reported difference X. The bit Y equals +1 when the previous residual plus X is at least one, and −1 otherwise. The next residual is the previous residual plus X−Y. Starting at zero it remains zero or one. Thus only one private bit persists and the sum error is at most one.

Let ε∈[.09,.10] be fixed and unknown with independent flips, G=1−2ε, and c_J the actual JSL1 coupling. Then E X=2G c_J θ. The second moment is bounded by

    (1−G²)/2 + G²(a_J+b_J) ≤ .18+.64 D(A+B/3),

since the true discordance is at most the sum of populations and that sum is below .5. Use A=65/66, B=67/840 and the JSL1 lower bound on c_J. Divide mean Y by 2·.81 c_J and clip to the parameter interval. Before clipping the raw-X estimator has absolute bias at most 1/162. Add its squared bias to the variance bound, then add the worst carry error 1/(2·.81 c_J N) in root mean square. No calibration shots are assumed or required for this fixed range. The [receipt](experiments/passive.txt) gives worst risk below **.001375**, a guaranteed reduction above 6.5 percent. With known .10 flips one can use .80 instead.

Both arms use 100000 copies, at most two passive counts per copy, the same independent noise model and one immediate transmitted bit per slot. The distinguishing resource is local classical memory. The proof does not show a benefit over an unrestricted receiver with memory, or a gain for entire spectra.

## PBR4 · NO-GO · Why the resource boundary matters

Allow pre-noise pointer duplication and MPR3 achieves risk below .001083, violating the PBR2 bound outside its domain. Permit arbitrary unreported feedback and the carry itself is available to the comparator. Neither the passive restriction nor the memory boundary can be dropped from this particular converse.

## OPEN

Determine whether the separation admits a channel-independent characterization through the conditional score and the algebra retained between copies. Test correlated errors and multiple independently variable spectral coefficients before generalizing.
