# When orientation subtraction changes sign
## Record check
[Design](DESIGN.md), [screen](bibliography/), [TC2123](../phase-2123-tag-covariance/LAW.md), [RP2124](../phase-2124-response-price/LAW.md). The all-gain enclosure and two-radius prior were added after the low-gain test. Priority open.

## OR2125A · CONDITIONAL · Experiment
Keep TC2123A–C on the Gaussian line, with the same 83 batches of 1200 unknown preparations. Take the ordered estimate U and subtract λ times the all-site mean T of r_i D_i. Work before ball projection. Rotate back in both estimates and average over the common proper signed permutation. Write x=|s|², N=99600, g=A−.27z, h=a−dz, k=.27/d. The raw cost comparison includes gain estimation from the same tags. Independent centered additive readout noise cancels from the difference. This comparison does not transfer a sign to wrapped, faulted or projected reports.

## OR2125B · PROVED · Three response coefficients
For each ordered permutation of the three local scores let H'_j be the nominal score assigned at step j after averaging conjugation by earlier gates in Heisenberg order. Each earlier axis b acts by

    exp(−c² ad(H_b)²/50),

since the initial momentum variance is 1/25. This follows entrywise in its eigenbasis from the Gaussian characteristic function. Independent momenta compose in reverse gate order. Loader signs on earlier gates disappear. Write ρ₀ and ρ_b for the central density and the three loaded derivatives. Define t as the average of Tr(H'_j ρ_b) over all 18 assignments (b the assigned axis). Define f and l as averages of Tr(H'_j ρ₀) and Tr(H'_j ρ_z) over the six longitudinal assignments.

With u the rotated signal and μ the conditional batch mean, E_frame μ·u=c t x. Indeed each coordinate has second moment x/3 and cross moments zero, and signs cancel on matched axes. For the nominal local means F_i of TC2123C,

    E_frame mean_i (1+x_i) r_i·F_i = f+l x/3.

The dot product selects the signed longitudinal report, cancelling its sign. Only its longitudinal derivative survives multiplication by x_i and frame averaging.

## OR2125C · PROVED · Exact incremental risk
Let Q=E[(U−u)·T]/h and P=E|T|²/h. Then

    P = h x/9 + (1−h−h x/3)/N,
    Q = (g c t−1)x/3 + g c(1−f−l x/3)/N
        + k(1−2h)c t x/(3N),
    Δrisk = h(λ² P−2λ Q).

For P sum the Bernoulli variances and add the squared mean. For Q take one ordered pair G_i Y_j. The batch in T can coincide with j, with i, or with neither. The independent mean term gives the first summand. The trace covariance with Y_j is c h times the batch average of (1+x_i)(1−r_i·F_i) divided by batch length, by the dark eigenvalues and same-site contraction of TC2123C. The frame average and batch weight give the second summand. For the gain term average r_i times the tag variance. Opposite loader axes cancel the constant and quadratic terms, leaving h(1−2h)u/3. Multiplication by k, division by N and contraction with μ give the last summand. No triple collision is possible. The calibration variance of U itself cancels exactly in this difference.

## OR2125D · PROVED · Decision law
P is positive. The unique pointwise optimum is λ=Q/P with saving hQ²/P. Improvement requires λ strictly between zero and 2Q/P, in either order. For any distribution of incident vectors at fixed bath and c the integrated optimum depends only on the mean squared radius because P,Q are affine. The same conclusion applies to a randomized coefficient independent of the entire experiment and signal after adding h P Var λ to the cost at its mean. A coefficient inferred from the same record need not satisfy this independence.

## OR2125E · PROVED · Enclosure method
Use the exact rational implementation of TC2123 at the minimum-product corner. [Code](checks/control.py) stores imaginary Hermitian entries as their real multipliers. The double commutator for that axis therefore reverses sign. Pairing two imaginary Hermitian matrices uses the positive entrywise real pairing. The maximum absolute row sum of each score is below 2 and the sum of entry magnitudes of each density or derivative is at most 2, checked directly. In operator norm the exponential argument is bounded by 16·1.004²/50 < .33. Degree twelve truncation has induced error at most 2·.33¹³/13! by the exponential series.

For clarity on fixed-point arithmetic, each product entry has at most three summands per charge block. Flooring the summed entry costs at most 1/D with D=10¹¹⁰. A commutator thus costs at most 6/D in row norm, a double one at most 30/D before scalar scaling, and a scaled recurrence step below 40/D including final truncation. The step propagates previous errors by at most .33 in row norm. Summing thirteen terms and composing at most two channels (truncated row norm below 2 as maps) costs below 10000/D. For the analytic tails each exact channel is an average of unitarily conjugated inputs and hence an operator-norm contraction. Two truncations, score norm and trace pairing together cost below 10⁻¹¹ including rounding.

For gain interpolation each channel derivative has induced operator norm at most 16·1.004/25 by differentiating the exponential and using contraction. Two channels, initial norm 2 and trace pairing factor 2 give less than 6. The 61 rational centers spaced .0001 thus cover the entire interval with coefficient error 6·.00005+10⁻¹¹. Substitute lower and upper factors directly in Q (t positive and 1−f−l x/3 positive throughout the tested range). Each affine envelope crosses once. Bound the root by the two envelope roots and round square roots outward.

## OR2125F · NUMERICAL · Transition
[Output](experiments/control.txt) reports the TC2123 tag constants, low-gain envelope values floored in billionths at x=0 and .003162, then global transition radii in millionths. For every c in [.997,1.003] at bath factors (1/2,9/80), Q starts above .000050 and is negative by x=.003162, strictly inside the incident ball. Its unique zero in radius lies in [.050766,.054600] at capture .9 and [.050012,.054023] at unit capture. These are enclosing intervals, not estimates of uncertainty from samples.

## OR2125G · NO-GO · Pointwise dominance
At either capture even knowing this bath and any fixed admissible gain cannot make a constant nonzero λ uniformly safe. A positive λ loses at the outer test radius and a negative one loses at zero. In fact the minimax incremental loss is exactly zero, uniquely at zero subtraction. Mix these two radii with probability Q(0)/(Q(0)−Q(.003162)) on the outer one. The average linear term vanishes and the quadratic penalty is strictly positive. This also excludes independent randomization. It does not exclude a smaller maximum absolute risk because the baseline varies with radius.

## OR2125H · OPEN · Next decision
Can one reduce maximum absolute risk by co-designing the gain and orientation coefficient over the whole bath box? Use C to modify the existing risk polynomial before taking its supremum. Require a matched zero-subtraction comparator and retain postprocessing costs.
