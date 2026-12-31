# CLOSED · Uniform phase alignment and certification

## Record check

[776](../phase-776-shared-phase-record/FINAL-MEMO.md) obtains joint power only near zero and identifies an orientation ambiguity. Change the pilot state and reserve independent alignment data. Keep the [775](../phase-775-paid-switch-audit/FINAL-MEMO.md) isolated stationary channels and its two conditional nulls. [Search limits](bibliography/README.md), [check](checks/align.py), [receipt](experiments/align.txt). Constants tuned on analytic bounds, including changing the active count from 540 to 500 and Gaussian stake from .135 to .16. No measured data or priority claim.

## APR1 · PROVED · Uniform size under adaptive alignment

Use the continuum rail basis of SFR1. The right path applies D(δ)=diag(1,exp(−iδ)) before all programmed operations. The offset is unknown. Within the selected pairs all other rotations and occupations are exact. No leakage of settings, commands or trial roles to electronics. Independent fair physical swaps and corrected differences as in PSW1 throughout.

* 20000 parallel pilots. Left inject one known single, right inject an independent trusted (|0⟩+|1⟩)/√2 upstream of D. Read X then Y on the right for 10000 shots each. Keep the PSW1 activity gate of at most 4200 active arms. Every arm contains one particle so the pilot activity proof is unchanged.
* 18000 source pairs. Read X⊗X and Y⊗X on 9000 pairs each. Let β̂ be the polar angle of the two sample mean products. Let γ̂ be the corresponding angle of the two right pilot means. Use zero for undefined angles. Return θ̂=β̂−γ̂ modulo 2π regardless of gate success.
* 62000 fresh source pairs. Apply D(β̂) after the unknown offset on the right before each random conjugate rotation. Use fresh SYA1 settings and score T. Require the gate, product of (1+.16 T)/(1+.16 b) at least 20 with b=.11²/√8, and at least 392 positive scores among the first 500 nonzero scores. Fail if fewer than 500 activate. Every trial enters the product.

Condition on training history. The fixed local unitary preserves the Gaussian hull since creation operators mix linearly and Wick contractions transform multilinearly. For Gaussian inputs the gate or the product controls size at .05 by PSW1 with exact rotations. For local tables with fixed total occupation independent of private settings, PSW1 gives E T≤E T²/2 given the past. Thus the positive probability conditional on activation is at most 3/4 whenever defined. Summing over possible waiting times gives probability at most 3/4 that the next active score before deadline is positive. Pad missing activations with negatives. Successive conditional uniforms couple the positive indicators below independent Bernoulli(3/4) indicators by thresholding each at its conditional probability. The exact binomial upper tail is ≤.05. Thus the intersection controls size on either null even with training-dependent preparation satisfying that null conditionally. This relies on the controlled response model and does not certify arbitrary local devices.

## APR2 · CONDITIONAL · Uniform joint power

Assume iid SFR1 pure-circle pairs, exact rail selection, constant δ, g_A,g_B≥.099 and h_A,h_B≤.10. Write G=g_A g_B. Direct Pauli action gives pilot vector g_B times the unit vector at γ=−δ and training vector G times the unit vector at β=θ−δ. The correction therefore leaves residual β−β̂ independently of reference estimation error.

For either vector divide all observations by the true amplitude and multiply by its lower bound r (.099 or .099²) for analysis only. This preserves angles. Each component observation has absolute value ≤1, second moment ≤v (.10 or .01) and centered magnitude ≤1+r. To miss the wedge of half-angle a around the true direction, at least one of the two inward unit normals must have sample projection ≤0. Each true projection is r sin a. Projecting the independent component sums gives total variance ≤nv and summand bound 1+r since squared normal coefficients sum to one. The exponential series argument of SFR2 therefore bounds failure by

    2 exp(−n t²/[2(v+(1+r)t/3)]),   t=r(a−a³/6).

Use n=10000,a=.13 for the reference and n=9000,a=.36 for the pairs. Both successes imply circular error ≤.49 radians.

Given alignment success the SYA1 average gives E T≥m=.099²(1+2(1−.36²/2))/(3√2). Activity is h_A h_B between .099² and .01. The Gaussian product miss follows from the PSW2 inverse moment with this m and 62000 factors. The active count is binomial with mean μ≥62000 × .099². Its shortage probability is bounded by exp(−(μ−500)²/(2μ)), decreasing in μ. Indeed Markov on exp(−λ count) and 1−exp(−λ)≥λ−λ²/2 give this with λ=1−500/μ. Given activation locations, signs are independent with positive probability at least (1+m/.01)/2. Use the exact binomial lower tail through 391.

The check rounds up each miss in parts per million using rational arithmetic, reciprocal truncated positive exponential series and outward square roots. Gate, reference, alignment, shortage, local and Gaussian misses sum to at most 33532 per million. Uniformly over θ and δ the probability of both rejections and circular error ≤.49 exceeds .966468. This is joint unconditional success. The shot price includes pilots but presupposes an independent coherent standard, stable phase transport, ideal controls and trusted isolation. It does not price their manufacture or bandwidth.

## APR3 · NO-GO · Reference cost and gauge freedom

If the reference itself has unknown phase ξ then adding the same shift to ξ, θ and δ leaves every incident post-offset vector unchanged. This remains true under adaptive choices by induction on records. A trusted origin is substantive.

Even with a known origin consider the allowed submodel of independent flagged erasure with survival .10, product equatorial right references and no other offset-sensitive inputs except source pairs. Move θ with δ to keep β fixed. Two offsets separated by Δ just above .26 require disjoint .13-accuracy regions. With k surviving references the overlap magnitude is |cos(Δ/2)|^k. For two pure vectors of overlap magnitude c the difference of their projectors has trace zero and squared trace norm in the Hilbert–Schmidt sense 2(1−c²), hence eigenvalues ±√(1−c²) on their span. Maximizing the difference over effects by projection onto the positive part gives equal-prior error (1−√(1−c²))/2≥c²/4. Identical additional states cannot help since averaging any joint effect over them induces a reference effect. Even revealing flags and permitting collective readout gives average error at least

    (.90+.10 cos²(Δ/2))^n / 4

for n references. At Δ=.26 this exceeds .000768 through n=3400 by the alternating cosine bound in the check, hence also for sufficiently close larger Δ by continuity. Nearest-center decoding contradicts uniform .13 accuracy at that miss rate. This lower bound concerns the separate reference specification, not optimal allocation for the combined task.

Next determine which relative phase functionals remain estimable under drift without an absolute standard. No general packet, bandwidth or optimality claim.
