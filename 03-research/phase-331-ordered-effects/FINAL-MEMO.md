# CLOSED · Binary order, coherent gate error and a sharp leakage penalty

## Record check

[330-1](../phase-330-blind-parity/FINAL-MEMO.md) reopens for setting leakage and non-diagonal score effects. [FST3](../phase-202-finite-slew-test/FINAL-MEMO.md) used relative exponential moments for a different score. [Search](bibliography/). Priority OPEN. The decision threshold was adjusted from .530 to .528 to balance analytic bounds before any observations. No experimental records were used.

## OET1 · PROVED · Exact local leakage ceiling

Use BPT1's private uniform x,y,s,t, one selected occupation per side, reported sign R and score T. Given past history and classical device parameters, for every input pair a,b require that the conditional distribution of R at every setting quadruple be within total variation ε≤1/2 of a single reference distribution for that pair. Settings remain independent of the source. This is a bound on conditional output laws, not the probability that a wire reveals a setting.

Write w for the reference sign means. Actual means are in [−1,1] and within 2ε of w. Clip w into [−1+2ε,1−2ε]. Every actual mean remains within 2ε of this clipped table by interval inclusion. Applying BPT2 to the scaled table gives a local upper bound (1−2ε)/2+2ε=.5+ε. For the trusted convex Gaussian null replace .5 by 1/(2√2) before scaling. At ε=.5 use the zero clipped table directly. As in BPT2 the conditional nulls allow classical memory, with trusted projections and no additional quantum side information for the Gaussian model.

The local bound is attained. Send a=(1+s)/2, b=(1+t)/2 and write P=(2a−1)(2b−1). Use reference mean (1−2ε)P and actual mean [(1−2ε)+2ε(−1)^(xy)]P. This is feasible and yields the asserted average. The Gaussian upper bound is not claimed sharp.

## OET2 · PROVED · Binary event order with classical feedback

Consider disjoint quantum registers in any joint state, including correlated even CAR registers with local even operations. On slot i let the binary success effect conditional on any prior classical history be Eᵢ(history)≥Dᵢ in positive operator order, with fixed local effects 0≤Dᵢ≤I. Operations never act on future registers and carry forward only classical history. Independent fresh settings are averaged into each effect. For any increasing event of the success string its probability dominates that of applying the product measurement with effects Dᵢ to the same joint state.

Indeed induct backwards on remaining slots. At each fixed prefix, replace each future event effect by its product-measurement lower bound, also when the prior history refines the binary outcomes. This replacement preserves order by positivity of each present local effect tensored with the future difference. The two future bounds F₁,F₀ satisfy F₁≥F₀ by inclusion of the events in a common measurement. The last replacement adds a nonnegative difference (Eᵢ−Dᵢ)⊗(F₁−F₀). The empty suffix starts induction. No simultaneous diagonalization of actual effects or independence of the initial registers is needed. This statement does not cover a persistent quantum controller acting between slots.

## OET3 · PROVED · A diagonal lower score at imperfect phase

Use the SST1 gate circuit with charge phase π+δ and |δ|≤α=.2. In the B singles basis (u,v), the controlled operation for A=1 is the matrix with diagonal a=(1−exp(iδ))/2 and off-diagonal b=1−a. With A initialized in the plus state the overlap rows with Φ+ and the antisymmetric Bell vector are (2−a,a)/2 and (−a,a)/2. Their squared-form difference is

    [[1−Re a, a/2], [conj(a)/2, 0]].

It vanishes outside singles after extension by zero. Since Re a=|a|²≤α²/4, completing a square bounds the matrix below by diag(1−α²/4−α²/(16β),−β) for any β>0.

Take β=.2, equal analyzer transmission e=.99 and a pre-leakage reference parity coefficient γ≥.92. The BPT1 mean is multiplied by γe²/√2. The leakage changes every state expectation by at most 2ε, hence also gives an operator lower bound by subtracting 2εI. With Pᵤ,Pᵥ projecting onto u alone and v alone, use

    M = p₊Pᵤ − p₋Pᵥ − 2εI,
    p₊=.92 e² (.7071)(1−α²/4−α²/(16β)),   p₋=e²(.7072)β.

For ε=.005 the success effect for T=+1 dominates D=(I+M)/2, a positive contraction. The calculation holds for each allowed classical history provided the charge phase and reference response are fixed before the current settings and the actual table obeys OET1. No measured electronics specification is assumed.

## OET4 · CONDITIONAL · Thermal line at 50000 trials

Use FST1–2's compact loading with B=ℏ/(k_B Θ W)≥3000, loading transmission .99, fresh half-occupied registers, no upstream return, and OET3's preparation and analyzers. Use one fresh A electron per trial. Allow history-dependent gate detuning and electronics under the preceding bounds, with no access to unmeasured registers. Keep loading fixed. All 50000 trials count, including failures. Reject the union of BPT2's conditional nulls when the average T is at least .528.

Under either null the conditional mean is at most .505. BPT3's bounded-score exponential bound gives false rejection at most exp(−50000·.023²/2). For power apply OET2 to the increasing rejection event. The comparison measurement is diagonal, hence equivalent for this probability to sampling the complete loaded occupation string then independent binary scores with means M on that string. For each defect count use SST2's generating-function bound with p=.0325+17/9000, z=1.3, d=.045. Except with probability at most 2[1+p(z−1)]^n/z^(nd), both counts are ≤nd. Then at least (1−2d)n pairs have u alone and at most dn have v alone. The comparison mean is at least (1−2d)p₊−dp₋−2ε>.550910. Apply the same exponential tail about this mean and add the defect probability.

The [rational check](checks/order.py) uses a degree-99 positive exponential sum. The [receipt](experiments/order.txt) bounds false rejection below 1805 per billion and missed detection below 2000 per billion. These are separate per-experiment guarantees under their respective models. The schedule uses 100000 selected counter readings, at least 850000 W of free line, 50000 charge gates and fresh A preparations. Gate area error is priced, but gate duration, analyzer settling, setting isolation and the reset cost still require an implementation. The result rules out the specified nulls under assumptions, without attributing the effect uniquely to the charge gate.

## OPEN

Test whether a directly observable control protocol can certify the setting-leakage radius without exposing the private settings or assuming that test inputs and live occupations are processed identically. An unconditional average electronics error is weaker than OET1.
