# CLOSED · Cumulative observability with uncertain response

## Record check

[345-1](../phase-345-source-energy/FINAL-MEMO.md) reopens with calibration intervals and memory. [Search](bibliography/). Priority OPEN. We replaced Gaussian tap noise by an explicit bounded symmetric class. The numerical envelope and tilt were tuned for the [MLG2](../phase-344-matched-leakage/FINAL-MEMO.md) benchmark. No hardware measurements. The continuum stress test follows the energy comparison.

## MEMG1 · PROVED · Whole-run gain suffices

Keep SEN1 conditional on the full past, with fresh settings, input x_i, divergence charge e_i=||x_i||²/2, and tap V_i=b_i+η_i. Here b_i is a real causal response determined by past and present input before innovation η_i. Conditional on that information and current setting, the innovation is independent of the current simulator output, local response coins, processor and audit. Its conditional law may change with history. Require symmetry around zero,

    v=.0099 ≤ E η_i² ≤ V=.0101,     η_i² ≤ R=.03.

Letters V without index denote the variance ceiling. Assume on every path the unobserved responses satisfy

    Σ b_i² ≥ L² Σ ||x_i||²,      L=.99.

There is no instantaneous lower gain condition. Use the MLG2 raw test with an extra requirement Σ V_i²/2 ≤ n C, C=.01043, n=50000. Missing tap readings preclude rejection.

Set a=.0633, d=a(1−aR), c=av(1−aR/4)/2. Suppressing conditioning, symmetry gives

    E exp(−a(b+η)²/2)
      = exp(−ab²/2) E[exp(−aη²/2) cosh(abη)]
      ≤ exp(−db²/2−c).

Indeed cosh u ≤ exp(u²/2) by comparing series, and exp(−y)≤1−y+y²/2 for y≥0 by two integrations. Apply the latter with y=aη²/2 and use η⁴≤Rη² and 1−c≤exp(−c).

Multiply the SEN1 factor at each step by exp(−a V_i²/2+d b_i²/2+c). Its conditional mean remains at most one by the stated independence. The product equals the original MLG2 capital times

    exp[n(λk+c)−a Σ V_i²/2 + d Σ b_i²/2 − λ Σ e_i].

The [check](checks/memory.py) proves dL²≥λ and λk+c≥aC. Thus on paths passing the monitor the exponent is nonnegative, even if some individual increments are negative. Markov on the uncapped extension gives size ≤10⁻⁹ without conditioning on the monitor. No response inversion or knowledge of the actual coefficients is needed by the test.

## MEMG2 · PROVED · A calibration envelope with memory

For a scalar input and zero prehistory take b_i=g_i x_i+f_i x_(i−1)+h_i x_(i−2) with |g_i−1|≤.005, |f_i|≤.003 and |h_i|≤.002. The coefficients may vary adaptively before each innovation. Truncated shifts are contractions in the sequence norm, so ||b−x||≤.01||x|| pathwise by triangle inequality. Both MEMG1 and ||b||≤U||x|| with U=1.01 follow. This includes delayed echoes of either sign and spill beyond the final sample. A pure delay with no tail observation fails the lower gain test on a last-shot impulse. The intervals are calibration requirements, not estimates inferred from the scored trial stream.

## MEMG3 · CONDITIONAL · Power with bounded non-Gaussian tap noise

Assume the independent honest MLG2 alternative, the above upper gain and Σ e_i≤250. For j≥1, E η^(2j)≤V R^(j−1)≤V^j (2j−1)!! because R≤3V and the remaining j−1 odd factors are at least three. Symmetry and boundedness give E exp(tη)≤exp(Vt²/2) by the series. Introducing an independent standard normal G only as an integration variable, average exp(G(b+η)) first in η then in G to get

    E exp((b+η)²/2) ≤ (1−V)^(−1/2) exp(b²/[2(1−V)]).

Division by this predictable upper bound and conditional iteration allow adaptive responses. Hence overflow is at most exp(−nC−n log(1−V)/2+250U²/(1−V)). The [receipt](experiments/memory.txt) uses −log(1−V)≤V+V²/[2(1−V)] and a positive exponential series. The probability is below 1/22000, giving power above .626387 by union bound. The cap is 521.5 in normalized squared-amplitude units, with 50000 additional tap samples and the original 3350 local-read cap. This result allows memory in the response, not arbitrary predictable bias in the innovation.

## MEMG4 · NO-GO · Almost invisible continuum modes

Consider a separate continuum stress test. On a real separable infinite-dimensional aperture space let the leakage receiver observe a unit-mode projection plus standard Gaussian noise and the tap observe a fixed finite set of bounded linear projections plus independent noise. If the receiver may choose a unit direction orthogonal to every tap representer, there is no useful uniform test against this class without another input constraint. The tap sees exactly its zero-input law. Indeed use one of twelve amplitudes 0,20,…,220 along that direction to encode the setting. Nearest-level decoding errs with probability at most 2 exp(−50) by applying the normal moment bound to both tails at ten. From the decoded setting and shared independent uniform randomness both sites can implement the assigned signs of any desired conditional word law. This is a local table indexed by the common noisy output. On correct decoding couple to the honest word and use identical subsequent randomness. The [check](checks/memory.py) bounds the chance of any error in 50000 trials by 10⁻¹⁵. Size α over this class thus implies power ≤α+10⁻¹⁵ at the honest zero-input law.

Even exact blindness is unnecessary. Take a scalar tap with response b_i=⟨m,x_i⟩ and a sequence of admissible receiver directions u_j with |⟨m,u_j⟩|→0. For example any orthonormal sequence has this property since its squared coefficients sum to at most ||m||² by orthogonal projection. Use independent uniform tap noise on [−√.03,√.03], which meets the moment conditions. Translating that interval by b changes its law in TV by at most |b|/(2√.03) by overlap length. Coupling taps adds at most n·220 |⟨m,u_j⟩|/(2√.03) to the error. Taking j to infinity gives the same power ceiling for tests uniform over those receiver choices. Allowing arbitrarily large finite level spacing before taking the direction limit reduces the ceiling to α. This construction violates the gain condition and does not apply to a known monitored signal span. No electronic bandwidth or input-energy bound was imposed on the adversary.

## OPEN

Can a priced finite-bandwidth receiver and a calibrated tap bank give a uniform residual leakage bound on a continuum of input waveforms without assuming an exact finite signal span?
