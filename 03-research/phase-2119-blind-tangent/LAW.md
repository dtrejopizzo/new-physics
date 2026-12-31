# Uniform incident response at a singular bath
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CH2118](../phase-2118-charge-harmonic/LAW.md), [TI2103](../phase-2103-triple-information/LAW.md), [OM2104](../phase-2104-output-mixing/LAW.md), [CS2105B](../phase-2105-collective-scores/LAW.md). The finite three-point contrast and fixed shrinkage rule were selected during analysis. Priority open.

## BT2119A · CONDITIONAL · Sharp regular risk
Use the OM2104 output model at capture .4, .9 or 1. Every fresh preparation is the same unknown incident qubit, with classically chosen unitary loader rotation and allowed second filter. Allow arbitrary processing of the retained triples, classical feedback and unrestricted finite quantum memory at each N, as in CS2105B. No known-state inputs, reset of the incident state to a known state, coherent feedback into the source, access to discarded ports or bath oracle. Settings may depend on past classical records. The same estimator is used across baths. Loss is squared Euclidean Bloch error, equal to squared trace norm error for density estimates.

Let B_N(g,b) be the Jacobian at s=0 of the mean estimate. For bounded estimators whose normalized trace tr B_N/3 tends to one at every fixed bath, the liminf of N times worst squared risk is at least 9/J*, with J* the alternate longitudinal information at v_min=9/160. The lower bound uses only s=0. There exists a pilot-free one-copy sequence with B_N tending uniformly to identity and limsup at most 9/J* even on the unit ball. Thus the constant holds also on any sequence of balls containing zero when the derivative refers to the underlying full experiment. Without response regularity the center alone would permit a constant estimator. This restriction is substantive.

## BT2119B · PROVED · Removing the transverse tangent
Fix v=gb in the interior of the attainable interval, so g ranges over a nontrivial interval and b=v/g. For every classical history and setting, OM2104B gives the same central state on this fiber. For each input derivative the longitudinal part depends only on v and the transverse part has the form gD₁+(v/g)D₂ with coefficients independent of g on the fiber. The longitudinal-only experiment dephases the first occupation separately on each fresh triple. This keeps the center and removes exactly the transverse derivatives.

Differentiate a full history probability or bounded output mean at zero. Each product term inserts a derivative in exactly one attachment, with every other attachment central. Conditional instruments are held fixed at the history in that integrand. Equivalently expand the finite sequence of linear maps before normalizing any branch. Differentiation through continuous outcomes is legitimate by multilinearity in N input density matrices: expand in a fixed finite basis of input states and integrate bounded estimators against the resulting finite signed measures. Therefore

    tr B_N(g,v/g)/3 = a_N(v) + g d_N(v) + (v/g) f_N(v),

where a_N is precisely the dephased experiment's normalized trace response. Its center risk is identical to the actual center risk. Known coherent probes could change the other central attachments on the fiber and invalidate this step.

## BT2119C · PROVED · Collective converse
For any three distinct admissible g_i at this v the linear combination with weights

    w_i = −g_i(g_j+g_k)/[(g_i−g_j)(g_i−g_k)]

extracts a_N. Multiply the response by g, interpolate the quadratic and take its linear coefficient. Thus a_N tends to one at every fixed interior v, without any requirement of uniform convergence in v.

In the dephased experiment the derivative is a unit vector of loader coefficients times one longitudinal operator. The trace of central symmetric logarithmic derivative information per attachment is bounded by J(v), the maximum over the three filter vertices, by the affine mixing and convexity argument of OM2104D at that v. The charge blocks are full rank by the interior occupation argument in CS2105C. The product and classical-history information recursion of CS2105B bounds the final classical Fisher trace by N J(v). The covariance of the centered estimate with the classical score has trace 3a_N by differentiation. Cauchy gives

    N risk(0,v) ≥ 9 a_N(v)² / J(v).

Take the liminf of the worst risk first, then let v decrease to v_min. Each vertex information is continuous there by the positive denominators in OM2104D, so J(v) tends to J*. This order avoids interpolating on the singleton endpoint fiber. For exact unit response throughout the box at a fixed N the bound 9/(NJ*) follows directly by taking the supremum over interior v.

## BT2119D · PROVED · Attainment without bath recovery
Use the alternate filter and OM2104E–F's simultaneous T,W ratio estimator on balanced signed axes. Its ingredients are fixed at the known lower endpoint and the empirical denominator uses the same unknown inputs. That proof gives uniform upper risk 9/(NJ*)+o(1/N), including projection onto the physical ball. To verify regularity, compare the raw ratio on each axis at the center to the average signed T divided by the true central denominator D₀≥J*. Their difference has RMS O(1/N) by the fourth-moment and flooring argument of OM2104F. The comparison statistic has derivative exactly the corresponding unit row since the intercept cancels and the slope is D₀. The raw vector has fourth moment O(N^(−2)) at zero by boundedness, balanced signs and the denominator floor. Projection onto the unit ball thus changes it by RMS O(1/N) since squared displacement is bounded by the fourth power of the norm. The derivative of each discrepancy mean is a covariance with a score of RMS O(√N), uniformly by central positivity or the unit directional score bound for each independent outcome. Hence B_N=I+O(N^(−1/2)) uniformly. No estimate of the missing bath coordinate was needed.

## BT2119E · PROVED · Finite response penalty
At v=9/80 choose g=1/2,3/4,1. The weights are −7,18,−10. If the normalized trace differs from one by at most ε at each of these three baths then |a_N−1|≤35ε. C gives the finite lower bound 9 max(0,1−35ε)²/(NJ(v)). At N=100000, any pilot-free collective method reaching worst RMS at most .014410 at capture .9 or .013640 at capture 1 must therefore have absolute normalized trace defect greater than .002974 or .002751 respectively at some tested bath. This concerns the mean derivative, not bias at zero or a lower bound on all biased procedures.

## BT2119F · PROVED · A constructive finite comparison
For N=100000 use equal tetrahedral directions as in TI2103D with the alternate filter and the coherent scalar T at v_min. Set Z=3 sum_i n_i T_i/N. At actual v the mean is D₀s by balance, where D₀=J*+2h₀o(v/v_min−1) by OM2104E. The sum of the affine second moments cancels the linear terms, so the trace variance is at most 9J*/N by that same lemma. For r²=316228/10^8, an upper bound on the squared local radius, choose k=r²/(r²J*+9/N). Project kZ to the local ball. Worst squared error is at most

    9k²J*/N + r² max_{D in {J*,J*+6h₀o}} (kD−1)².

This shrunk response is allowed to differ from unity. An alternative unbiased raw estimator uses the diagonal count score of TI2103D, with center risk 9/(N J_direct) and no bath dependence. Unit-ball projection gives an upper bound and need not preserve exact finite response.

## BT2119G · NUMERICAL · Directed comparisons
[Program](checks/control.py), [output](experiments/control.txt). The replay adapts OM2104's rational block calculation. It checks the best longitudinal vertex at the lower endpoint, all vertices on the contrast fiber and the signed interpolation weights. Information and asymptotic constants are rounded down in millionths. RMS bounds are rounded outward in millionths. At .9 the exact-response lower bound is .016328 and the finite biased construction gives an upper bound .015682. At unit capture the corresponding numbers are .015294 and .014759. These are different estimator classes. The construction gives a uniform finite guarantee without matching the paid collective benchmark. No ordering of the two unrestricted minimax risks follows.

## BT2119H · OPEN · Scope of the obstruction
The singular inverse in CH2118 affects calibration and forces a longitudinal price for locally regular incident estimates. The mean response constraint leaves a possible escape for biased collective estimators. Next bound the unrestricted pilot-free risk by comparing two or more nearby incident states on different equal-product baths, with no derivative constraint. Test whether a biased collective procedure can exploit the remaining transverse data.
