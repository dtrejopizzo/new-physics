# CLOSED · Bounded drift before and after calibration

## Record check

[479-1](../phase-479-continuous-alignment/FINAL-MEMO.md) reopens for shot-varying shifts. [Search](bibliography/). Priority OPEN. Radii, count thresholds and displacement budgets are post-design sufficient values. A tick below denotes one millionth of the unit aperture.

## BCD1 · PROVED · Selection with uncertain timestamps

Use the SAL1 peak A, shape slew 15000, θ=5, b=.0001 and unit real reference pulse g. Keep 16000 independent latent coordinates drawn from g². Each reported coordinate differs by at most d=15 ticks, covering the sum of physical translation and timestamp error (for example 10 and 5 ticks respectively). The containment argument even permits data-dependent reporting errors. Physical translations must preserve the entire waveform inside the early aperture without clipping or changing the late design. In the subsequent balanced trials allow a separate relative displacement of up to j=600 ticks per shot, chosen before the fresh trial, possibly from history. This includes the case of a common 10-tick physical budget throughout. Assume the same real phase convention and fresh thermal inputs. This is a translation model without shape distortion. J of the reference is unchanged by translation.

Perform the SAL1 continuous search over starts in [0,.94]. Require all reported coordinates in the candidate .06 interval expanded by d on each side. For each of its two .03 blocks require at least 19 reported hits per closed scan, radius w=115 ticks, centers t+20k ticks from the left with t=340 ticks and k=0,...,1466. The core spans these centers. Abstain if infeasible, otherwise take the minimum feasible start.

Every eligible interval expanded by 2d contains all latent draws. By the SAL1 range bound, except with probability (1+(n−1)ε) exp(−(n−1)ε) for n=16000 and ε=.00055, all such expanded intervals have exterior probability ≤ε. Removing the padding gives exterior mass at most E=ε+4dA²<.0016 in unit-window coordinates.

The deterministic starts with exterior mass ≤E have spread ≤.06−(1−2E)/A²<.001. Hence the SAL1 common-core argument gives at most four fixed zero witnesses, covering all zero-bearing cores among those starts. A selected core containing a witness requires at least 19 latent hits within R=w+d+10=140 ticks of it, by nearest center and timestamp containment. The squared Lipschitz cone bounds this binomial mean by 2nR³·15000²/3<6.6 with R in unit time. The upper-tail bound per witness is exp(19−6.6)(6.6/19)^19. Combining with the range event bounds unsafe selection below .004839. No independence of reported hits is used.

## BCD2 · PROVED · Drift-tolerant readout

For a safe alignment restrict g to the selected interval, defining u, and sign the two nominal lobes by the core signs, defining v as in SAL2. Write D=.06A−(1−E)/A. The integrated deficit from flat height A is ≤D. Since t exceeds the nominal ramp length r=.0003, both nominal cores are flat. On the four edge strips bound the absolute difference by A plus the nominal modulus, whose integral there is 4At−2Ar. Thus ‖u−v‖₁≤D+A(8t−2r). With the exterior estimate and kernel bound of CSC2 the error on correct signs is at most

    √E/4 + E/4 + 3.5·.49 (D+A(8t−2r)) + nominal evaluation error.

The [NIC2 quadrature](../phase-476-noisy-intensity-core/checks/core.py) bounds the last term by .06(5/65+158·.000075+128·10⁻⁹)+.001. Total error is below .038165.

Apply the same two-harmonic mode on each selected block for 42000 trials each. Its supremum is below 8 since its sine polynomial is 2s−4s³/3 for s in [0,1], maximized at 1/√2, with prefactor √60. Its endpoint slope bound is 1720. Pull each displaced pulse back to g and translate the test oppositely. The flat signed overlap remains above .67 using the whole translated test against constant height A. On the core the deficit costs ≤8D. Outside the core, including outside the original block, allow worst opposite amplitude, costing at most

    A·1720 [(t+x)₊²+(t−x)₊²] ≤ A·1720 (t+j)²

for displacement |x|≤j by convexity and j≥t. This integrates twice the peak times the endpoint slope cones. The emitted h is translated with g by HTC1 since the cumulative mass translates without clipping. Its replacement costs at most 1/9999. The remaining oriented overlap exceeds .63.

Conditional on past outcomes, each oriented score therefore stochastically dominates the NIC2 score at z=.0063 by its two-Bernoulli representation. Construct these Bernoulli variables with fresh uniforms and threshold the same uniforms at the lower parameter to dominate an independent lower sequence. This extends the CSC2 sign union bound .085197 to predictable shifts. Return .134 for equal inferred signs and .040 otherwise. Uniform probability of returning an error above .04 is below .090036, including unsafe selection.

## BCD3 · PROVED · Availability and timing

Use the SAL3 reference family with support inside the true interval and density ≥.96 times its nominal trapezoid density. At that alignment latent counts in radius w−d=100 ticks guarantee reported counts in each required scan. At most twelve eroded scans intersect ramps. Their means are bounded below by integrating the nominal squared ramp and plateau at the first center times .96n. Remaining means are at least .96n·2(w−d)A². Summing the CSC1 lower tails at 18 gives abstention below .001089. With failure below .000917 both 200-tick outer strips contain latent observations by SAL3. As the selected interval expanded by 2d contains both, start error is then at most 230 ticks. Combined probability of abstention, timing error above 230 ticks or thermal error above .04 is below .092041 in 100000 trials. The [check](checks/drift.py) and [receipt](experiments/drift.txt) give outward millionths for cost error, unsafe selection, rejection at truth, timing miss, false output and combined risk. Zero displacements remain admissible, preserving the nominal intensity-only lower bound.

## BCD4 · NO-GO · Absolute timing below systematic drift

Place two otherwise identical reference templates at starts y−d and y+d well inside the aperture. Give them respective constant physical shifts +d and −d throughout, with exact tags. These are permitted under the combined 15-tick model. Every actual waveform and record law coincides under all schedules, including adaptive ones. For any reference start tolerance strictly below d the success sets are disjoint, giving worst failure at least half with abstention counted. The same construction uses 10 ticks for the separate 10+5 allocation. This ambiguity concerns reference timing, not J or the actual shifted waveform.

## OPEN

The bounds are sufficient model tolerances, not measured detector specifications. Unbounded jitter, clipped pulses, missing direct samples, phase drift and monitor loss remain outside this guarantee. In particular, can the direct-coordinate resource be obtained from a lossy device at the same total attempt budget?
