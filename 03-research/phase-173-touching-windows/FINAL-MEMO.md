# CLOSED · No minimum thermal guard in the smooth pulse model

## Record check

[Guarded comparison](../phase-172-thermal-output/FINAL-MEMO.md), [pulse normalization](../phase-169-smooth-heralds/FINAL-MEMO.md), [background](bibliography/), [arithmetic](checks/). Route 172-1 reopens by removing the positive lower gap. Priority OPEN.

## TWC1 · PROVED · Uniform row bound

Use the same fixed grid assumptions except that gaps may be arbitrary deterministic nonnegative numbers. Set a=3/(2B). For slots j≥1 steps apart on one line let u and v be distances inside each slot from their facing edges. The argument s of the thermal kernel satisfies s≥u+v+(j−1)L. Each absolute pulse is bounded by √(6/L)(4u/L)^8 or the corresponding expression in v, using SGH1 and sin z≤z on the positive half-line. For positive gaps apply TOC1 with 1/(πs)≤1/u. The absolute covariance entry is then bounded by

    (6/L)(4/L)^16 exp(−a(j−1)L) 7! 8! / a^17.

Indeed extending both integrals to infinity gives the product of the exponential moments of orders seven and eight, evaluated by repeated integration by parts. The same estimate holds at contact by adding arbitrarily small gaps and passing to the limit. Translations converge in L² by dominated convergence on Fourier transforms, and F is a bounded multiplier. Thus no off-diagonal formula at the singular point is needed.

For aL≥1, summation in both directions costs at most four since exp(1)>2. Hence TOC1 and TOC2 hold with

    R = 4 (6/L)(4/L)^16 7! 8! / a^17.

This bounds the cross-slot contribution independently of carrier phase offsets. The real envelope condition for TST1 is unchanged up to constant phases.

## TWC2 · CONDITIONAL · Operational consequence

At the unchanged TOC3 settings B=25 and L=8192, the [receipt](experiments/touchcost.txt) gives MR≤1469 × 10^(−24). Adding the [product bound](../phase-172-thermal-output/experiments/outputcost.txt) still meets the prescribed tolerance. The same risk comparison therefore holds without any thermal waiting requirement. The shortest contiguous grid occupies 819200000/Ω seconds. This is a noise calculation only. An adaptive source must still have time to receive and process its preceding results. The next dependency is storage coherence during acquisition and feedback, including any actual processing gaps.
