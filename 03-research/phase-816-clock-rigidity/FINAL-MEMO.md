# CLOSED · The first harmonic's extremal clock exposes the second

## Record check

[815 PVT1–3](../phase-815-private-timing/FINAL-MEMO.md) leaves the interval between π and 4π/3 for two synchronized point inputs. [811 HDR4](../phase-811-harmonic-drift/FINAL-MEMO.md) inverts small phase differences without resolving a global alias. [Search limits](bibliography/README.md), [checks](checks/rigid.py), [receipt](experiments/rigid.txt). The quantitative correlation floor and scalar comparison were added during analysis. Priority OPEN.

## CRG1 · PROVED · A strict separation under private timing

Use the PVT1 point experiment with K=2 copies of the same requested phase per acquisition, all incident packets charged. For some universal ε>0 the continuous Hölder field modulo rotation is consistently recoverable whenever ΩR≤π+ε. A finite randomized schedule repeated on translated blocks suffices at fixed positive single-copy response. This is an existence result. No explicit ε, efficient schedule, or finite shot count is inferred.

For a scalar angle the threshold stays at π for any finite number of synchronized copies. At ΩR≥π apply the PVT2 hidden grid with spacing R/2 and independent ±π/2 increments to a uniform initial phase. In a transcript Fourier word containing an odd charge, the last odd charge and all later charges sum to an odd number. The full independent grid increment before it kills the term, or the uniform initial angle does if that charge is first. Words with only even charges cannot distinguish θ from θ+π in any target or pilot sequence. This holds also for adaptive quantum records as in PVT2. Below π use one copy. Thus the improvement requires exploiting the structure of the requested field.

## CRG2 · PROVED · The unique first correlation at equality

Scale R to one. Work with a stationary law on continuous unit-circle paths Z with a real lift φ of Lipschitz constant at most π. A global additive multiple of 2π has no effect. Put

    C_j(t) = E cos(j(φ(t)−φ(0))).

Suppose C₁(t)=0 at all t≥1. We show

    C₁(t)=(1−t)cos(πt)+sin(πt)/π   for 0≤t≤1.

Indeed at grid spacing 1/n the real parts of the correlation sequence are positive definite (average the complex sequence with its conjugate). Thus the trigonometric polynomial with coefficients C₁(k/n), |k|<n, is nonnegative: test long finite Toeplitz forms on exponential vectors and divide by length. It equals |Σ_{j=1}^n a_j exp(ijθ)|² with Σ|a_j|²=1. To see factorization, multiply the Laurent polynomial of actual degree l by z^l. Its roots off the circle pair by reciprocal conjugation, circle roots have even multiplicity by nonnegativity, and selecting one from each pair and half of each circle multiplicity gives a polynomial whose modulus squared agrees up to a positive constant on the circle. The constant case is immediate.

The neighboring correlation is the Rayleigh quotient of the tridiagonal matrix with off-diagonals 1/2. Its orthonormal eigenvectors are √(2/(n+1)) sin(jkπ/(n+1)) for k=1,...,n by the sine recurrence and finite geometric sums. The top gap times n² tends to 3π²/2. The speed constraint gives C₁(1/n)≥cos(π/n), within O(n⁻³) of the largest eigenvalue by the mean value theorem. The squared norm off the top vector is therefore O(1/n). Up to global phase, replacing the factor by this vector changes every shifted inner product by O(n^(−1/2)) by contraction of the truncated shift. Taking lag floor(nt) and passing to the Riemann integral gives 2∫₀^{1−t}sin(πx)sin(π(x+t))dx, the claimed formula.

## CRG3 · PROVED · The switching law and a nonzero second harmonic

At equality the lift has speed π almost everywhere almost surely. Indeed a Lipschitz lift is differentiable almost everywhere, stationary increments give differentiability at each fixed time almost surely, and E|Z'(0)|²=−C₁''(0)=π² by bounded difference quotients. Write σ=φ'/π in {−1,1}. On each compact interval σ has a piecewise constant version with locally finitely many jumps of finite expected count. Here are details. Stationarity and mixed difference quotients give

    E[σ(0)σ(t)cos(φ(t)−φ(0))] = −C₁''(t)/π²

for small positive t. Thus P(σ(0)≠σ(t))=O(t) by the displayed formula and the speed bound. Counts of sign changes on nested dyadic partitions of each unit interval are nondecreasing with bounded expectation. The sampled signs consequently extend to a step function except at finitely many change points. Left-grid approximations converge in expected integrated absolute error to σ by the same O(t) bound, so the extension agrees almost everywhere. Use integer translates and join the intervals. The jump process is stationary because it is determined by the lift up to null modifications.

Let λ be the expected number of switches per unit time. For a function of a path viewed from a switch, write E_* for its average summed over switches in [0,1) and divided by λ. More generally integrating such a mark over switch positions uses λ times Lebesgue measure by translation invariance, first for rectangular tests and then by approximation. At a switch let

    H(t)=σ(0−) ∫_{−t}^0 σ(v) dv.

For j=1,2, ω=jπ, differentiating along the path twice in the distributional sense yields

    C_j''(t)+ω² C_j(t)=2ω λ E_* sin(ω H(t)).

Indeed between switches the cosine solves the homogeneous equation. Its first derivative jumps by 2ω times the sine of the signed backward displacement at the switch. Averaging the jump measures gives the formula, with continuous right side by dominated convergence. If λ were zero the first correlation would be cos(πt), excluded by CRG2. For j=1 on (0,1) we obtain λ E_* sin(πH(t))=sin(πt). Since H(t)=t for all sufficiently small t at each isolated switch and |H(t)|≤t, division by t gives λ=1.

For 0<t≤1/2 sine is strictly increasing on [−πt,πt]. Equality forces H(t)=t, so preceding gaps are at least 1/2 almost surely. For 1/2<t<1 there is at most one preceding switch strictly inside the interval. If its distance is l<t then H(t)=2l−t belongs to [1−t,t]. The sine is at least sin(πt), strictly larger for 1/2<l<t. This excludes every gap in (1/2,1) by a countable dense set of t. No assumption of independent gaps was used.

Let p be the switch-average probability of a preceding gap exactly 1/2. For 0<t<1/2 the second-harmonic driving term E_* sin(2πH(t)) is sin(2πt), and for 1/2<t<1 it is (1−2p)sin(2πt). Solving the forced oscillator from C₂(0)=1, C₂'(0)=0 gives

    C₂(1)=1−2[1/4+(1−2p)/4]=p.

In fact p≥1/(2π). Let N be the switch count in a unit interval. Its mean is one and N≤2 almost surely (fixed endpoints have zero switch probability). Two switches occur precisely when their half-unit gap fits in the interval, giving P(N=2)=p/2 by integrating over the later switch position. Thus P(N=0)=p/2 and E|σ(t)+σ(t+1)|=2p. Integration over t in [0,1] gives E|∫₀² σ|≤2p. But C₁(2)=0 and 1−cos x≤|x| imply 1≤2πp. Consequently no stationary admissible law can erase both real correlations at all legal lags.

## CRG4 · PROVED · From stationary obstruction to a finite experiment

Consider all legal pairs of rational times in [0,M] with separation at least one and both harmonic orders. For some finite collection, the convex hull of the corresponding real cosine-difference vectors of paths of speed ≤π excludes zero. Otherwise, by compactness there is a path law with zero expectations at every rational legal pair on the whole line. In detail, use increasing translated finite collections exhausting rational pairs on the line (each can be shifted into a finite positive interval). Paths extend by constants beyond a tested interval. Unit-circle paths of bounded speed form a compact metric space in local uniform convergence by equicontinuity and diagonal extraction, and probability laws there are weakly compact. Taking limits gives all constraints, then continuity gives all real legal pairs. Average the translated laws uniformly over [0,L] and pass to a subsequence as L tends to infinity. The boundary error for any fixed translation on bounded tests is O(1/L), yielding an invariant law with the same zeros. This contradicts CRG3.

The finite hull stays separated at some speed π+ε: otherwise take laws at speeds decreasing to π on the same compact interval and pass to a limit. The same margin applies on every translated block. For each block choose one tested pair uniformly, target order fairly, and form both first and second harmonic products using the two simultaneous copies as in HDR3. Retain the pair label and use inverse selection weighting. On repeated blocks assigned to the same short spatial edge the coordinate means are exp(ijθ) times the corresponding real averaged cosine. This vector of multipliers lies in the separated hull even for different predetermined paths on each block. Second moments are bounded for a fixed finite design. HDR4's squared-phase root estimator and anchor construction therefore yield consistency at fixed range. Block starts spaced by M+1 in scaled time obey the recovery constraint. Each used pair costs sixteen electrons. A common translated averaging kernel also preserves the positive result since averaging the lift cannot increase speed.

The receipt tests folded sine arguments, switching coefficients and odd suffix parity on finite grids. The analytic proof carries the limiting and stationarity arguments. Next replace compactness by a certified finite schedule and quantify how much improvement survives finite shot budgets. The upper obstruction at 4π/3 for two point copies remains in force.
