# How much calibration determines simultaneous reconstruction?

**CLOSED** · 12 December 2026 · Program OPEN

## Record check

The [question](README.md) and [design](DESIGN.md) require an all-register statement, adversarial equal-law pairs, a stability test, phase accounting and a physical discriminator. [Routes 010-1 through 010-17](../../05-meta-and-planning/ROUTES-INDEX.md) record the successful and failed proposals. Read the [priority screen](bibliography/) before using the results. No priority promotion or release follows.

## Decision

**PROVED PA4–PA7.** In the complete occupation record of a passive network with fixed independent gauge-invariant quasifree background, let A, W and C be the probability generating polynomials for empty signal, maximally mixed one-particle signal and two occupied rails. The central Fisher rank equals the [minimum number of real polynomial squares](BASE-RANK.md) in $W^2-AC$. A zero polynomial needs no squares. Rank three is exactly injectivity of the probability law on the entire rail qubit. At ranks zero through two the base data fix even the full word response Gram. The positive distance from two squares gives a lower bound on the weakest sensitivity. The hypothesis that three such laws might hide complete loss of a direction fails in this class.

**PROVED OC1–OC5, PA1–PA2.** At three or more counters the exact value of a positive weakest eigenvalue requires [two additional independent known preparations](PROBE-COUNT.md) for deterministic worst-case prediction. One and two counters need none beyond the base laws. A [single random axis](RANDOM-AXIS.md) suffices almost surely for every fixed receiver. One fixed orientation can fail even when chosen after the base records. Actual orientation of the least eigenspace can require three inputs for any counter count. One specified nonzero axis suffices to predict its two antipodes.

**NUMERICAL PA3, OC11.** An [eight-mode pair](SEPARATION.md) with identical three base laws and identical x-probe law separates the weakest per-incident information near 0.07282644 and 0.05713758. [Rational replay](experiments/recover.txt) checks the Gram independently using two probes. The gap is not a claimed global maximum. Equal unitary mode counts supply the abstract resource comparison. No common circuit bandwidth was derived.

**PROVED OC7–OC10.** The [sharp exponent](STABILITY.md) for two-direction calibration under absolute probability errors is one half at fixed $m\ge2$ when rare words are allowed. With a third independent input there is a linear matrix bound. Stable orientation requires a gap. A finite phase reference with nonzero calibrated visibility suffices in the untagged converter model. Neither exact rank nor uniform conditioning follows automatically from a small finite data set.

**CONDITIONAL OC12–OC14a.** A [two-level reference test](ELECTRON-TEST.md) predicts 739/4096 versus 559/4096 on a preassigned joint click, with independent error and reset requirements. Separating two predicted networks takes fewer shots in the proposed designs than certifying arbitrary nearby passive models. A three-port marginal Gram gives a simpler one-sided bound. No data have been collected.

**NO-GO OC16.** The [modular transfer](TRANSFER.md) preserves the basic effect-law predictions from the earlier energy–time and position–momentum tasks. A larger compatible spatial class with unresolved bins and a hidden label channel defeats both the rank and the two-probe spectrum reductions. The common object is a calibrated response under specified physical operations. A scalar determined only by compatibility cannot predict these outcomes.

## Remaining dependency

**OPEN.** Does a finite detection aperture select a rotor energy observable, and which boundary, loss and scaling assumptions give a controlled limit on the line? The information reductions above concern an already specified record. They supply no derivation of a time operator, physical boundary identification or joint sharp measurement. Resolve that missing step for a declared finite-time measurement before combining the preparation, detector and reference results. Independent priority review and experimental validation remain open. Neither earlier manuscript has been changed.
