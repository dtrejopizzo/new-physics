# CLOSED · Causal gain and direct tag supply

## Record check

[481-1](../phase-481-lossy-balanced/FINAL-MEMO.md) reopens with an auxiliary emission channel. [Search](bibliography/). Priority OPEN. Target release .9, delay and efficiencies are design choices. An initial gain estimate of 95 omitted the terminal survival denominator. The corrected ceiling is 300. Rounding the zero-witness exponential up to exp(13) initially gave an inconclusive .100324 at .90 readout. The final enclosure retains its fractional exponent.

## CTS1 · PROVED · A causal gain for the scalar continuum model

Assume the [HTC1](../phase-466-hidden-thermal-cost/FINAL-MEMO.md) physical drive β is a repeatable classical waveform, available internally for multiplication and square-law integration on the calibration branch. The observer gets only the time of a registered emission or a failure flag. No input to this branch is an unknown quantum state to be cloned. Use a separate empty chiral continuum and one occupied capture level per attempt. During calibration switch off the thermal reader path. Assume matched scalar local dynamics without parasitic scattering, with time units of one aperture. These extra resources are essential.

Write b=.0001, F(t)=∫₀ᵗ g² and D=1−b+bF. Then D′=β²D, so a causal internal variable is

    F(t)=(1−b)(exp(∫₀ᵗ β²)−1)/b.

Extend by zero before the aperture. For auxiliary target B=.9 use

    G(u)=√(B(1−b+bu)/(b(1−Bu))),     γ(t)=β(t)G(F(t−τ)).

The memory survival probability S obeys S′=−γ² S with S(0)=1 by the scalar propagator, and the one emitted electron has subdensity γ²S. At τ=0 the rate is B g²/(1−BF), so S=1−BF and the subdensity is exactly B g². Conversely any rate giving this subdensity must equal it divided by 1−BF almost everywhere by conservation. This construction requires neither the start nor a previously estimated normalized profile.

A constant amplitude multiplier c cannot give this exact shape at positive release. The subdensity divided by g² would be c²b(1−b)^(c²)/D^(1+c²), strictly decreasing in F for c≠0. Under g² the cumulative F is uniform, excluding an almost everywhere constant ratio. This does not exclude estimation using biased tags.

## CTS2 · PROVED · Delayed gain, resources and observation law

Allow a fixed 0≤τ≤.000020 for the integrated variable, with the direct β path synchronized. This is not a bandwidth bound on the entire apparatus. Since g²≤A²<17 and the logarithmic derivative of G² is b/(1−b+bu)+B/(1−Bu)<10, the delayed rate is between .996 and one times the ideal rate, using exp(−x)≥1−x. The ideal integrated rate is log 10<2.31. The delayed survival is between ideal survival and 1.01 times ideal survival by exp(.004·2.31)≤1/(1−.004·2.31). Consequently emission probability P is in [.899,.9], and conditional density q obeys

    .996 g² ≤ q ≤ 1.013 g².

This follows by dividing the subdensity bounds by P, including common zeros. Independent .90 time-counter efficiency gives tag probability at least .8091. With a fixed waveform and delay, unclipped time translations simply translate the output because the integrator starts at zero. Use independent preparations and loss flags, with calibration translations and tag errors totaling at most 15 ticks as in [BCD1](../phase-480-bounded-clock-drift/FINAL-MEMO.md). The 20-tick gain delay changes the density and does not shift the input path. Retained latent coordinates have law q. A fixed reproducible response is needed here.

The amplitude multiplier is ≤300, |γ|≤√(B/(1−B)) A<13, and |γ′|<47000 almost everywhere. Indeed |β′|≤√(b/(1−b))(15000+A³b/(2(1−b))) by differentiation, while the delayed logarithmic gain derivative in time is bounded by 5·17. These bounds concern normalized time. The auxiliary integrated action is between .996 log 10 and log 10 per calibration attempt, compared to −log(1−b) for the weak writer. For 20400 attempts this is at most 47124 action units. Budget one occupied preparation and one reset opportunity per attempt, including erasure of integrator state, with residual writer occupation probability ≤.101 before reset. Unregistered emitted electrons must leave the apparatus. No time or dissipation law for reset is assumed. This is an action and trial count, not an energy or throughput estimate.

## CTS3 · PROVED · Propagating bias through adaptive alignment

Keep [LBC1–2](../phase-481-lossy-balanced/FINAL-MEMO.md) and the original weak thermal writer for the 39800+39800 monitored shots. The 20400 calibration attempts suffice except for shortage probability below 14 parts per billion by binomial domination. Conditioning on retained flags leaves the first 16000 latent samples independent from q. Reuse BCD's 19-hit rule and continuous selection with these changes to its proof.

* For the range argument use q mass tolerance .996·.00055. Its lower density bound implies the original g² tolerance on the expanded interval. Hence the original exterior bound and deterministic witness geometry still hold.
* For the four possible zero witnesses inflate the latent mean ceiling to μ=6.6·1.013. The 19-hit upper tail uses exp(19−μ)≤2.72^12/(μ−6) by bounding the remaining exponential by its geometric series.
* For true-start rejection and timing failure multiply the nominal density floor .96 by .996. The subsequent overlap, estimation and sign bounds depend on g and the selected safe interval only.

The [check](checks/supply.py) uses rational inequalities and the previously enclosed sign tails. The [receipt](experiments/supply.txt) lists unsafe selection, rejection at truth, timing miss and combined risk in outward millionths for .90, .91 and .92 balanced detector efficiencies. At .90, combined probability of abstention, reference timing error above .000230 or J error above .04 is below .098331 on the BCD3 translated family. On the full shape class the probability of returning an erroneous J is below .096140 by unsafe selection plus sign risk. All 100000 attempts are counted. Opposite nominal relative signs remain indistinguishable from calibration timestamps and flags alone since β², γ² and S coincide.

## OPEN · Information boundary

A readable signed drive log would give g=β√(D/b) directly and remove the statistical problem. Even an exact readable integrator trace supplies F and hence intensity almost everywhere. The result concerns a private transducer reporting only direct counts, not an advantage against a controller with such logs. It does not transfer to an inaccessible quantum waveform. Can a fixed linear passive network driven by the same scalar coupling generate useful tags without a classical integrator or drive readout? Empty channel preparation, physical peak gain, reset, finite detector resolution and leakage of classical information require independent validation.
