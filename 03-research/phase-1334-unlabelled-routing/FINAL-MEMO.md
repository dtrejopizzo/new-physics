# CLOSED · Excitation-blind checks on separate copies

## Record check

[Coverage](bibliography/). SA1333B charged the probability of an assignment error for two named excitation groups. We infer a suitable assignment separately for each product component. It need not be read out or fixed across the mixture. DERIVED, priority OPEN. Parameters selected during analysis.

## UR1334A · PROVED · Two observable audit probabilities

Keep SA1333A's preparation and the sector with one electron in each excitation group. Drift until time 14 and run the unit rotation and pointer slots on [14,16]. Use plateaus [−178,−62] and [62,178] and smooth envelopes zero beyond their one-unit enlargements. Pulse budgets are unchanged. At time 14 choose a private route after the state is committed.

* Position audit (probability .49). Draw a time using SA1333B's translated density b/B, drift freely and fail unless exactly one electron is in each plateau. Denote the failure probability by δ.
* Momentum audit (probability .21). Fail if either absolute longitudinal momentum exceeds 6. Denote the probability by q. This is a spectral measurement of kinetic motion, independent of the internal excitation label.
* Science (probability .30). Use fresh fair settings and the same two nonselective analyzers, reporting both signs.

The first two tests use different trials. Both events are symmetric in the particle coordinates. No assignment or simultaneous sharp position and momentum measurement is required. Audits are ideal trusted measurements in this model.

For one product component suppose δ≤.01 and q≤.0025. At some time in the sampled interval the chance of one per plateau is at least .99 by continuity and averaging. If the first particle's plateau probabilities are a,b and the second's c,d, then ad+bc≤max(a,b). Thus the first particle has a preferred plateau with probability ≥.99 at that time. Relabel it left for the proof, reflecting the coordinate as needed.

Let f be one on the right plateau, zero on the left and linear across the gap, extended constantly. On the normalized first-particle state projected to |p|≤6, its free expectation changes over the entire interval by at most 24/124. Indeed the derivative has magnitude at most 2‖f'‖∞‖pψ‖ by the kinetic form commutator, valid for a Lipschitz multiplier by smoothing. This applies on a purification with spectator lane factors. Projection discards at most q and changes the expectation of the effect f by at most √q at each time by pure-state trace distance. Hence throughout the interval

b ≤ .01+24/124+2√q < 1/3.

At each time the wrong but unflagged assignment has probability bc. The failure probability δ_t includes the second particle left and the first not right, of probability c(1−b) by independence. Thus bc≤δ_t/2. The failure of the fixed preferred assignment is at most 3δ_t/2, including both unoccupied-zone and swapped events. Integrating proves the assigned-error estimate required in SA1333B.

## UR1334B · PROVED · Conditional score bound

For the uniformly assigned reference on a product state, the two pairs of Bloch axes are orthogonal on each side. The vectors of local mean responses have Euclidean norms at most one, also for mixed lane marginals. The CHSH sign matrix has operator norm √2, so the win probability is at most 1/2+√2/8<.68 for either orientation. This sharper bound uses trusted quantum axes. Classical unrestricted local responses only give .75.

Applying SA1333B to the assignment from A gives win probability ≤.68+296δ for the good components. For all components,

Pr(win | science) ≤ .68+296δ+128q,

since if either threshold fails the right side reaches at least one. All three probabilities are linear in the prior state, so this holds for convex mixtures and their trace-norm closure. Thus the proof needs neither a common preferred orientation nor independent rounds.

## UR1334C · PROVED · Finite run

Require zero audit failures, at least 26000 science trials and win fraction ≥.82. Against histories with separable conditional inputs, multiply by zero on audit failure, one on audit pass and exp(t win)/(1+.68(exp(t)−1)) on science, with t=.0054. The conditional expectation of the multiplier is at most

1−.49δ−.21q+.30(296δ+128q)(exp(t)−1) ≤ 1.

This uses private independent routing and trusted dynamics. At acceptance the product exceeds exp(26000[.82t−.68t/(1−t)]), so false acceptance is below 10⁻⁸. SR1332D's fixed-sector convex quasifree exclusion applies. This is a joint all-trial test, not inference conditioned on successful audits.

For the independent SA1333 Gaussian source, the ideal centers are ±8t and position variance ≤6+256/6. The minimum plateau margin is 50. Thus the position failure probability is at most 4 exp(−25) in the uniform comparison. Momentum variance is 1/24 with means ±4, so the other failure probability is at most 4 exp(−48). Both square roots are below 10⁻⁵. The preparation vector error is below 10⁻⁷ as before. Each actual failure probability is at most (10⁻⁵+10⁻⁷)². The science TV bound is 10⁻⁷+3π·10⁻⁵<.000095, using the known assignment in the uniform source comparison. At zero phase the win mean exceeds .85.

For 96000 trials the chance of fewer than 26000 science slots is below 10⁻³⁰ by the independent bounded-variable tail, since their expected number is 28800. The chance of win fraction below .82 on a sufficient fixed schedule at zero phase is below 10⁻¹⁹. Adding audit failure probabilities gives total rejection below 10⁻⁵. At any phase SR1332C's estimator has squared chord risk below .00062 conditional on any sufficient schedule, before win selection. The [check](checks/local.py) verifies constants.

## UR1334D · NO-GO · A single snapshot does not fix orientation

With the same plateaus, take at time 14 independent real-envelope Gaussians of position variance one centered at −120,+120 with mean momenta +60,−60 respectively. At time 16 their centers exchange and variances become five. At both endpoints the unlabelled position pass probability exceeds .99 by the Gaussian tail at margin 58. Either fixed assignment fails with probability above .99 at one endpoint. This refutes assignment from endpoint success alone. It does not establish necessity of the momentum audit for every possible time sampling law.

## OPEN

Price finite-resolution destructive position and momentum counters including false alarms. The source still needs the selective internal coupling and the sector promise. Measurement time here excludes implementation of the ideal audit instruments. No spacelike separation or device validation is claimed.
