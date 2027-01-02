# Response threshold for a precompensated control port
## Record check
[GS comparison](bibliography/), [prior pole model](../phase-2781-transfer-budget/LAW.md), [derivative correction](../phase-2791-priced-response/LAW.md), [stored drive](../phase-2815-drive-table/LAW.md). Reopen 2815-7 for the internal generator. Prior external-port price certificates remain withdrawn. The pole inversion idea is prior art. Test widths, nominal pole and mismatch margins were selected after inspection.

## AF2816A · CONDITIONAL · Model
Write d for the DT2815 four-real control column in forward normalized time. Let τ y'+y=g u with zero initial state, a common positive relative time constant τ, scalar gain g, no delay or cross-talk, and Lipschitz command u supported on [0,1]. Impose vector peak 31 and derivative norm at most 2482 almost everywhere. These are comparison budgets from DS2813, not measured hardware limits. At unit gain the magnitude response falls by √2 at f=1/(2πτT) for duration T. This is neither a hard spectral cutoff nor an upstream sampling rate.

## AF2816B · PROVED · Exact criterion
For g=1 exact tracking forces u=d+τd' almost everywhere and by continuity everywhere. It suffices by uniqueness, including the guards since d and d' vanish at both ends. On each cell the two inequalities are ||X+τY||≤C with (X,Y)=(d,d') or (d',d''). Use the one-sided limits for the latter. For fixed vectors, ||X||<C, the permitted positive interval ends at

    (√(b²−ac)−b)/a,    a=Y·Y, b=X·Y, c=X·X−C²

or at infinity for zero Y. Applying this at all common-degree Bernstein controls is sufficient by convexity. At cell endpoints it is necessary since a strict derivative excess persists on a positive interval.

## AF2816C · NUMERICAL · Active constraint
The [replay](checks/control.py) regenerates the exact target including joins and residual. It differentiates in physical normalized time using −128 times the local power derivative, and converts each pair to degrees 20 and 19 respectively. Common integer denominators and integer square roots give floors of the positive roots in billionths. The peak controls allow at least .025467121. The unique smallest slew bin is occupied by cell 127, index 19, the forward initial endpoint. Hence the exact maximum τ is B's root there, in [.010992601,.010992602). At T=2 ps this corresponds to a minimum cutoff between 7.239184 and 7.239186 THz. The one-sided startup curvature sets the threshold.

## AF2816D · NO-GO · Integrated tolerance
Suppose instead ∫||y−d||≤ε=10⁻⁶ and g=1. Project onto d''(0+) divided by an upward bound on its length. Test the differentiated actuator equation against ψ=30s²(1−s)²/w on t∈[0,w], s=t/w. This nonnegative test has unit integral and zero value and derivative at the ends. Its first and second derivative suprema are at most 6/w² and 60/w³ by differentiation. Integration by parts twice on the error gives, for projected weighted means A of d' and B of d'',

    A+τB ≤ 2482+ε(6/w²+60τ/w³).

The replay integrates the initial cell exactly using x=1−128t and moments 60/((k+3)(k+4)(k+5)). At w=.002 the rearranged denominator is positive and τ<.012421828 is necessary. Thus cutoff must exceed 6.406 THz at 2 ps even for this approximation contract. Missing that tracking accuracy does not imply failure of the estimator. Different waveforms can yield equivalent measurements.

## AF2816E · NUMERICAL · Stored command
Choose τ₀=1/96, about 7.64 THz at 2 ps. The [command table](experiments/) stores each Bernstein control of d+τ₀d' rounded to the nearest multiple of 2⁻³². The replay checks coincident joins, zero endpoints, the vector peak and degree-19 slope controls including the factor 128. Convexity bounds the command error by 2/2³². Its derivative can jump. The prior zero-diagonal skew map preserves the column norm.

## AF2816F · PROVED · Mismatch allowance
Let |g−1|≤5·10⁻⁸ and |τ/τ₀−1|≤2·10⁻⁷, constant across the trace. With rounding error e, the error equation has forcing

    (g−1)d + (gτ₀−τ)d' + g e.

The causal exponential impulse response has unit L¹ norm, so integrating over the entire line includes all ringdown. Exact polynomial squared integrals in the replay give RMS bounds 9 and 208 for d and d' and hence identical L¹ bounds on the unit interval. The resulting integrated error is below 10⁻⁶, preserving DT2815G's risk below .001979849 and joint guard below .0000015. These sufficient tolerances are not claimed necessary.

## AF2816G · OPEN · Limitation
This solves the fixed-waveform unit-gain one-pole threshold under declared command budgets. The small sufficient uncertainty box, exact upstream evaluator and multi-THz pole preclude a hardware claim. Test direct measurement sensitivity to pole error, separating changes in the calibrated affine response from genuine leakage. Do not use an engineering tracking requirement as an information-theoretic limit.
