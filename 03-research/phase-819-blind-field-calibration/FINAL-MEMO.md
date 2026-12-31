# CLOSED · A paid blind test of held-out field risk

## Record check

[818 SFR1–3](../phase-818-staggered-field/FINAL-MEMO.md) assumes uniform per-shot gain and acceptance ranges. [662](../phase-662-blind-drift/FINAL-MEMO.md) uses randomized standards. Here independent labels test the aggregate response of the actual held-out pairs. [Search limits](bibliography/README.md), [rational program](checks/blind.py), [receipt](experiments/blind.txt). The phase cycling, power example and numerical thresholds were fixed during analysis. Priority OPEN.

## BFC1 · PROVED · Two nuisance parameters per scheduled pair

Keep the 6250 disjoint frame pairs, clock and field class of SFR1–2. Count all four preparations per pair, including discarded outer copies. The source for each inner copy is the unit-contrast half-weight code of SFR3 before transfer. A controllable known phase shift is available before untrusted detector noise. Outer copies are isolated and discarded. Require independent pair outcomes conditional on predetermined apparatus parameters and clock. Within each pair allow an arbitrary fixed channel and bounded joint reading P in {−1,0,1} on the two inner inputs, including joint errors and rejections. This encompasses local parity products. The device must not receive the assignment or modulation keys except through the prepared states. Assume ideal phase controls, a trusted standard and identical transfer of standards and signals. This is not device-independent.

Apply the same secret uniform shift from {0,π/2,π,3π/2} to both inputs before noise. Only their difference survives since total charges are at most two. For the desired angle θ, use a zero pilot and a target chosen uniformly among θ, −θ, π+θ, π−θ. Multiply P by the corresponding signs +,−,−,+ to obtain X. Swapping queried endpoints supplies the negative angle. Any randomization of chronological order with a known sign correction can be included in P. The standard uses the same controls with θ=π/2 from a separate known phase preparation. No unknown field is needed on a standard.

For either label, averaging the private choices gives

    E X = μ_i sin θ,      E X² = v_i,      |μ_i|≤1/8,   0≤v_i≤1.

Indeed after the common twirl each moment is a constant plus first sine and cosine. The signed cycle extracts the sine and the unsigned cycle extracts the constant. The surviving cross entry between the two opposite code words has modulus (1/4)². Its sine coefficient against a contraction is at most twice that, including after arbitrary channels by adjoint contraction. This is why a known source weight, but no detector gain oracle, is needed. The inequalities permit sign changes and excess noise. Known shifts do not rescue the synchronized benchmark since the PVT2 erasing prior cancels all nonzero charges of a common query.

## BFC2 · PROVED · Certificate with random allocation

For each pair independently use a standard with probability 1/3, otherwise use a field query from the 4096-point antipodal design of SFR2. Let n be the number of field pairs and C₊, C₋ the positive and negative standard counts. Ignore field outcomes until the following decision. Issue a certificate only if all three inequalities hold:

    n ≥ 4000,
    0.0929 C₊ − 0.1083 C₋ − 0.003 n ≥ 4,
    −0.1084 (C₊+C₋) + 0.0165 n ≥ 4.

For any allowed predetermined sequence the probability of certifying when the field subset has mean μ below 0.06 or mean v above 0.33 is at most 2 exp(−4)<0.037. This is unconditional false issuance probability. It does not bound the fraction of errors among certificates conditional on a rare pass.

Proof. Put a=0.05. On a standard, the exponential of the gain score is bounded above by 1+2aX−0.00255 X² by the three possible outcomes. On a field pair assign the unobserved exponential exp(−a μ_i). It is at most 1−a μ_i+(exp(a)−1−a)v_i by the power series and μ_i²≤v_i. The 1/3,2/3 weighted expectation is at most one since 2(exp(a)−1−a)≤0.00255. Independence bounds the expected product by one. If the field mean is below 0.06 the actual log product exceeds the displayed gain statistic. Markov gives the first error bound. For the second use the standard exponential exp(−0.1084 X²) and the unobserved field factor exp(a v_i)≤1+(exp(a)−1)v_i. Their mixture expectation is at most one by exp(−0.1084)+2(exp(a)−1)≤1. The same argument with the reversed inequality gives the other bound.

## BFC3 · PROVED · Held-out reconstruction

Use the SFR2 estimator with coefficient multiplier G=21/5 on signed X, replacing its parity and gain. Condition on the label pattern and standard outcomes only. If the two population bounds hold, r=2G mean μ lies in [0.504,1.05]. The variance trace is at most 2G²(0.33)/4000. With the same signed orientation as SFR2, its mean vector is the midpoint quadrature of r sin(2f_o)e/2, since the independent grid choices remain private. SFR2 gives risk at most

    [ (5/31) max(1/2, max_r {max(|1−r|,1/3)+r/24})
      + 1.05·9/(8·4096) ]² + 2G²·0.33/4000 < 0.01.

The maximum is at an endpoint by convexity. The code's endpoint factor exceeds 1/2. Hence with probability at least 1−2 exp(−4) the procedure either withholds or issues a true bound on conditional expected whole-field loss, uniformly over the specified fields. This is not a tail bound on a realized loss. Relative to the SFR1 null benchmark the certified expected risk is below half. Nothing is claimed about the risk of an unconditional estimator forced to return a field after rejection.

## BFC4 · NUMERICAL · Nonvacuity and a failure control

For an illustrative independent response with μ_i=0.1225 and v_i=0.25 throughout, issuance probability exceeds 0.91. This is feasible in the ideal code model with full survival, fixed aligned reference, acceptance of the active sector and random parity sign reversal with probability 0.01. Use the SFR2 quadrature product and sign convention. It is not guaranteed throughout the adverse clock class.

For each log statistic let i,j be its coefficients on positive and negative standard outcomes and k its coefficient on a field pair. For t>0 the failure probability is bounded by

    exp(4t+6250(M−1)),
    M=[(v+μ)exp(−ti)/2+(v−μ)exp(−tj)/2+1−v+2exp(−tk)]/3.

This is Markov on the negative exponential and log M≤M−1. Take t=6/5 and 4/5 respectively. For n use exp(−2(6250·2/3−4000)²/6250), by the centered Bernoulli log moment bound t²/8 (second derivative is a tilted Bernoulli variance ≤1/4). Sum the three bounds. The receipt uses degree-12 rational exponential upper bounds on [−1,1] with remainder 3|x|¹³/13!, and positive partial sums for denominator lower bounds. No actual calibration record was supplied or generated.

## BFC5 · NO-GO · Assignment leakage

A device that learns the label can reproduce the example standard distribution and output zero on every field pair. The issuance probability is unchanged because only labels and standard results enter the test. The field estimate then degenerates to a constant, with triangle risk above 0.0207. This violates the shared response assumption and shows why a physically independent, indistinguishable standard matters. Next quantify tolerated differences between standard and signal paths and the cost of phase-control errors. An experimental gate remains open.
