# CLOSED · Sharp envelope for unequal losses and a noisy standard block

## Record check

[653-1](../phase-653-lossy-causal-companions/FINAL-MEMO.md) reopens for matrix losses and unprotected calibration. [114](../phase-114-switch-response/FINAL-MEMO.md) and [116](../phase-116-uncertain-register/FINAL-MEMO.md) already give scalar inversion and incident-row stability. [Search limits](bibliography/README.md). The initial total row tolerance .0015 was not certified by the dilation estimate. The final [rational checks](checks/matrix.py) use .002; [receipt](experiments/matrix.txt). Priority open.

## MLT1 · PROVED · Worst prescribed damping under a positive order cap

Use LCC1's passive Markov register with one chiral input on [0,T]. Replace scalar damping by measurable 0≤D(t)≤γ(t)I with integrable γ, and auxiliary input and output couplings by the positive square root of D. Preserve the common independent isotropic quasifree bath and initial occupation. The design is allowed to know D before programming. For fixed target column R set

    Gγ(t)=exp(−∫_t^T γ) [I−∫_t^T exp(∫_s^T γ)R(s)R(s)* ds].

Exact finite-action capture for every such profile is possible iff Gγ(0)>0. Moreover the smallest common upper bounds on squared coupling (pointwise almost everywhere) and integrated action are respectively

    R* Gγ⁻¹ R,       ∫ R* Gγ⁻¹ R.

Both bounds hold for the same design rule. No commutation at distinct times is required.

Proof. For zero internal Hamiltonian integrate backwards

    W′=(RR* W^(−*)+WD)/2,   W(T)=I,   b=W⁻¹R.

On any interval of existence G=WW* satisfies G′=RR*+WDW* and G≤I. Thus G′−γG≤RR*. Integrating backwards with the scalar integrating factor yields G≥Gγ. The strict condition supplies a uniform positive lower bound on the compact interval and hence continuation (locally Lipschitz in W away from singularity with integrable coefficients). The constructed b realizes R. Its squared norm is R*G⁻¹R≤R*Gγ⁻¹R. With D=γI equality holds even allowing any integrable internal Hamiltonian because it cancels in the Gram equation. The same scalar case forces necessity by invertibility. For a fixed nonscalar D the identity ∫||b||²=−log det G(0)−∫tr D follows by differentiating log det G. This theorem optimizes a worst case with reprogramming, not a single universal waveform.

For the original FCC2 gate pairs, η=.95 and γ=.02/T, G≥.03I by LCC2. The zero-H drive obeys b′=W⁻¹R′−(D+bb*)b/2. With ||R||≤√(12η/T), ||R′||≤√(182η)π/T^(3/2), the receipt gives peak below 20/√T and slew below 4300/T^(3/2) almost everywhere. The uniform action bound remains 2 log(98/3). The slew estimate is sufficient only.

## MLT2 · PROVED · A common disruption allowance for all attempts

Allow a residual actual damping D̃≥0 with ∫||D̃−D||≤.0004 and a Hermitian detuning with integrated operator norm ≤.001. Both may change with setting and earlier records but are fixed linear profiles for each attempt, independent of the fresh unknown inputs. No assumption of independent port errors in the physical capture is needed. Retain independent downstream binary electronics and common bath occupation as in LCC2.

Compare first the damping change alone. For the incident-line map K the [116](../phase-116-uncertain-register/FINAL-MEMO.md) variation-of-constants argument gives ||K̃−K||≤δ=.0002: the nominal trajectory from any unit incident wave has norm ≤1 by flux conservation and the actual homogeneous propagator contracts. Both maps contract. Their auxiliary Gram matrices B=I−KK*, B̃=I−K̃K̃* then differ by ≤2δ, and B=.05I. Auxiliary inputs can be replaced for each device by two independent modes of the same scalar occupation with row matrix √B or √B̃, since normalizing the auxiliary rows makes them orthonormal and the common gauge-invariant quasifree state restricts to identical product modes. This reproduces the entire two-port record for any independent line state, including non-Gaussian inputs.

In this common dilation the row-map difference is bounded by

    √(δ² + (2δ/.44)²),

because both positive square roots exceed .22I and the nominal one is scalar, so their difference is bounded by spectral division. Compare next actual damping with and without detuning in the same physical dilation. LCC3 bounds that row difference by .001. These two comparisons can use different dilations: apply the triangle inequality to expectations, not a presumed common microscopic bath trajectory. Their summed tolerance is below τ=.002. In each comparison the occupation operator norm difference is at most the row distance by LCC3. Products of j calibrated factors are controlled by telescoping in each dilation. Standards with known ideal input occupations thus have conditional click means within τ of their nominal responses. This includes the entire standard block.

## MLT3 · PROVED · Finite reconstruction risk with dependent calibration errors

Use the [652](../phase-652-finite-companion-controls/FINAL-MEMO.md) schedule and original source family: two independent static logical phase offsets shared with the coherent reference (their values need not be random), 15000 double standards, 15000 empty standards, 10000 phase references and 60000 fresh live copies. The matched odd companion overlap is ≥.65. The target is the entire complex two-block density matrix. Nominal occupied and empty probabilities are in [.90,1] and [0,.01] by LCC2; clip empirical estimates to those nominal intervals even if actual rates leave them.

For each standard stream of size K=15000, the centered average about predictable means has two-sided tail ≤2 exp(−2Kx²) by conditional Hoeffding iteration. Integrating gives fourth moment ≤1/K². Thus the clipped estimation error relative to nominal has L⁴ norm ≤1/√K+τ. In the nominal corrected single-port observable, the logical operator error has norm bounded by twice the sum of the two absolute rate errors divided by .89 for a longitudinal setting. More sharply it is twice their maximum divided by .89, since it is diagonal on the two signs. A maximum need not share the individual fourth-moment bound.

We therefore use the following uniform bound. The maximum has L⁴ norm at most 2^(1/4)/√K+τ by the fourth-moment union bound before adding drift. The transverse gain error after polarity averaging is bounded by the sum of both errors divided by .89. Both are covered by

    ε=2(1.19/122+τ)/.89.

Hölder bounds the RMS product of two such operator errors by ε², without independence. Thus the nominal calibration term in LCC3 is bounded by (1+ε)^j−1 for j=1,2. The remaining word and reference bounds of LCC3 apply with τ=.002 by MLT2. In detail, put W=1.1/(.89·.65) and

    r_j=√((3W²)^j/60000)+2jτ W^(j−1)/(.89·.65)+(1+ε)^j−1,
    r_ref=8(1/√5000+2τ)²/(.89·.65)².

The total squared Hilbert–Schmidt risk is below **.103** versus the unchanged .5 single-mode lower bound of CRR2. Its certified upper expression is (√((6r₁²+9r₂²)/4)+√(2r_ref))². This charges all 100000 attempts and does not require nominal calibration shots. It still assumes trusted source preparation, bounded disturbances and fresh isotropic reservoirs.

## OPEN

The remaining control questions include broadband bath memory, dynamic relative phase and the physical cost of matched reference states. No claim of experimental validation or full program closure.
