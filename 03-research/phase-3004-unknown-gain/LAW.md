# Uniform finite risk with unknown transmission, contrast and overlap

## Record check
[Design](DESIGN.md), [screen](bibliography/), [signed start](../phase-3003-signed-start/LAW.md), [pilot integral](../phase-3002-paid-frontier/LAW.md), [cells](../phase-3000-information-frontier/LAW.md). Reopen 3003-7. The box, constants and subdivision are post-design analytical choices centered on the previous benchmark. No data were fitted.

## UG3004A · CONDITIONAL · Contract
Retain SS3003A including the signed experiment, ideal final detection, known model form, independent trials, phase-independent failures, fair settings and common squared overlap. Give the full receiver only these inclusive bounds on fixed unknown parameters:

    .960 ≤ η ≤ .980,    .988 ≤ p ≤ .992,    .976 ≤ μ ≤ .984.

Set k=(p²+(1−p)²)μ/√2 and N=12500η⁴. Thus .673≤k≤.686 by monotonicity. At each true triple require expected total signed score ≥gkN, g=12/13. Risk at that triple is the larger of the two worst expected squared disk losses over all phases. Grant the compressed comparator exact knowledge of the triple, including for adaptive initialization. Both have 50000 paired rounds, charging 100000 injected pairs. This is not an experiment with arbitrary drift or unknown functional form.

## UG3004B · PROVED · Fixed rule
Keep the SS3003B pilot including the 256-point grid. On remaining nonzero draws use SS3003D with c=.895, s=√(1−c²), m₀=.9886 and replace every estimator occurrence of k and μ by k₀=.6795 and μ₀=.98. In each cosine coordinate retain exactly half the displacement of its sample average from m₀. Keep the entire first sine average and .95 times the second. Rotate and project as before. If the pilot has not left any usable samples, output the origins. No true parameter, expected count, fitted pilot moment or subdivision index enters this rule.

Write m=E cos A and r=E cos² A for either pilot residual. The pilot bounds in E give m≥.98835, |m−m₀|≤.00028, E(cos A−m₀)²≤.00031 and 1−r≤.0229. The expected credit of four completed quadratures divided by k exceeds 201. SS3003C therefore gives normalized total credit at least

    201−600δ + (N−359) .98835 (1+c)/2,  δ=10⁻¹⁴.

This exceeds gN throughout the box. For the shortage argument use D≥9000 and T≤600 in PF3002C. Hoeffding exponents exceed 60 and 55 respectively, with two arms in the waiting bound. Thus E[1/(D−T) on D>T] is bounded by

    R=1/L+(N+680+361)/(8400 L²)+δ,   L=N−359.

This decreases with N. Shortage adds at most δ to either risk.

## UG3004C · PROVED · Gain errors
Put h=k/k₀ and j=hμ/μ₀. Before shrinkage the four conditional means in the pilot frames are

    h cos A,  j sin A cos B/m₀,  h cos B,  h sin B.

This follows by the same setting and dither averages as SS3003D. In a parameter rectangle let a≤h≤b, d bound |h−1|, J bound j and e bound |j−1|. Use the global μ endpoints for j. Put m*=.98835, V=.00031, F=.00028, W=.0229. Bound the unshrunk integrated variances by

    u=2(1/k₀²−2m₀ a m*+m₀²)R,  u/(μ₀²s²m₀²),
    v/c²,  v/s²,  where v=2(1/k₀²−c²(2m₀ a m*−m₀²))R.

Indeed center Z=H/k₀ as in SS3003D. On a nonzero draw Z²=1/k₀². Averaging the selected cell over settings, dither and pilot angles gives h m or c h m. Subtracting the squared conditional mean of each centered increment only reduces its second moment. Counts are independent of corrected pilot directions.

For a cosine with variance bound z and shrink weight t=.5 the error of its conditional mean is (th−1)(cos A−m₀)+t(h−1)m₀, or the same with B. Hence its total contribution is at most

    C(z)=t²z+(1−ta)²V+2(1−ta)t d m₀ F+(tdm₀)².

For the first sine, factor the bias into sin A times j(cos B−m₀)/m₀+j−1 with the latter sum entirely inside the factor. Independence and the same expansion bound the two risks by

    C(u)+u/(μ₀²s²m₀²)+W(J²V/m₀²+2JeF/m₀+e²)+δ,
    C(v/c²)+.95²v/s²+W(1−.95a)²+δ.

Here .95b<1. Projection cannot increase either bound.

## UG3004D · PROVED · Oracle comparison
SS3003F applies at each fixed triple separately. The compressed risk is at least

    1/(1+N k²(1−g²)/(2(1−k²g²))).

This decreases in N and k. Use upper endpoints for the comparator and lower endpoints for the full reciprocal count. Compare within each rectangle, never a favorable full endpoint to an unfavorable compressed endpoint. The implication is pointwise in nuisance parameters and worst-case in phases. It is not a claim of dominance for every individual phase.

## UG3004E · NUMERICAL · Continuous certificate
[Exact replay](checks/control.py), [output](experiments/control.txt). Across 20 transmission intervals and 13 gain intervals of width .001 the ratio of the full risk upper bound to the oracle lower bound is below .897. The larger full risk is below .001505. The normalized credit margin exceeds .00065. No grid interpolation is used.

To reproduce the uniform moments, use PF3002E's count polynomial matrix F. For signed counts x,y and d=x²+y² contract F transpose times the weight matrix times F. For m the weights are 2x/√d with one inserted cosine. For r use 2x²/d and 2xy/d with inserted cosine squared and cosine times sine respectively. Exchange symmetry supplies the factors two. The circular moment formula applied to each coefficient gives polynomials in k through degree 170. Rounding inverse square roots down at scale 10²⁵ costs at most 170 units in m. Flooring the other two weights costs at most two units in r, since the count probabilities sum to one. Bound the centered moment as a single polynomial with 342 units of slack to preserve cancellation. The credit polynomial follows from SS3003C after division by k.

For a power polynomial P compute coefficients b_i of P(.673+.013t) by binomial expansion. Its Bernstein coefficients of degree n are sums over i≤j of b_i binom(j,i)/binom(n,i). The binomial factorial moment identity gives equality of the two forms. Their convex hull encloses every value for 0≤t≤1. All computations use rational or integer arithmetic.

## UG3004F · NO-GO · Removing every prior bound
If μ=0 is allowed, both signed cells are fair regardless of target phase and the flags are uninformative. Opposite unit vectors force worst risk at least one by averaging their losses. Both receivers attain one by reporting zero. Thus no uniform strict relative improvement over the compressed optimum extends to that enlarged class. This does not establish sharp positive thresholds.

## UG3004G · OPEN · Remaining trust
Can observable checks replace the assumed contrast floor without using extra standards or selecting favorable trials? The box is a design assumption, not a measured tolerance or an independent priority audit.
