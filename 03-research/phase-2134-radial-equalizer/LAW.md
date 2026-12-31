# A radial converse and the limit of a first-derivative argument
## Record check
[Design](DESIGN.md), [screen](bibliography/), [RB2108](../phase-2108-radial-bias/LAW.md), [PR2130](../phase-2130-projected-replacement/LAW.md), [TT2133](../phase-2133-tail-tilt/LAW.md). The polynomial construction replaces numerical shell integration. Degree and upper-profile scan were chosen during analysis. Independent proof and priority remain open.

## RE2134A · CONDITIONAL · Question
Use the TT2133 projected experiment with the same 99600 independent acquisitions, stationary bath uncertainty, proper balanced loader rotations and two fixed capture settings. The known local ball has R⁴=1/100000. First take no additional faults, bath factors (1/2,9/80) and multiplier .997. A lower bound here applies to both families under the larger adverse contract. The first-derivative converse allows any bounded estimator of this fixed experiment. The final full-record replacement increment uses the two specified projected families.

## RE2134B · PROVED · Matrix information envelope
Let I₀ be the sum of the three central one-site symmetric logarithmic derivative informations for the output triple. For every input s in the ball the transcript Fisher matrix satisfies

    J(s) ≤ F I₃,    F=A/R²,    A ≥ N I₀ R²/[3(1−R²)].

To see this for an arbitrary direction w, write the loaded perturbations as D(Ps) and D(Pw), with P the loader rotation. Use the inverse inequality of TT2133D with the first perturbation and sandwich with the second. The linear correction is now a homogeneous trilinear form in Ps,Pw,Pw. Even sign flips leave only terms using all three different indices. Summing compensated permutations gives a multiple of the alternating determinant with two equal columns, hence zero. The central quadratic average is |w|² I₀/3. Product scores add and information contracts through the receiver as in TT2133C. The argument holds for each outer frame. The implementation checks central positivity and solves the score equations with the same rounding allowance as PR2130E. Only A is rounded upward. The isotropic inequality is an upper envelope, not a statement that the achieved Fisher matrix is isotropic.

## RE2134C · PROVED · Radial relaxation
For estimator mean m(s), the squared risk is at least

    |m(s)−s|² + ‖Dm(s)‖²_Frobenius / F.

Indeed each row of the Jacobian is the covariance of one output component with the score. Apply directional Cauchy along the row, then sum the variance bounds. The finite transcript law depends polynomially on s by multilinearity of independent affine attachments. Common support holds on the ball by domination by the central law. Neither unbiasedness nor a nonsingular achieved information matrix is required.

For the purpose of this inequality average the functions Oᵀm(Os) over continuous rotations. Convexity of both squares preserves any uniform upper risk bound, irrespective of the physical frame distribution. This produces an equivariant polynomial mean (1−b(x))s, x=|s|²/R², since the axial component is an odd polynomial in radius and rotations fixing the axis remove its transverse components. The two tangential derivatives are 1−b and the radial derivative is 1−b−2xb′. Thus F times worst risk dominates the supremum on [0,1] of

    Q_b(x) = 2(1−b)² + (1−b−2xb′)² + A x b².

We bracket the infimum of this supremum over continuously differentiable profiles. This is a relaxation of the measurement problem.

## RE2134D · PROVED · Polynomial barrier
Fix 0<p₀<1 and write p(x)=Σ p_i x^i with nonnegative coefficients. Choose q=3(1−p₀)²>2. For n≥1 take p_n to be the downward mesh rounding of

    [Σ_{i=1}^{n−1} (2+(1+2i)(1+2(n−i))) p_i p_{n−i}
       + A Σ_{i=0}^{n−1} p_i p_{n−1−i}] / [2(3+2n)(1−p₀)].

This cancels the degree-n coefficient of Q_p up to a nonnegative residual. Every coefficient beyond the truncation is also nonnegative because no negative linear term remains. Hence Q_p≥q. If 1−p(1)−2p′(1)≤0, there is a first zero x* of the radial derivative in (0,1].

Suppose instead some b satisfies sup Q_b<q. At zero, b(0)>p₀. At any first contact from above before x*, b′≤p′ makes the radial derivative at least the positive trial derivative. The other terms coincide, a contradiction. At x* therefore b≥p. There the quadratic 2(1−z)²+A x* z² evaluated at z=p is at least q>2, its value at zero being 2. It is strictly increasing from p onward by convexity and positivity of p. This contradicts the risk bound at x*, even if there is contact exactly there. The argument proves a lower bound by q without requiring a convergent infinite series or a monotonicity assumption on b.

## RE2134E · PROVED · A matching test of proof strength
For an upper bound on the relaxation alone use the same recurrence with smaller initial coefficient and stop after 512 terms beyond the constant. Nonnegative residual coefficients imply sup Q_p=Q_p(1). The check verifies positive final radial derivative and p(1)<1. Thus even a smooth radial mean constrained to stay inside the local ball can approach the barrier. No construction of a measurement with this mean and variance is implied.

The [program](checks/control.py) uses denominator 10³² throughout the recurrence. Flooring the A-weighted sum before the final integer division gives the same floor, since the remaining numerator and divisor are integers. Bisection and the nine-profile scan only select witnesses. The lower certificate depends on the final crossing and the upper on the evaluated endpoint. For the exact interval use downward and upward bounds for R² separately. Printed intercepts are diagnostics truncated in billionths, not the internal inputs.

## RE2134F · PROVED · Record replacement
Let L be the resulting lower risk. At each target every competitive fit of either family admits a valid record of projected loss at least R²(1−4·10⁻⁸) by PR2130B–C. Replace the full record by that report with probability ε=.00002, leaving the nominal law otherwise. Taking a supremum gives the lower bound

    (1−ε)L + ε R²(1−4·10⁻⁸).

Noncompetitive fits already exceed .015² before replacement. The same lower bound applies when paired errors are also allowed because the adversary may choose zero paired errors. The receiver-specific increment is not claimed for arbitrary measurement architectures.

## RE2134G · NUMERICAL · Brackets
[Output](experiments/control.txt). Squared losses in trillionths, rounded outward. The second column brackets the first-derivative relaxation divided by F. Only its lower endpoint transfers to actual estimation. Feasible upper bounds come from TT2133G.

| Capture | Relaxation interval | Robust floor, both families | Projected baseline upper | Projected joint upper | Maximum relative saving |
|---|---:|---:|---:|---:|---:|
| .9 | 164227499–164356013 | 164287460 | 193099598 | 193037075 | 14.93% |
| 1 | 144605788–144712526 | 144666142 | 168686741 | 168630605 | 14.24% |

For baseline and joint optima B and J, nesting gives 0≤1−J/B. The upper limit uses 1 minus the common floor divided by the baseline upper. These are ceilings on improvement, not measured or guaranteed savings. The independent pre-replacement floors improve PR2130G's 150692966 and 134388645. The first-derivative relaxation itself is bracketed to less than 0.08 percent at each capture.

## RE2134H · OPEN · Where the argument stops
Refining the same radial polynomial cannot bridge the remaining gap to the feasible risks. The relaxed profile freely trades radial derivative for inward bias. To test realizability, use the fact that the actual projected mean differs from a fixed linear response only through overshoot. Bound that distortion at interior radii simultaneously with the center variance, or add independent information about second derivatives. Strict projected ordering is unresolved.
