# Free orientation without flags for missed clicks
## Record check
[Sources](bibliography/), [MR2704F](../phase-2704-matched-reference/LAW.md), [QB2693B](../phase-2693-quadratic-boundary/LAW.md), [loss placement](../phase-2681-loss-order/LAW.md), [LS2700B](../phase-2700-loader-stability/LAW.md). Reopen with a tighter observation model in the lower-bound proof. The earlier retention mask was an analytical enlargement, not a physical output. Priority pending.

## TO2705A · CONDITIONAL · Comparison
Keep MR2704E exactly, including the hidden exogenous orbital, half the 100000 slots for pilots of radius b=.1 and all HC2703 tolerances. Q now gets exact laboratory orientation for free every slot, no storage loss or drift penalty, all slots available for targets, full-line quadratic conversion with independent ancillary states and classical feedback. Both have τ=.95 upstream survival per electron and η=.012 independent final efficiency per bit. Q has no dark counts. Missed and absent clicks both report zero. No additional records from detector losses. The following lower bound grants Q even the upstream survivor count. No cross-copy quantum memory or presignal transformation other than known planar rotations.

## TO2705B · PROVED · Balanced parity domination
Restrict the unknown target to v=b u with u=(cos θ,sin θ) and θ uniform. Conditional on both electrons surviving, every quadratic setting has constant pre-thinning marginals by fixed two-point data. In order 00,10,01,11 its word law has slopes (+s,−s,−s,+s) in v. The intercepts are each at least |s| by positivity on the physical unit disk. Thus this law is a mixture, with weight 4|s|, of the balanced law
(1+x,1−x,1−x,1+x)/4,  x=n·v,  n=s/|s|,
and a parameter-independent remainder. For zero slope use only the remainder. Independent thinning commutes with mixing. Therefore one can simulate the actual thinned law from the thinned balanced law by randomly replacing its entire output with the thinned remainder. This argument does not require observing the thinning mask. For fewer survivors the state is constant by CO2696B. Known pilots have no derivative. The simulation can be composed along every history using independent coins.

## TO2705C · PROVED · Physical information budget
For the thinned balanced law the intercepts are ((1−h)²,h(1−h),h(1−h),h²), h=η/2. The x-slopes are ±h². Their squared sum weighted by inverse intercepts is h²/(1−h)². Include upstream flags with informative probability τ². Consequently for the dominating experiment written as word probabilities a_i+s_i·u, each step satisfies
|s_i|≤b a_i,   Σ |s_i|²/a_i ≤ d=τ² b² η²/(2−η)².
Drop zero terms. These bounds also survive classical processing by Cauchy–Schwarz. Put D=Nd and J=D/(1−b). For any k-step prefix the angular score has expected square at most k d/(1−b), since derivative magnitude is bounded by |s_i| and score increments are conditionally centered. All inequalities hold for adaptive settings conditional on seeds, including revealed upstream flags by grouping each slot's flag and output.

## TO2705D · PROVED · Second harmonic recursion
Let m_j=E[exp(ijθ)|prefix] and r=|m₂|. Periodic integration by parts on the prefix likelihood, then conditional Cauchy–Schwarz, gives E|m_j|²≤kd/((1−b)j²) for j≥1. Differentiation is harmless since the per-slot log derivative is bounded by b/(1−b). The posterior means are martingales. For a unit vector n the conditional covariance of exp(2iθ) with n·u has modulus at most
(|m₁|+|m₃|)/2+r|m₁| ≤ (3|m₁|+|m₃|)/2
by expanding the cosine into two exponentials. For outcome i the posterior increment of m₂ is this covariance in direction s_i times |s_i| divided by the predictive probability a_i+s_i·E[u|prefix]. Its conditional mean square summed over outcomes is thus bounded by d/(1−b) times the square of the displayed upper bound. By the L² triangle inequality the expectation of that square is at most (5/3)² kd/(1−b). Summing orthogonal increments from zero gives uniformly over prefixes
E r² ≤ (25/18) J².
In particular E r≤.044 and E|m₁|≤.192 here. This gains a power of the budget over the direct score estimate for the second harmonic.

## TO2705E · PROVED · Oracle risk
The conditional covariance of u has norm at most (1+r)/2 by the double-angle identity. As in D, the expected squared increment of its posterior mean given history is at most
d(1+r)²/[4(1−b|m₁|)].
Use 1/(1−bx)≤1+bx/(1−b) on [0,1] and x(1+r)²≤x+3r. Summing the expected increments yields
E|m₁(final)|² ≤ D[1+2·.044+.044²+(.192+3·.044)/9]/4.
Conditional least squares then gives worst risk above .009907 for Q by multiplying one minus this bound by b². This includes adaptive strategies that never need pilots.

## TO2705F · PROVED · Matched-radius separation
[MR2704E](../phase-2704-matched-reference/LAW.md) gives I risk below .009903 even without free orientation. The two bounds now separate. The gap is small, and the bound does not apply to a detector reporting which bits were erased. It is not a macroscopic gain or a laboratory validation. The same bounds sandwich any intermediate orientation assistance to Q independent of the target itself, because the oracle can simulate it. No bound on the optimal partial-reference curve is claimed.

## TO2705G · NUMERICAL · Controls
[Arithmetic](checks/control.py), [output](experiments/control.txt). Exact constants and symbolic-channel spot checks only.
