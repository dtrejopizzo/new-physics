# CLOSED · The cost of certifying intensity

## Record check

[476-1](../phase-476-noisy-intensity-core/FINAL-MEMO.md) reopens with an explicit sample model. [Search](bibliography/). Priority OPEN. The mixture size, full-device hybrid and numerical counts were fixed after design. All rates concern an identity test with a separation zone.

## ICT1 · PROVED · Direct calibration lower bound

Use the nominal a and real unit Lipschitz class of NIC1 (cap 15000, zero endpoints) before imposing its intensity tolerance. Grant exact independent arrival coordinates with density q=g² on the unit interval at one per trial. This is an ideal statistical resource, without claiming a physical sampler. Require acceptance with probability ≥.9 when q=p=a² and rejection with probability ≥.9 whenever ‖q−p‖₁>ε. No requirement inside the gap. For 0<ε≤.001 take

    M=2 floor(16.384/ε),  δ=2.1ε,  W=.0588.

Divide the two flat plateaus of combined length W equally into M cells, half on each. On each put a piecewise linear wave ψ with values 0,1,0,−1,0 at successive quarters. Its mean, absolute mean and mean square are 0, 1/2 and 1/3. Choose independent fair signs σ_j once. In each cell set q=p(1+δσ_jψ), elsewhere q=p. These are normalized and have L¹ distance A²Wδ/2>ε. Their positive square roots have slope bounded on the plateaus by Aδ·4M/(2W√(1−δ))<15000, and the unchanged ramps also comply. The perturbations are continuous at joins.

For two independent sign vectors the nominal expectation of the product of their one-draw likelihood ratios equals 1+c Σ σ_j τ_j with c=A²Wδ²/(3M). Taking the nth power and averaging gives the mixture likelihood second moment at most

    cosh(nc)^M ≤ exp(n²δ⁴/(18M)),

using 1+x≤exp(x), A²W≤1 and the even series. Cauchy–Schwarz bounds mixture TV by half the square root of the excess over one. At ε=.001 even n=100 million gives TV<.36 using exp(x)≤1/(1−x) for x<1. The test would require ≥.8. Generally n must be Ω(ε^(-5/2)) since M grows as 1/ε.

## ICT2 · PROVED · Matching order by a quadratic test

Partition the nominal support interval of length .06 into B=ceil(900/ε) equal bins and collect its exterior in one more bin. Use K=B+1, writing p_i,q_i for masses. Replacing g on the interval by its bin means costs at most 15000·.06√.06/B in L² by the pointwise oscillation bound. The nominal a obeys the same bound. Replacing their squares by bin-average densities costs at most twice this per function in L¹ directly: on each bin average |g(t)−g(s)|(|g(t)|+|g(s)|) over s then integrate t. Thus the combined loss is at most 4·15000·.06√.06/B. To ensure a loss below ε/2 we sharpen the averaging: for each t the mean distance to uniform s in its bin is at most half the width. By symmetry the two absolute-value terms are equal after integration. This yields total loss ≤2·15000·.06√.06/B<ε/2. The exterior has no cancellation because p vanishes there.

Let r_i=(p_i+1/K)/2, D=Σ(q_i−p_i)²/r_i. Cauchy–Schwarz gives D≥D₀=ε²/4 under alternatives. For label X use vector Y_i=(1_{X=i}−p_i)/√r_i. Average dot products over all distinct unordered sample pairs and reject above D₀/2. With μ=EY and covariance C the statistic has mean D and variance

    4 μᵀCμ/n + 2 tr(C²)/(n(n−1)).

Indeed expansion about μ leaves a linear average and a centered pair average, uncorrelated with each other and with distinct centered pairs by independence. Since 0≤C≤diag(q_i/r_i), the first quadratic form is at most (2+√(2KD))D. Also tr(C²)≤Σ(q_i/r_i)²≤8K+4KD by squaring p plus deviation and using 1/r_i≤2K (trace monotonicity here follows by taking the trace of the product of the positive difference and sum).

Chebyshev gives at most four times variance divided by D² under alternatives, decreasing in the displayed bound for D≥D₀. Under the null use D₀² in the denominator and zero linear term. Thus n=O(√K/ε²) suffices, matching ICT1 in order. At .001 a conservative sufficient count is 10¹². The [check](checks/certify.py) uses √(2K)<1350 at this tolerance. See the [receipt](experiments/certify.txt). Constants are far apart.

## ICT3 · NO-GO · Supplementary full-device observations at the target budget

At ε=.001 grant both 100000 direct draws and 100000 additional full-device uses as in [FWI2](../phase-467-field-witness/FINAL-MEMO.md), with fresh thermal fields, arbitrary independent register preparations with ancillas and classical adaptation. All direct draws may be disclosed first. Compare positive g=√q to a. Write u=‖g−a‖≤δ by the square-root identity. In [HTC1](../phase-466-hidden-thermal-cost/FINAL-MEMO.md) the denominators differ uniformly by at most 2bu by Cauchy–Schwarz. Hence emitted columns before √b differ by at most 2u since 1/(1−b)+2b/(1−b)²<2 at b=.0001. The triangular field kernels differ in HS norm by at most 3bu: the unweighted product tensors differ by ≤2u, division costs 1/(1−b), and changing denominator costs ≤2bu/(1−b)² before the outer b. Triangular restriction only reduces this norm. The survival factors coincide. Thus the one-particle unitaries differ in squared HS norm by at most (5b+9b²)u²≤6bδ².

Apply the finite rotation argument of FWI2 directly to the relative unitary, whose defect has precisely this HS norm by unitary invariance. The Slater squared overlap is at least one minus the squared defect, hence affinity ≥1−6bδ² on every common history. The late map is common. Conditional transcript TV is at most √(2·100000·6bδ²)<.024. Replace the device by the nominal device keeping direct data and signs fixed, then average. The remaining comparison is a common postprocessing of the direct mixture versus nominal draws, costing <.001 by ICT1. Total TV <.025 rules out the required .8. This excludes neither coherent memory across trials nor stronger interrogation of the control circuit.

## OPEN

These hard alternatives satisfy |J(g)−J(a)|≤δ/4 by the NIC1 centering argument, far below .04. They obstruct full intensity certification while leaving task-specific calibration plausible. Can a coarse test exclude only dangerous core zeros or large thermal errors and leave enough budget for sign readout?
