# CLOSED · A finite two-program comparison under correlated electronics noise

## Record check

[793](../phase-793-sequential-scales/FINAL-MEMO.md) fits the shot count without a useful numerical risk bound. Here replace its general-purpose design by two fixed programs and estimate only their signed responses. Use [781](../phase-781-loss-during-control/FINAL-MEMO.md) LDC1–2 and [780](../phase-780-before-attenuation/FINAL-MEMO.md) BAT3. [634](../phase-634-finite-risk-gap/FINAL-MEMO.md) concerns another source class. [Search limits](bibliography/README.md), [exact certificate](checks/finite.py), [receipt](experiments/finite.txt). The tolerance box and allocations were chosen during analysis. An initial global projection factor four gave .660709 at the first allocation with a common angular allowance. The final check uses a sign-sensitive bound and allows separate phase errors. Five analytic allocations were compared without data. No observations or novelty claim.

## FSR1 · CONDITIONAL · Device and resource envelope

Use the BAT3 continuum of source settings on the unit circle, chord Lipschitz constant 2π, access to any pair including identical settings, four electrons in eight modes per attempt. For a unit-valued estimate the loss is integrated squared chord distance minimized over one global phase. Risk is its expectation, worst over fields and arbitrary common phase offsets per fresh pair. It is at most two by optimizing the global phase. A common offset multiplies both logical one amplitudes equally, leaving the relative phase Δ unchanged. No absolute phase is estimated.

Use 100000 independent clocked attempts, including training, hence 400000 incident electrons. Fixed exposure T, independent equal Markov removal of each electron with unknown stationary η=exp(−γT) in [.032,.036]. After exposure a stationary random subset of slots is reset to independent mixed rail bits. Independently a stationary false mask fills vacant selected slots with independent mixed bits. Within each subset law allow arbitrary correlations, with each false-fill marginal ≤.002. These draws are independent across attempts and independent of loss, input and program. No true hits are erased after exposure. No tag distinguishes false hits.

Program A retains the first slot of each packet for exchange. Program B interchanges the two slot roles within each packet. In either program the two retained slots are called read slots. Each contains a dual rail. For at least one unknown program the average of the two read slots' reset probabilities is ≤.10. The other program may be arbitrarily depolarized. This is an externally specified operating envelope, not a confidence statement learned from the trials.

Use LDC2's two simultaneous controlled flips followed by one exchange, with trapezoid peak Ω=70/T per term and ramp time 1/(4Ω). Both stages finish before T, with subsequent loss included. Peak total angular norm ≤2Ω and total slope ≤8Ω². Because γT<3.5 the ratio Ω/γ exceeds 20. Permit a phase error of at most .02 radians in each exchange setting, fixed per setting or specified independently of draws. Assume correct pulse areas and modes, with all other phases as in LDC1. The protocol prices neither preparation of those modes nor independent verification of this box.

## FSR2 · PROVED · Gain and variance reduction within the envelope

Sum the two LDC1 signed votes, counting zero when absent. Do not divide by the reported count. Write S for the sum. Each true read slot individually contributes unconditional mean η B² J cos(Δ+φ)/2 before reset, by LDC1 with programmed phase including its error. False hits have mean zero. If the average marginal reset probability is e, the signed mean is therefore

    E S = g cos(Δ+φ),      g=η B² J (1−e).

No independence between the two reset indicators is needed. The LDC2 lower bounds at speed 20 give a lower bound G on the good program's mean at equal settings and commanded phase zero. Explicitly multiply .032 by the squared lower B, lower J, .90 and 1−.02²/2. Then G>.023356. Each program has 0≤g≤.036.

Each slot reports with probability ≤h+d for h=.036 and d=.002. Both report with probability ≤h²+2hd+d by splitting into two true hits, one true hit and two false hits. The last term uses only the marginal bound. Thus

    E S² ≤ V=2(h+d)+2(h²+2hd+d)=.08288.

In particular common bursts are included. A polarised false signal or a reset probability depending on preparation could bias this statistic and is excluded.

## FSR3 · PROVED · Finite selection and reconstruction

Spend m=10000 equal-endpoint pilots at commanded phase zero on each program. Select the larger empirical mean with a fixed tie rule. At k=8 equally spaced bin centers compare each center to setting zero, taking n=5000 attempts at each of phases 0 and −π/2. Form the vector of the two sample means, project onto the unit circle with an arbitrary unit tie rule, and use it throughout the bin. This consumes exactly 2m+2kn=100000 attempts. Pilot settings estimate the relevant response directly. No independent mask, clock or gain fit is used.

For gain g>0 divide the vector by g for analysis only. Relative to the true unit center vector, its mean has Euclidean bias ≤b=.02√2 and expected squared error ≤2V/(ng²)+b². If its dot product with the target is positive, unit projection costs at most twice squared error. Indeed for angle α with positive cosine, squared distance before projection is ≥sin² α and after projection it is 2(1−cos α)≤2 sin² α. Otherwise charge four. The probability of a nonpositive dot product is bounded by

    L(g)=exp(−n z²/[2(V+z)]),   z=g(1−b).

For this inequality sum the two independent centered quadrature samples weighted by the true vector coordinates. Total variance ≤nV and each centered weighted summand has absolute value ≤2+.036<3. The mean gap before scaling is ≥nz. Apply the one-sided Bernstein argument of SFR2 in [776](../phase-776-shared-phase-record/FINAL-MEMO.md). The same proof uses deterministic bounded phase errors without identical means.

The root integrated bin approximation error is at most √(40/(12k²)) by the Lipschitz bound. Triangle inequality in the joint space of settings and samples, followed by the diameter bound for the quotient, gives the decreasing upper envelope

    R(g)=min(2, [√(2(2V/(ng²)+b²)+4L(g)) + √(40/(12k²))]²).

Use R(0)=2. If both gains exceed G this suffices at G. Otherwise the worse program has gain g≤G. Its pilot expectation is ≤g while a good program has pilot expectation ≥G. Bernstein on the difference of the two independent sums gives a probability of selecting the worse program at most

    P(g)=exp(−m(G−g)²/[2(2V+G−g)]).

Again individual centered summands are bounded by three. Fresh reconstruction trials give risk ≤R(G)+P(g)(R(g)−R(G)). Partition [0,G] into 100 equal intervals. On each take the upper endpoint in P and the lower endpoint in R. Both factors are then bounded above. The certificate rounds square roots outward and upper-bounds each negative exponential by the reciprocal positive Taylor sum through degree 23. Its rounded value at G is also an upper bound in the convex interpolation because 0≤P≤1. This gives worst expected loss below .397362 including selection. The check is deterministic and requires no synthetic data.

## FSR4 · PROVED · Passive comparison and boundary

Grant the passive class all 100000 attempts for arbitrary adaptive classical pairs, arbitrary passive particle-number-preserving one-particle mixers inside the exposure and unrestricted downstream processing, even with known rates and no electronics corruption. No measurement or protected memory coupling occurs before loss ends. Uniform loss commutes with passive mixing by BAT1. Average independently uniform offsets, a valid lower bound for the worst offsets. On each attempt the shifted phase is confined to a component of weight η⁴/2 by LPM2 in [779](../phase-779-local-pair-minimax/FINAL-MEMO.md). Give the receiver the mixture label. With probability ≥1−100000(.036)⁴/2 no informative component arrives, leaving a common record even under adaptive pair choices. The three orthogonal fields exp(2πijt), j=−1,0,1 belong to the admitted class. On that record their equal-prior expected quotient loss is at least 2−2/√3 by BAT3. Multiplication gives a passive minimax lower bound above .774036.

Hence the guaranteed absolute gap exceeds .376674 in squared chord risk. This compares minimax risks, not success probabilities or a pointwise gain for every field. It excludes a passive explanation within this matched loss model even if all downstream nonlinearity is allowed. The interaction resource before attenuation ends is essential. A receiver with protected early capture, a different encoding, or arbitrary active signal-plane processing is outside the converse. A physical unit for T, realistic rates, temperature, slew implementation, model validation and the full Grand Goal benchmarks remain open.

Next test whether a missed early-capture channel or other nonuniform loss invalidates the passive benchmark at realistic coupling strengths.
