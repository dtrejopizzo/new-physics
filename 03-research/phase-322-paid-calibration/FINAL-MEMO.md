# CLOSED · Calibration changes the useful coincidence weight

## Record check

[321-1](../phase-321-finite-price/FINAL-MEMO.md) reopens with paid calibration. [Search](bibliography/). Priority OPEN. The negative weight was selected after inspecting the nuisance projection. Greedy searches with discordance and coincidence weights (3,−2), (2,−1), (3,−1) exceeded the target size in preliminary exploration. This does not exclude better policies. No claim of optimal allocation or priority.

## PCR1 · PROVED · Finite slope risk

Use [JSL1](../phase-307-joint-slope/FINAL-MEMO.md) at balanced split with occupation t+θu on the same band, .45≤t≤.55, |θ|≤.4. This stays in [0,1]. Parity and linearity give plane entries 2ta,2tb,cθ. Assume known mode constants and independent symmetric readout flips of unknown common probability e in [.09,.11], stable across all trials. Spend m=20000 slots on one known-zero bit each, transmitting the observed bit directly. Spend n=79996 on signals and four on index transmission. The full comparator has the same controls and 80000 signals.

Write g=1−2e, S=a+b, T=ab. Let X be the reported bit difference, M the expected bit sum, H the double-click probability. By the two-mode determinant and independent flips,

    E X=2gcθ,   M=2e+2gtS,
    H=e²+2egtS+g²(4t²T−c²θ²).

Both designs below deliver the exact X sum. Clip the control mean to the allowed interval to get ê. Estimate θ by the signal mean of X divided by 2c(1−2ê), projected onto the allowed slope range. Given controls the unprojected variance is at most (M−2H)/(4nc²·.78²), and squared bias at most 4θ²(ê−e)²/.78². By positivity of the true determinant, M−2H≤2e(1−e)+2g²tS. Clipping cannot increase squared error. Using JSL1's lower bound for c and control variance ≤.11·.89/m gives uniform MSE below .001986. This bound applies to the specified slope estimator, including away from the local design point.

## PCR2 · PROVED · Local efficient-information comparator

At t=.5, θ=0, e=.1 let Y have values 0,3,3,4 and J indicate 11. Denote the expectation vector of (Y,J) by z=(3M−2H,H), its derivatives by d=z_t and b=z_e, and its covariance by C. X is orthogonal to both features and sensitive only to slope. The centered triple spans every centered function of a report, so projecting the score onto these features is exact for the full data. The nuisance-adjusted intercept information from n complete signals and controls is

    n dᵀ W⁻¹ d,     W=C+(n/m)e(1−e)bbᵀ.

Indeed the minimum over nuisance coefficient h of n(d−hb)ᵀC⁻¹(d−hb)+mh²/[e(1−e)] gives this expression by completing the square. With only the sum of Y−jJ and controls, projection onto these two centered statistics gives a lower bound by the same minimization with one signal feature. The joint matrix bound includes the exact orthogonal X sum. Projection gives a lower bound because residual score covariance is positive and minimization preserves the directional order.

Write W entries w,u,v in upper triangular order. Dividing the full expression by the projected intercept bound gives

    1 + [d₂w−d₁u+j(d₁v−d₂u)]² / [(d₁−jd₂)² det W].

This follows by expanding the two-by-two inverse. A continuous optimal weight cancels the numerator when its coefficient is nonzero. It depends on the calibration budget. To compare with 80000 full signals multiply the reciprocal by n/80000, since W increases in positive order with signal count. The [check](checks/paid.py) uses 16×16 rational rectangles enclosing a,b from ESC1. It bounds affine moments and derivatives at corners in S,T and then takes interval products. In particular w=9M−2H−(3M−2H)²+(n/m).09 b₁² and u=H(4−3M+2H)+(n/m).09 b₁b₂.

The [receipt](experiments/paid.txt) gives upper losses in parts per million for j=0 (161305), j=4 (26796), and j=7 (16495). These are guarantees from linear statistics. They cannot rank the exact efficiencies of the complete transcripts. The j=7 design retains at least 98.3505 percent in all directions and 99.995 percent for slope, relative to full data with the same calibration. These percentages do not measure the cost relative to a known detector.

## PCR3 · PROVED · Implementability of j=7

Divide Y−7J by three. The increments paired with X are (0,0),(1,1),(−1,1),(0,−1). Apply FPR1's public translations, reflections and greedy cuts. Exhaustion yields 1049 shapes but maximum size 17. Keep only shapes of size ≤16 and shadow size ≤32. Repeatedly discard a shape unless some direction in the same list and some nonempty prefix split with both parts of size ≤16 lead to two normalized surviving shapes. The stable pool contains 889 shapes including the singleton origin. Take the first valid direction and rank in enumeration order. Induction keeps the true sum in its public chart with a four-bit private index. Flush that index as in FPR1. For j=4 the projection benchmark uses the discordance indicator. Only j=7 is needed for the calibrated guarantee.

## OPEN

Test differential flip drift and separate calibration of the two ports. Unknown differential errors can mimic slope. A common stationary flip law does not price that ambiguity.
