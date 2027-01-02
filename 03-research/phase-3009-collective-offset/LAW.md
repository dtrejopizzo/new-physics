# Restoring absolute phase with a single-pass collective standard

## Record check
[Design](DESIGN.md), [screen](bibliography/), [offset obstruction](../../05-meta-and-planning/42-MATCHED-AUDIT.md), [analyzer](../phase-3008-analyzer-symmetry/LAW.md), [risk calculus](../phase-3005-observable-gain/LAW.md), [earlier clock](../phase-1605-phase-clock/FINAL-MEMO.md). Reopen 3008-7. Fixed dither trials failed to certify the entire range. The count-dependent schedule and constants are post-design. This is a theoretical resource comparison.

## CO3009A · CONDITIONAL · Interface
Take AS3008 with stable effective k≥.655, η≥.95 and two arbitrary fixed local phase offsets δ_A,δ_B immediately before trusted controls. Each signal angle becomes φ_i+δ_i. The estimand is the original pair φ_i. Keep 20 orientation standards and allocate 500 pairs to phase calibration, one electron per station per pair. Use 49740 paired graph rounds. Charge 100000 injected pairs and require the original total expected graph score ≥gk·12500η⁴ with g=12/13. Standards earn zero. Always estimate, without conditioning on any diagnostic. The compressed oracle knows both offsets and all constants and gets 50000 graph rounds.

Grant a separate lossless reference channel through exactly the same phase elements, known phase conventions before and after them, and collective preparation and readout. The 500 particles at each station are distinct orthogonal packet slots with dual rails. Tensor qubit states embed by creating one fermion per slot in fixed order. Use translated orthogonal compact positive-band packets (constant spectral modulus on a band of width W and delays 2πj/W). The phase acts equally on the slots. No finite capture, loss or coherence guarantee for this additional channel is assumed.

## CO3009B · PROVED · Collective correction
At each station let |j⟩ have the first j of s=500 slots on rail one, others on rail zero. Prepare coefficients b_j=√(2/(s+2)) sin((j+1)π/(s+2)), j=0,...,s. Every electron passes once. The coefficients acquire factors exp(ijδ). Embed into 512 levels by zero padding and measure the inverse Fourier transform. For output angle ψ=2πm/512 the mean exp(i(ψ−δ)) is sum b_j b_{j+1}=cos(π/502). Indeed Fourier orthogonality leaves only adjacent indices without wrap. The sine recurrence with zero endpoints gives the last identity and the squared sine sum is 502/2 by the geometric sum.

Rotate each graph disk estimate back by −ψ. Conditional on its uncorrected value z, independence gives an excess squared loss 2(1−cos(π/502)) Re(z exp(−i(φ+δ))) ≤ (22/7)²/502². This also applies to biased disk estimates. Do not feed ψ into the graph schedule.

## CO3009C · PROVED · Adaptive allocation
Use OG3005 with first sine denominator coefficient .666 instead of .675. Let p=η⁴/4 here denote the nonzero probability, i the number of nonzeros in the first 340 graph rounds. Use

    c(i)=.907−.09(i/340−.95⁴/4)

instead of .897, including the second control variate and sines. No post-pilot draw can occur before round 341. The corrected pilot directions are independent of the zero schedule. The physical pilot length T in nonzero draws is also independent of i. Write N=49740p. The normalized expected score is bounded below by

    200−10⁻¹⁰−.02 + (N−359)(1−.01239)(1+E c)/2.

Indeed E c=.907−.09(p−.95⁴/4), and Cov(c,D)=−.09p(1−p) for total nonzero count D. Half the absolute covariance is below .02. Truncating negative remaining counts to zero only helps. The pilot credit and moments are those of OG3005. The code takes the lower count and lower mean cosine within each rectangle and normalizes the count-dependent expression at its lower η endpoint, valid since for fixed cosine the normalized bound increases with η.

## CO3009D · PROVED · Correlated count and angle
Condition on i. D=i+Binomial(49400,p). For n=D−T, replace n−1 by max(n−1,8399) as in OG3005. Put L_i=49400p+i−360. The conditional expected reciprocal on usable paths is bounded by

    R_i=1/L_i+(49400p+1041)/(8399 L_i²)+10⁻¹⁴.

This follows by expanding at L_i, using E T≤359, E(T−340)²≤680 and independent future arrivals. Conditional shortage probability is below 10⁻¹⁴ by Hoeffding exponents above 44 for D and 55 for T. An initial exponent 55 for D was too strong and was corrected. Both R_i and 1/(1−c(i)²) decrease with i. R_i decreases with p as well. Hence the average R of R_i/(1−c(i)²) is upper bounded at the lower p endpoint by binomial coupling. The code rounds up at scale 10¹⁶. For the second reciprocal power charge a further 1/(8399(1−c(0)²)).

Use OG3005C with the denominator factor 1−c² absorbed into R. For arm B the constant variance numerator is 2(1−H c²)/h² with H=.68(2k_lower−.68)>0. Decompose (1−H c²)/(1−c²)=(1−H)/(1−c²)+H for the leading term, using the unconditional reciprocal bound for H. For the remaining positive terms bound this numerator at c(340) and the coefficient of the deficit at c=1. For the squared bias with multiplier u above one, use E d≥.01035 in the negative linear term. All other moment bounds are unchanged. Add B's calibration loss to each upper bound.

## CO3009E · NUMERICAL · Comparison
[Replay](checks/control.py), [output](experiments/control.txt). Across 50 transmission intervals and 209 gain intervals up to .707107 the risk ratio to the compressed oracle lower bound is below .993 and normalized score slack exceeds .000113. At η=.97, k=.9802·.98/√2 the full risk is below .001441. These are unconditional guarantees. The IP3006 issuance threshold is not transferred to the changed dither.

## CO3009F · NO-GO · Equal-size independent standards
Restrict to φ_A=−δ_A so the graph carries no information along this path. The orientation standards are unchanged. With 500 independent single-pass rail probes of δ_A, total integrated information is ≤500 even with a collective measurement, by four times the variance of the sum of the rail-one projectors. Purify each input separately and apply Cauchy to each effect after centering the generator. The periodic score argument of SS3003F gives worst disk risk ≥1/501, strictly above E at the same nominal channel. This lower bound requires that no other system senses δ_A separately. It excludes neither correlated inputs nor repeated encounters.

## CO3009G · OPEN · Physical realization
Price reference loss, storage, preparation and control bandwidth. A lossless collective interface with exact phase sharing is a stronger resource than the earlier product reference. It has not been demonstrated in the intended device. Priority remains open.
