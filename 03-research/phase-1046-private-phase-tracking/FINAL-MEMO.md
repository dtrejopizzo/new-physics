# CLOSED · A private-label phase servo with a finite risk gap

## Record check

[1045](../phase-1045-partner-error-envelope/FINAL-MEMO.md) routes 1045-1 and 1045-2 reopen with predictable controls and private labels. [1017](../phase-1017-drifting-pair-test/FINAL-MEMO.md) used private settings on a different counting task. Keep the [1043](../phase-1043-thermal-partner-separation/FINAL-MEMO.md) input and [1044](../phase-1044-common-filter-certificate/FINAL-MEMO.md) filters. [Design](DESIGN.md), [search](bibliography/), [checks](checks/tracking.py), [receipt](experiments/tracking.txt). Numerical split and projection radius chosen during analysis. Priority OPEN.

## PPT1046A · CONDITIONAL · Timing and counterfactual response

In each of 100000 slots commit the two vacuum transmissions, mode rotation and drift before the current fresh label and analyzer coins. The same response must apply to either label, apart from the intended signal phase. Allow arbitrary dependence on prior classical records. Keep the PEE1045A ranges [0.75,0.80] and λ≥0.98, now varying across slots. The phase is δ+ε_i plus θ on signals only, with arbitrary common δ and |ε_i|≤r=0.1 radians. This changes the nuisance model: 1045 allowed label-specific gains. Neither a quantum side channel to unused modes nor advance access to future coins is allowed.

Use the product reference first. For Y=+1 (signal) or −1 (pilot), write α₊=δ+θ and α₋=δ. The difference Z of the two counts has conditional mean A_i cos(α_Y+ε_i−β) at analyzer angle β and second moment ≤0.8, with 0.636≤A_i≤1 by PEE1045B. Realized settings may depend on Y. The same physical source is used for both labels. The actual finite stream differs in total variation by at most 2·10^−15 as in 1045: apply the initial trace bound to the entire adaptive instrument on the selected modes. At each fixed history the ideal direction and tapered direction differ by a mode rotation of norm distance ≤2^−200. Replacing one step at a time costs at most that amount per slot, by conditional contraction. The source is fixed and each rotation acts on a separate outgoing cell. This argument requires that nuisance adaptation use the classical history only.

## PPT1046B · PROVED · A common center without a stationarity assumption

In the first n=20000 slots draw Y uniformly from {−1,+1} and β uniformly from {0,π/2}, independently. For each of four coordinates average over all n slots the variable 4Z times the indicator of its label and setting. The conditional expectations of the four variables, grouped as two complex numbers, are A_i exp(i(α_±+ε_i)). Consequently the two sums of predictable means divided by n are rotations by α_± of the very same random phasor

    P = Σ A_i exp(i ε_i)/n.

Its argument lies in [−r,r] and |P|≥0.636 cos r. This is a pathwise identity, not conditioning on a realized adaptive trajectory.

For each coordinate the martingale difference is bounded in absolute value by five and has conditional variance ≤3.2 by the indicator probability and the second moment. For centered increments with these bounds the conditional exponential moment is at most exp(3.2 t²/(2(1−5t/3))) for 0<t<3/5. Expand the exponential, bound moments of order j by 3.2 times 5^(j−2) and use j!≥2·3^(j−2). Iterate and use t=s/(3.2+5s/3) for either sign. Thus the probability of any coordinate error exceeding s=0.087 is ≤8 exp(−n s²/(2(3.2+5s/3))) < 8 exp(−22).

Take rough arguments B₊,B₋, with arbitrary fallback at zero. On success each differs from α_±+arg P by at most b=0.2, since √2 s < 0.636 cos(r) sin(b) and distance to a ray bounds the angle. Lift the two angles for analysis so both inequalities hold on the real line. The true difference then lies within 2b of B₊−B₋. In implementation arbitrary representatives work since independent shifts by full turns change neither analyzer setting modulo 2π nor the reported unit estimate.

## PPT1046C · PROVED · Projected difference tracking

Start x₀=0. In the next M=80000 slots draw a fresh fair Y after commitment. At step j=1,...,M measure at

    β = B_Y + Y x_(j−1)/2 + π/2,
    x_j = project onto [−2b,2b] of (x_(j−1) + 2 Y Z/(c j)),
    c = 0.569.

Return exp(i(B₊−B₋+x_M)). All trials count including pilots; the label counts are random. On rough success put x*=θ−(B₊−B₋) in the chosen lift and d=x*−x_(j−1). The two residuals before the quadrature shift are h±d/2, with h the common midpoint. Since opposing corrections cancel in that midpoint, |h|≤b+2r. Hence

    E[2YZ | past, commitment] = 2 A_i cos(h) sin(d/2).

Its product with d is ≥c d² by |d|≤4b and the elementary bounds cos h≥1−h²/2 and sin(d/2)/(d/2)≥1−(2b)²/6. Its conditional second moment (of 2YZ) is at most 3.2. No estimate of A_i or ε_i enters the update.

Projection cannot increase distance to x*. Thus conditional squared error after the update is bounded by (1−2/j)d²+3.2/(c²j²). Multiply by j² and use j²−2j≤(j−1)². Telescoping conditional on the initial good history gives mean squared error ≤3.2/(c²M). This includes step one, without multiplying a previous upper bound by a negative number. Squared chord loss is at most this squared real error on success and at most four on failure. The physical risk is bounded by

    3.2/(c²M) + 32 exp(−22) + 8·10^−15 < 0.000124.

The bound is uniform in the allowed history-dependent deviations. Per-slot adaptive angle changes and timely feedback are assumed. No timing cost for that feedback is certified.

## PPT1046D · PROVED · Matched comparison and failure under advance labels

The comparator may choose any preset or independently randomized label string, including the private-label distribution here, and any joint measurement of the attenuated emitted planes. On the fixed submodel of zero drift and both transmissions 0.8 the TPS1043C bound applies: condition on the labels, use the uniform torus prior and average the resulting lower bound, which is label-count independent. Thus its minimax risk over the new nuisance class exceeds 0.000139. The partner certificate is more than 10 percent below that lower bound. This does not compare to a decoder free to capture the partner itself.

If the current label is disclosed before drift commitment, choose θ=2r, δ=−r and ε_i=−Y_i r, or reverse all signs. The physical phases in both experiments are exactly zero for every possible realization of the labels. By induction even adaptive analyzer histories have identical laws. The average unit-circle loss is at least 2−2 cos(2r)>0.039 for r=0.1. This counterexample changes the timing assumption only. It does not imply that a physical apparatus achieves label-independent drift or that a private random seed precludes leakage during actuation.

The next issue is finite feedback latency: can a bounded number of angle updates retain the advantage without trusting drift to stay fixed throughout a batch? This is a conditional phase-readout result, not a hardware closure or a priority claim.
