# CLOSED · Uniform recovery at the shrinking-cone scale

## Record check

[970](../phase-970-trine-bisector-rigidity/) used a fixed longitudinal penalty on successive trines. Here a sector-dependent sign gives a penalty tending to one, and the midpoint iteration does not need trine symmetry. [Design](DESIGN.md), [sources](bibliography/). Analytic results. Priority open.

## NCL1 · PROVED · Statement

Use the arbitrary von Neumann inclusion, fixed faithful memory and trusted tracial spin of [953](../phase-953-general-modular-recovery/). The finite query list has directions c e+s v_i, with unit transverse v_i of weighted mean zero, c²+s²=1 and 0<s/c≤1/3. Let R_s(t) denote the worst-family root recovery frontier for this list, suppressing its geometry. Set

    h(z)=[(1+√(1−z))/2]^(3/2)+[(1−√(1−z))/2]^(3/2),
    k=c−s−√2 s²/c,    λ=c/(1+c),    A=1/[2(1−kλ)].

For every z in [0,1] and t=√(1−s² z),

    h(min(1, 2z/[A(1+t)])) ≤ R_s(t) ≤ h(z).

In particular the limiting curve on the entire scaled upper branch is h(z) uniformly over z, the number of questions, all centered weights and all azimuths. This is a worst-case envelope over allowed families, not equality for each particular memory. The squared limit is h(z)². The scaling is essential: all unscaled thresholds here tend to perfect prediction.

## NCL2 · PROVED · An adaptive bisector witness

Keep one state fixed, write g(n) for its optimal sign bias and f for its root fidelity under the common channel of 953. Suppose f≤h(y) for y in [0,1]. For any two directions in the closed cap n·e≥c let m be the unit bisector and d=(1−n₁·n₂)/2≤s². Then

    1−[g(n₁)+g(n₂)]/2 ≥ 1−√(1−d y) + k [1−g(m)].

For identical directions this follows from k≤1. Otherwise use the four joint sectors and common angle law of TBR1, with C=√(1−d) and S=√d. Its sector construction uses only the two symmetries and works also for 1/12<d≤1/10. Write T=√(1−d y), H(u)=h((1−u²)/d) on [C,1], and M=H′(T)≥3C/(4√2 d) by PCF3 including one-sided endpoints.

Condition on the angular variable β. Let 1−r be the larger probability of the two longitudinal signs and r≤1/2 the other probability. Predict the bisector with the sign of the sum of the two memory symmetries, reversing it in those angular sectors where the negative correlation dominates. This is an admissible memory contraction by Borel calculus on the commuting angle. At a missing longitudinal sign use zero. The achieved bias is the mean of w=1−2r, so g(m)≥∫w.

In the larger sector let x be the absolute conditional mean of the transverse sign. Set u=√(C²+d x²). The conditional pair score t_β is at most

    w C cos β + S sin β [(1−r)x+r] ≤ w u + (1−w)S.

Indeed the first term uses the absolute longitudinal correlation and the second splits (1−r)x+r=w x+r(x+1). This remains valid when the larger sector has negative sign. The conditional root cost, the sum of the four probabilities raised to 3/2, is at least

    (1−r)^(3/2) H(u) ≥ w H(u) + (1−w)/4.

Use the tangent at one for (1−r)^(3/2) and H(u)≥1/√2≥1/2. Supporting H at T now bounds the cost below by

    H(T)+M(t_β−T)+(1−w)[M(T−S)−H(T)+1/4].

The bracket divided by M is at least C−S−√2 d/C≥k. Integrating and using the measured moment bound f≥mean cost proves the assertion. In the stated cap 0<k<1, since s/c≤1/3 gives k/c≥1−1/3−√2/9.

## NCL3 · PROVED · Iteration without a symmetry assumption

Start with a random direction X distributed by the query weights. Replace its law at each step by the law of W=(X+Y)/||X+Y|| with Y an independent copy at that step. Every law stays in the cap by convexity before normalization. These draws are a bookkeeping device for counterfactual queries, not repeated physical preparations. Let V=1−||E X||² and L=1−E g(X). Primes denote the next step. Independence gives E d=V/2. Hence

    L ≥ y V/4 + k L′.

We also have V′≥λV even if the new law is not centered on e. Indeed E X=E[√(1−d) W], and the difference of squared mean lengths is bounded above by twice the norm of the difference of means, at most

    2 E[1−√(1−d)] ≤ 2 E d/(1+c) = V/(1+c).

Initially V=s² by centering. Iterating any finite number of times and discarding the nonnegative terminal term therefore yields in the limit

    1−E g(X_initial) ≥ y s²/[4(1−kλ)] = y s² A/2.

There is no approximation of the actual recovery map. The signal and common channel used at all depths are identical.

## NCL4 · PROVED · Inversion and error

At bias at least t≥c the channel gives f≥1/√2 by [ZTC3](../phase-962-centered-cone-recovery/). Put y=h^(-1)(f). The preceding inequality gives y≤2(1−t)/(A s²)=2z/[A(1+t)]. Monotonicity proves the lower bound. The upper bound uses the two-phase hidden permutations in [PCF4](../phase-961-paired-cone-frontier/), whose biases are independent of azimuth. Rational approximation from higher bias suffices, with rational endpoint weights.

Since |h′(z)|=3/[8√(1+√z)] including one-sided limits, the root gap is bounded by

    (3/8) z [2/(A(1+c))−1].

This tends to zero linearly or faster in s by substitution, since c=√(1−s²), k→1 and λ→1/2. The squared gap is at most twice the root gap. This controls the limit even for lists changing with s. For fixed nonzero s take the maximum with existing lower certificates, since this estimate need not dominate 970 throughout the aperture range.

## NCL5 · NO-GO · A unit penalty is not available from this pair inequality

Choose one pair and a fair classical bit correlated with opposite trusted eigenstates of its transverse axis, using full and visible memory equal. The state is tracial on the trusted spin, with faithful bit marginal. Then g(m)=0 and both queried biases are √d. At y=0 the fidelity hypothesis f≤1 is automatic, so any uniform penalty replacing k in NCL2 must be at most 1−√d. Thus simply replacing the coefficient by one fails. This does not exclude a sharper joint argument.

Next test whether a defect of order s is necessary for the recovery frontier itself, rather than for the auxiliary inequality. General finite-aperture equality, priority and the physical gates remain open.
