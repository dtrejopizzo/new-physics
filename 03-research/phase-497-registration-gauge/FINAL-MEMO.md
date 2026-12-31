# CLOSED · Registration error and phase ambiguity

## Record check

[496-1](../phase-496-paired-time-bins/FINAL-MEMO.md) reopens for clock errors. [Search](bibliography/). Priority OPEN. The two error placements, numerical tolerances and clock moment construction were selected after design. This is the two-setting experiment of PTB1, with d in [.03,.0301] and both port times recorded. Direct and zero-delay time coordinates remain aligned. The complete delayed output must be collected without clipping.

## REG1 · PROVED · A residual registration bound

Write q for the shared unit phase multiplier, with chord variation at most V on the enlarged time domain. In the delayed channel first allow the electronics to sample q(x+τ) rather than q(x), |τ|≤ε, with the signal and timestamp unchanged. Alternatively allow all delayed timestamps to be shifted with the physical waveform and multiplier together in reported coordinates. Conditional on any independent clock correction this second case replaces both q(x) and its positive weight a(x) by translates. In either case take ε≤.0001. The PTB1 successful localization interval still lies within both plateau interiors under either shift: the minimum original clearance to a plateau edge is at least .0002. The same amplitude bounds therefore apply to the possibly translated weights.

Use T, K, W, m and c of [PTB2](../phase-496-paired-time-bins/FINAL-MEMO.md). Compare the mean to an auxiliary aligned expression with the same weights. Since

    ∫_I |q(x+τ)−q(x)| dx ≤ V |τ|,

the mean changes by at most E=289Vε/W. Indeed the integrand is bounded almost everywhere by the variation measure of the intervening segment. Integrating each contribution over its possible starting points costs at most |τ|. The bin integral in the opposite variable contributes at most 17h. Hence for R+iJ=exp(−iφ)ET and P the positive mean with the phase profile removed,

    R ≥ P−289V/K−E,      |J| ≤ 90V/K+E,
    E|T−ET|² ≤ 68c(R+289V/K+E)/(mW) + 68²K/(m²W²).

As before P≥10.5². The [check](checks/skew.py) and [receipt](experiments/skew.txt) report ticks (one millionth of an aperture) and upper failure millionths at N=100000, K=1024, V=10, phase radius .18 including localization. At 35 ticks the bound is below .093615 and includes the CPR3 cost rule to .04 on success. At 40 ticks the estimate .102147 does not certify .1. This is not a necessary cutoff. These numbers presume the residual tolerance is given, with no clock estimation charged yet.

## REG2 · PROVED · An irreducible ambiguity for a displaced phase input

Consider only the first placement. Set y=0 and choose the nominal envelope. On [0,.06] let q(x)=exp(−iκx), extending constantly on either side, κ=min(V/.06,1/ε) for ε>0. This has chord variation at most V. Every delayed interference term lies in [d,.06] and is crossing-only because d≥.03. Compare (τ,φ)=(0,0) with (−ε,−κε). The delayed product exp(iφ)q(x+τ) agrees exactly throughout that overlap. Outside it there is no delayed interference. Reference intensities, reference phases, direct tags, failure flags and all other physical amplitudes agree in law, since only the relative phase of the two lobes changes and the preparations are prescribed by PTB1. This holds for arbitrary quadrature schedules in the specified two settings. In particular no number of time tags can distinguish the two cases. Worst error probability is at least half for circular radius below κε/2. For V=10 and 35 ticks this guaranteed ambiguity radius is about .00292 radians, much smaller than the sufficient .18 radius.

At fixed V>0 the minimax radius at any fixed failure level below 1/4 therefore has order

    N^(−1/2) + min(1,Vε/W).

The two-point phase bound of CPR2 supplies the first lower term, and the maximum of the two bounds dominates half their sum up to fixed constants. For the upper bound take K of order √N in REG1 and use Markov as in PTB3 whenever the two perturbation terms are small. Outside that range the trivial radius π is a constant multiple of the displayed expression. In particular residual phase-input error must scale as O(N^(−1/2)) to keep root-N precision in this fixed-variation model. This converse does not cover a third independent pilot that measures the internal phase path.

## REG3 · PROVED · Whole timestamps can be registered from counts

Now assume only a fixed clock shift τ added to each delayed output time. It does not alter physical interference. During separate pilot attempts use the same preparations and fair π flip as PTB1 and ignore port identity. Require efficiencies constant in time and fixed common gain, fresh trials and unconstrained time recording. The sign flip cancels the interference in the registered marginal even with unequal detector efficiencies. The released intensity is the same for conjugate preparations. Conditional on a detection, time in the zero-delay branch has law X with the normalized emission density. The delayed time has law

    Y = X′ + d B + τ,

where X′ is an independent copy and B an independent fair bit, as follows from averaging the two arm intensities. The tag probability in each branch is at least .8·8/9>.7. Consequently d=2√(Var Y−Var X) and τ=E Y−E X−d/2. The positive delay range removes sign ambiguity. This estimates even an unknown physical delay without knowing the envelope or its location.

Spend n fresh attempts per setting and keep the first n/2 successes in each (even n). The chance either count falls short is ≤2 exp(−.08n) by the bounded Bernoulli mean inequality. Both time laws have support of diameter at most D=.091, regardless of τ. For each sample bound the empirical mean error by u and the empirical centered second moment about its true mean by Du in absolute error. Each of the four failures costs ≤2 exp(−nu²/D²) by the bounded mean inequality. These inequalities follow by the tilted variance argument of RDW3 rescaled to the respective range lengths D and D². Use sample variance with divisor n/2. Its error is at most Du+u². For u≤D/2 the variance difference error is at most 3Du. Clip the difference into [.03²/4,.0301²/4] before taking twice its square root. Rationalizing the square roots gives delay error ≤12Du/.06 and clock error ≤2u+6Du/.06.

Thus a fixed fraction of the total attempts gives root-N clock error at fixed confidence. Subtract the estimated shift on independent subsequent shots and apply REG1 conditionally. This proves the sharp root-N phase order including pilots by the same CPR2 lower bound. Unlike REG2 there is no asymptotic floor. A deliberately conservative finite check uses n=10^10 per pilot setting, u=.000003, giving clock error below 35 ticks with pilot failure below .001 (nu²/D²>10 and exp(10)>10000). This adds twenty billion pilot attempts before the 100000 readout attempts. It neither meets the hardware budget nor proves that many pilots necessary. The moment argument is insensitive to the rapidly rising edges and may waste substantial timing information.

## OPEN

Can edge counts or a registration-invariant comparison avoid the separate pilot cost at 100000 total attempts? The distinction above is between a phase-path shift and whole-timestamp translation, not a general jitter model.
