# Visibility support and continuous recovery
## Record check
[Design](DESIGN.md), [screen](bibliography/), [LP](../phase-2382-lane-products/LAW.md), [HC](../phase-2379-half-cycle/LAW.md). The overlap threshold and test cutoff were selected after exploratory arithmetic. No gain estimates enter the algorithm.

## VO2383A · CONDITIONAL · Gains
Use LP's one-corner square, signs and independent target copies. In row i, physical lane j has static nonnegative visibilities v_ij0,v_ij1 on the two columns, with identical phase offset on both routes. The means are the corresponding visibility times the cosine in SA with that lane offset added. As in SC the vertex paths are fixed before private choices and have slew δ=.04. Define
    a_i = mean_j v_ij0 v_ij1,   A=a₀a₁.
Keep m=30 lanes per row. Statements B and C need only visibility ≤1. For the finite comparison D and E assume attenuation from the ideal contrast v*=77952581/320000000 so v_ijc≤v*. Put R=A/(v*)⁴. No hole-free or unknown differential phase guarantee is implied.

## VO2383B · PROVED · Blind consistency
In each matching pair use LP's lane products with width one, demodulating with 2Y exp(−iθ) without dividing by visibility. Conditional on order, each row mean has its two terminal factors and amplitude a_i since lane phases cancel. HC's order symmetrization gives expectation A z cos Δ per pair, |Δ|≤4δ. The product modulus is at most 16. Normalize the average over b independent pairs to a unit phasor with arbitrary unit fallback. Its squared chord risk is at most
    min(4,1024/(b A² cos²(4δ)))
when A>0 by HC2379B. Thus the estimator needs neither the visibilities nor their scale. The bound is pointwise in positive A and uniform on sets bounded away from zero. For fixed positive visibilities below one, the inverse-b order is necessary by revealing all nuisance angles and summing the bounded binary Fisher information as in CC2377C (the number of lanes is fixed).

## VO2383C · NO-GO · Missing bridges
If a₁=0 every responding row-one lane sees only one column. A physical shift h on edge 11 can be canceled by shifting those lanes that see column one by −h. If a₀=0 instead, shift column one by −h, canceling the physical change on row one, then add h to row-zero lanes responding on column one. Neither change alters any observed law or terminal slew. Opposite phases have minimax disk risk one. With 15 lanes per column at ideal visibility on disjoint supports in each row all four routes have positive power but both a_i vanish. This proves necessity within the specified wiring. Even if all visibilities are strictly positive, no uniform improvement over one is possible without a quantitative restriction: take every visibility to zero, so for every finite adaptive record both opposite laws converge to the same fair-sign experiment.

## VO2383D · PROVED · Finite risk curve
Use the same LP width-seven disk statistic with nominal v* in the denominator on all lanes. Its mean is the LP mean multiplied by R, so bias is at most 1−R(1−B), with B from SC at width seven. Each normalized edge mean has modulus ≤1 and its single-shot variance is at most 4/(v*)². Replace LP's lag noise by a_h=4(w−h)/((v*)² w²) and keep the same row and product covariance formulas. The order variance bound is unchanged since R≤1. Consequently at 99600 shots
    risk ≤ .09943 + (1−.790 R)²
by B<.210 and the exact covariance check. For R≥.90 this is below .184. This is a performance curve, not an observation that the hardware has R≥.90. The estimator uses the nominal scale but never tests this threshold to decide whether to output.

## VO2383E · PROVED · Shared latency test
Use LP's quadratic statistic without rescaling, threshold .19. Let P be the grand mean of squared lane visibilities divided by (v*)² over both rows and both routes. By arithmetic-geometric means P≥(a₀+a₁)/(2(v*)²)≥√R. The LP mean lower bound after averaging scores is at least .406 P since each same-route pair uses the same visibility and each lane-route contributes equally. For R≥.90 the target mean exceeds .385. The variance and negative increment bounds in LP hold with v* for every score. Thus each error is below .0001 against delays ≤.30T by the checked Bernstein exponents. In particular a large same-route coherence score alone does not prove overlap.

## VO2383F · PROVED · Observable support diagnostic
For the width-one unscaled average Z from B, its expectation has modulus at most A. A direct finite confidence lower bound is max(0, |Z|−t) with failure at most 8 exp(−2b(.9t)²/32²) by projecting onto eight directions and applying Hoeffding. This conservative bound is vacuous at b=830 and 95 percent confidence for ideal-scale signals (the required radius exceeds the entire feasible A range). It cannot certify the finite R promise there. Efficient estimation of overlap is a separate dependency.

## VO2383G · NUMERICAL · Controls
[Checks](checks/control.py) certify rational upper bounds for the ideal attenuation family. No calibration, experimental or independent priority verification.
