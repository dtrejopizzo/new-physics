# CLOSED · One counter on each side with uncalibrated joint electronics

## Record check

[329-1](../phase-329-blind-wick/FINAL-MEMO.md) reopens with a different preparation and a stronger null. [Search](bibliography/). Priority OPEN. The [199 score](../phase-199-sea-correlation-test/FINAL-MEMO.md) and [201 preparation](../phase-201-single-sea-test/FINAL-MEMO.md) are inherited. The change is random ray selection and a joint uncalibrated binary channel. Numerical settings below were chosen for a positive gap. This is a predicted experiment, with no observed counts.

## BPT1 · PROVED · Exact parity reduction

On each trial draw four independent private fair choices x,y in {0,1} and s,t in {−1,1}, independent of the past and source. Use SCTEST1 axes A₀=Z,A₁=X and B₀=(Z+X)/√2,B₁=(Z−X)/√2. On each side count **only** the chosen eigenray with eigenvalue s or t. There is one occupation bit per side even for vacuum or double occupation. Let them be a,b. Permit a joint stochastic response to (a,b) with reported sign R, for instance parity of two noisy bits. Its conditional expectation table w_ab must be fixed before the current choices. It can process both occupations jointly and need not factor. The scoring computer later forms

    T=(−1)^(xy) s t R.

No choice or auxiliary analog data may enter the response except through the two bits. Every clocked trial counts. Define γ=(w₀₀−w₀₁−w₁₀+w₁₁)/4, so |γ|≤1. The multilinear expansion of w is a constant plus single-bit terms and 4γ ab. Averaging against st eliminates the first three terms and turns 4ab into the product of number differences, since the sum of s times the selected occupation over s equals the local number difference. This is an operator identity for even local projectors on distinct rails. After averaging x,y the score effect for its mean is

    γ (ZZ+XX)/(2√2)=γ(F₊−F₋)/√2

with the two Bell projectors of SCTEST1 extended by zero outside joint singles. Because T is binary the two averaged effects are exactly (I±mean operator)/2.

## BPT2 · PROVED · Two nulls and their limits

For a classical response table condition on shared randomness, hidden variables and past. Each input bit can depend on the local setting and local sign. Replace each local number difference by a(x,+)−a(x,−) or b(y,+)−b(y,−), in [−1,1]. The four-term expression divided by four is at most 1/2 in absolute value by |u+v|+|u−v|≤2. Even a joint postprocessor of the two bits with such a hidden-variable-dependent table preserves this ceiling. This includes independent draws and positive mixtures of local tables. The [check](checks/parity.py) also enumerates all 4096 deterministic triples of tables.

For convex mixtures of parity-invariant quasifree inputs, including anomalous pairing, both Bell expectations are ≤1/2 by [GW1](../phase-091-paired-mixture-witness/FINAL-MEMO.md) and local basis changes. Consequently the conditional mean is ≤1/(2√2), also for negative γ. This requires trusted ray projectors and an electronics table independent of the quantum input conditional on any classical preparation label with convex Gaussian conditional state. It allows common Gaussian loss before choice. For both nulls these assumptions apply on each trial conditional on the prior record. There is no claim about arbitrary contextual memory or untrusted measurement geometry.

If the response receives x,y, a local source can send a=(1−s)/2 and b=(1−t)/2. Electronics can return R=(−1)^(xy+a+b), forcing T=1. Thus the isolation assumption is substantive. Even without direct leakage, input-dependent timing or extra bits can violate the two-bit model. This is not a device-independent test with unrestricted communication.

## BPT3 · CONDITIONAL · A 40000-trial interacting continuum test

Use SST1's single chiral sea, 40000 disjoint 17W windows at D=4, fresh half-occupied load registers, loading transmission .99, one independent A electron per trial, two balanced B rotations around the local repulsive charge gate with area π, then separated analyzers with equal transmission .99. Keep phases, clock and port conventions of SST1. The gate is before separation. The source supplies no initial entangled pair. The alternative assumes predetermined possibly different joint tables across trials, independent electronic draws given the occupations and γᵢ≥.92. For instance a parity error probability ≤.04 on each input suffices. These are performance assumptions only. The null needs no lower bound on γ.

By SST1 and BPT1 each averaged binary effect pulled back to the loaded B modes has mean operator γᵢ·.99² |10〉〈10|/√2. In particular both effects are diagonal. Products across trials therefore admit the same occupation-string calculation as SST2, despite sea correlations. This argument uses independent settings and the alternative's product electronics conditional on any predetermined schedule. It is not a local simulation of the setting-resolved records.

For each of the two defect counts (holes on u, occupations on v), the probability of exceeding .06n is bounded by (1+.0325)^n/2^(.06n) as in SST2: diagonalize the restricted one-body covariance, multiply the Bernoulli generating functions at two and use the arithmetic-geometric mean. Thus except for twice this tail at least .88n trials have u alone. Conditional on any such string the independent score mean averaged across trials exceeds .561076.

Reject the union of the two specified nulls at sample mean ≥.53. For bounded scores ±1, the log moment generating function of each centered increment has second derivative at most one (tilted variance), hence is bounded by λ²/2. Conditional iteration and exponential Markov optimization give exp(−n gap²/2) for either one-sided deviation. Use gap .03 under the null and the certified mean minus .53 under the alternative, adding the two defect tails only for the latter. The [receipt](experiments/parity.txt) certifies false rejection below 16 per billion and miss probability below 5 per billion by positive exponential sums. These are per-experiment bounds for a prespecified test. Total resources include 80000 single-counter readings, 40000 charge gates, 40000 A preparations, 80000 initialized B levels and at least 680000 W of free-coordinate duration. Analyzer and gate settling are not priced here.

## OPEN

The test targets output states after the specified interaction. It does not assign an observed violation uniquely to that gate or establish that a particular device attains the assumed efficiencies. Determine how setting leakage, finite gate error and sea memory jointly limit the separation when the averaged effects cease to be diagonal.
