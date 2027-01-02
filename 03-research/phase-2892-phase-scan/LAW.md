# Identifiability does not imply accurate transcript simulation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [weak pilots](../phase-2891-weak-pilots/LAW.md), [target](../phase-2887-null-routing/LAW.md). Reopen 2891-7 by permitting a complete phase scan. The subsequent inclination scan tests robustness of the obstruction.

## PS2892A · CONDITIONAL · Resources
Use WP2891A with N=80000 product signals, M=20000 weak pilots, τ=.195 and common unknown survival η in [h,1], h=.99. The output target is unchanged. Permit any phase in rows (√u, exp(iφ)√v), u=.055, v=τ−u, plus (0,√τ). No measurement of the loss port. The lower bound also covers adaptive choice of any one-copy click effects with sum of traces at most τ, provided every nonzero effect has first diagonal divided by trace at most u/τ. Pilot access is as in WP2891A. No quantum memory or coherent pooling across trials.

## PS2892B · PROVED · Population-level inversion
Let Q=ηρ for incident density ρ. The second-only probability gives τ Q₂₂. For φ=0,2π/3,4π/3 the other probabilities are

    bφ = uQ₁₁ + vQ₂₂ + 2√(uv) Re(exp(−iφ) Q₁₂).

Their mean gives the constant term. The mean of exp(iφ)bφ equals √(uv) Q₁₂. Thus all of Q is recovered, then η=tr Q and ρ=Q/η. Four binary settings are minimal for identifying Q from signal probabilities alone since the positive definite trace slab has open real dimension four and the map is linear. This claim excludes external pilot equations.

## PS2892C · PROVED · Exact testing envelope for a pair
Compare world zero (η=h, input the second orbital) with world one (η=1, input diag(1−h,h)). For an effect with diagonal x,y the probabilities are hy and hy+(1−h)x. A single maximal signal bit with probabilities hv and hv+(1−h)u can generate every permitted measurement for these two worlds. Indeed for a trace-τ effect let λ=x/u. Report success with probability λ times the maximal bit plus (1−λ)hτ. This lies in [0,1] and has both required means because y=τ−λu. For multiple effects choose one in advance with probability its trace divided by τ and normalize it to trace τ. On success report its label, otherwise null. Any unused weight also reports null. The same construction uses the trace measure for general labels.

By WP2891C each pilot is similarly generated from a bit of probabilities hτ,τ. Generate adaptive choices recursively given the simulated past. Thus all histories are postprocessings of the independent maximal signal and pilot strings, whose two counts suffice. Repeated fixed maximal signal and pilot settings attain this testing distance. The envelope is exact for these two worlds, not a universal emulator for other states.

## PS2892D · PROVED · Joint error
Write T(u) for TV between the two product binomial laws in C. Let L be the lower enclosure of the target double-count distance from WP2891D including leakage. The worlds have the same diagonal populations there as here and the nominal double effect is diagonal. The triangle inequality forces worst-case released-word TV at least (L−T(u))/2. T is continuous in u by finite summation and nondecreasing by nesting the permitted effects. In particular allowing the full phase circle cannot avoid this bound.

## PS2892E · PROVED · Deterministic enclosure
[Replay](checks/control.py) reuses the WP2891E mode recurrence at integer scale S=10²². For either count distribution of length n trials the normalized rounding error in TV is ≤n(n+1)/(2S), since the outward ratios are ≤1 and the mode has scaled weight S. Tensor telescoping and the two worlds give radius [M(M+1)+N(N+1)]/S. Sort nonzero pairs of rounded signal weights by descending likelihood ratio using cross products, placing positive numerators over zero first. For each pair of pilot weights, the positive part of world-one minus world-zero joint mass occupies a prefix. Binary search and prefix sums compute its total exactly. Summing these positive parts equals TV. Sorting uses the rounded laws themselves and requires no assumption that rounding preserves the original ordering.

## PS2892F · NUMERICAL · Inclination scan
[Certified output](experiments/control.txt) gives L>.448364. At u=.055 the accessible TV lies between .321810 and .321811 and uniform error exceeds .063277. Even when u=.0975, permitting every click effect that weights the second orbital at least as much as the first, error exceeds .004496. The lower-bound test crosses tolerance .003845 between .097849 and .097850 in u. These are brackets on the certificate, not on the optimal attainable error. Negative printed gaps impose only the trivial zero bound.

## PS2892G · NO-GO · Consequence
Any protocol reaching the earlier tolerance must permit at least one signal click direction with first-orbital fraction greater than .097849/.195. The phase-complete scan fails despite exact population inversion. The device can implement the four original directions within the row cap by the same single-row construction of OC2889G. The unrestricted problem remains open because stronger first-orbital access can distinguish this pair. Next test arbitrary weak signal inclinations, retaining the full pilot cost and finite transcript metric.
