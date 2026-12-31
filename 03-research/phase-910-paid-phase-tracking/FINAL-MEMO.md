# CLOSED · Paid pilots restore a causal phase score

## Record check

[909](../phase-909-shared-drifting-burst-clock/FINAL-MEMO.md) SDRC3 excludes the target for independent Haar trials under a Gaussian static detuning. [901](../phase-901-homogeneous-clock-learning/FINAL-MEMO.md) HCLK1 suggests learning an auxiliary angle. Keep [908](../phase-908-public-phase-routing/FINAL-MEMO.md) deterministic M=10 routing. [Search](bibliography/), [check](checks/tracking.py), [receipt](experiments/tracking.txt). Constants selected after design.

## PPTC1 · PROVED · Sequential likelihood with paid labels

Keep SDRC1's fixed endpoint schedule and independent availability ρ=0.8Q. Use 40 blocks of 2500 attempts. Begin each in a single memory energy eigenstate. In each block send 80 preparations of known phase zero followed by 2420 independent uniform phases. Pilots and misses score zero in expectation. The source must maintain the same phase convention. Pilot states are a genuine supply of asymmetry. No initial coherent receiver state is needed. Reset uses an invariant discard and eigenstate preparation. Charge span, not reset work, is budgeted.

First use the unbounded integer version of the SDRC1 Fourier sum update. This is a comparison process only. For memory state τ write w(φ)=sum τ_lm exp(i(l−m)φ) relative to Haar measure, initially one. A rotation by ξ changes w to w(φ+ξ). A report α on a received state σ updates it by multiplication by

    sum_xy σ_xy exp(i(x−y)(φ−α)).

This follows directly from the Kraus density of SDRC1. Common integer centering shifts cancel. Integrating the final density proves an exact representation by a uniform initial angle φ and conditionally independent reports given φ and the detuning ξ, with effective phase θ_i+φ−iξ at within-block trial number i. In particular the expected complex report phasor, taken as zero on misses, is m_i exp(i(θ_i+φ−iξ)), where 0.532<m_i≤0.54. Indeed m_i=ρ h_i from SDRC1, using VPR2 without the receiver cosine factor and the input ceiling 3/4. This representation applies to pilots as well as data; the decoder does not know φ.

## PPTC2 · PROVED · Prediction under persistent detuning

Let ξ be one centered Gaussian detuning for the entire experiment with rms σ=0.00015 radians per attempt. Use Z, the mean of the 80 pilot phasors with zero on misses. Subtract arg Z from each subsequent report in the block (arbitrary fallback at zero). No future pilot is used. Condition on φ,ξ with |ξ|≤0.001. The pilot mean μ lies in the angular sector of the pilot directions and has modulus ≥0.532 cos(0.08)>0.53. Its angle differs from the current reference direction by at most i|ξ| in unwrapped coordinates.

Write W=Z/μ, r=|W−1| and e=arg W. Each centered pilot has squared norm expectation ≤v=0.72−0.532² and norm ≤2. For n=80 independent centered vectors,

    E r² ≤ V=v/(n·0.53²),
    E r⁴ ≤ U=(4nv+3n(n−1)v²)/(n·0.53)^4.

Expand the squared norm of the sum twice. Singleton indices vanish. Each repeated pair contributes at most the product of second moments by Cauchy–Schwarz and the fourth moment of each vector is ≤4v. When r≤0.7 the real part is positive and |sin e|≤r by projection, so 1−cos e≤0.6r². Globally the normalized direction differs from one by at most 2r, giving 1−cos e≤2r². Therefore E(1−cos e)≤D=0.6V+2U/0.49. Also |E sin e|≤V since E Im W=0 and |(1−|W|)sin e|≤r², including zero by arbitrary unit fallback.

For data trial i the expected directional deficit relative to the current reference is at most D+i|ξ|V+i²ξ²/2 by expanding the cosine. Outside the cutoff charge deficit two. The Gaussian tail is ≤2 exp(−0.001²/(2σ²)) by the exponential moment bound. Thus the mean deficit over data positions is at most

    d = D+2500σV + σ² sum_{i=81}^{2500} i²/(2·2420) + 4 exp(−0.001²/(2σ²)).

A lower bound on the all-attempt score is (2420/2500)(0.532−0.54d), using the smaller amplitude on the ideal term and larger on the deficit. Independent block scores are not required. This covers arbitrary fixed endpoint sequences, even those switching during calibration.

## PPTC3 · PROVED · Finite memory with record-level control

Use 17046 levels, starting at 8520, with the SDRC2 guard and cumulative floor centering in each block. Guard failure aborts that block with uniform guesses. In the unguarded comparison, conditional on availability, the memory diagonal averaged over prior reports is an ordinary walk of independent energy draws with range length at most 11. This holds even for known pilots: integrating the Fourier output kills unequal input energies. Drift leaves the diagonal unchanged. The probability of being outside the guard at any specified step is ≤2 exp(−2·8500²/(121·2500)) by the bounded-increment bound in SDRC2.

Since later scores use the pilot record, diagonal failure probabilities alone would not justify classical conditioning. Instead insert the guards one at a time with ideal prefixes. For a failure probability p the success projection changes the full joint state in trace norm by at most 2√p by purifying and expanding the difference of the two outer products. The abort flag adds p. Trace-norm contraction through the suffix bounds the expected score change by ≤3√p per step. This argument includes all classical reports. Summing over 2500 steps costs below 10^−6 per block average and hence also for the full average. The [rational certificate](experiments/tracking.txt) verifies a final lower bound above 0.48 including all 3200 pilots.

## OPEN

This is a sufficient budget, not a minimum. Compare shorter training or adaptive refresh with an information lower bound. Phase-labelled preparation, ideal reset and storage stability apart from the stated drift need physical pricing. No independent-error, novelty or hardware claim. All gates OPEN.
