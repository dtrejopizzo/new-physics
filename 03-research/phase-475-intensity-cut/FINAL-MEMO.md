# CLOSED · Intensity ambiguity and one-mode calibration

## Record check

[474-1](../phase-474-thermal-slew-order/FINAL-MEMO.md) reopens at θ=5, b=.0001 on the unit window. [Search](bibliography/). Priority OPEN. The plateau length, mass thresholds and quadrature were selected after design. Compare exact intensity metadata alone to that same information plus monitored trials. No separate terminal tomography is granted in the baseline.

## IAC1 · PROVED · Exact radius at known intensity

In [HTC1](../phase-466-hidden-thermal-cost/FINAL-MEMO.md) knowing |β| gives D=(1−b)exp(∫₀ᵗ |β|²) and a=|g|=|β|√(D/b). On the countably many open components of a>0 a continuous real g has constant sign per component. Every assignment is feasible even under a common peak slew cap admitting the envelope. Across distinct components bound the difference by distances to intervening zeros times the Lipschitz constant of the modulus. This applies to both g and β.

Write w(x)=1/(1+exp(x/θ)) for x≥0. The real kernel K(t)=∫₀^∞ w(x)cos(2πtx) dx is strictly positive. Indeed w(x)=∫_x^∞(u−x)w″(u)du by exponential decay, w″>0 for u>0, and the triangle transform is (1−cos(2πtu))/(2πt)² with limit u²/2 at zero. Absolute integration follows from the finite second moment of w″. This argument also applies to exp(−cx)w(x) for c≥0 by the product rule.

By Fubini J(g)=∫∫g(t)g(s)K(t−s)dt ds. Give each unordered pair of components weight equal to the integral of a(t)a(s)K(t−s) over their ordered rectangle once. The weights sum finitely by bounded K and integrable a. Then

    J(g)=J(a)−4 cut(signs).

Here cut sums weights crossing unlike signs. The maximum cut exists by diagonal subsequence extraction and summable tails. Thus the exact deterministic minimax absolute error is twice the maximum cut, attained by the midpoint of the extreme costs. Truncating to finitely many components misses at most the omitted weight in the cut. Randomizing cannot reduce maximum expected absolute error by the triangle inequality.

## IAC2 · NO-GO · Intensity alone at moderate temperature

Use two adjacent identical trapezoids of length L=.03 and unit height, each with linear end ramps of width r=L/100, zero elsewhere, jointly normalized. The two choices of relative sign have gap at least

    (2/L) ∫₀^(L−2r) ∫₀^(L−2r) K(2r+u+v) du dv

by retaining only the plateaus and bounding the raw squared norm by 2L. These are finite-slew pulses. Expand the Fermi weight into sixteen alternating exponentials with remaining term exp(−16x/5)w(x), whose kernel is positive by IAC1. Integrating each exponential gives the lower sum of alternating terms 5k/(k²+(10πt)²), starting positive at k=1. On each of 512² rectangles use largest distance and π≤22/7 for positive terms, smallest distance and π≥3.14 for negative terms. The [check](checks/cut.py) groups equal index sums and rounds down before accumulation. The [receipt](experiments/cut.txt) proves gap >.08327. Disjoint .04 success intervals force worst failure at least half even with randomized intensity-only inference. This example imposes no equality on late thermal cross terms.

## IAC3 · PROVED · Two resolved lobes with arbitrary residual signs

Assume two known components each carry at least .45 of the squared g norm and together at least .99. This includes the example and permits infinitely many other components. On 50000 fresh trials per component use the [FWI1](../phase-467-field-witness/FINAL-MEMO.md) writer-reference preparation with the one monitored mode equal to normalized |h| on that component. Reverse the score orientation so the mean has the desired sign. Its absolute value z is at least √(b(1−b)·.45)>.0066 by HTC1. By [AML2](../phase-470-adaptive-monitor-limit/FINAL-MEMO.md) the real score is distributed as the sum of two independent Bernoulli variables of parameter (1±z)/2 minus one. Take the sign of the total, counting ties as errors for the bound.

With m=50000, the wrong tail after orienting to positive mean is bounded by the central probability times (1+z)/(2z), by consecutive binomial ratios. The central probability is at most exp(−mz²)/√(2m+1), since the normalized central coefficient is the product of (2j−1)/(2j) for j=1,...,m and each squared factor is ≤(2j−1)/(2j+1). Substitution of .0066 and the exponential series gives union error below .05468.

Use J of the inferred signed two-component truncation without renormalizing. When signs are correct write g=v+e for retained and omitted parts. The real multiplier A=w(|x|)/2 satisfies ‖A−I/8‖≤1/8 and v⊥e by support. Thus the omitted cross term costs at most ‖v‖‖e‖/4≤.025 and the diagonal term at most .0025. This leaves .0125 for evaluation error within the .04 tolerance. The guarantee assumes exact envelope access and ideal matching. It prices 100000 monitored uses with a coherent auxiliary reference, excluding the acquisition of intensity metadata.

## OPEN

Can a calibrated protocol control the cut for many comparable components with noisy intensity and a finite mode-shaping bandwidth? Neither intensity-only failure nor this sufficient class resolves unrestricted joint monitoring at θ=5.
