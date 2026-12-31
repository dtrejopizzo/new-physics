# CLOSED · A finite biased-risk gap with paid loss calibration

## Record check

[382-1](../phase-382-loss-envelope/FINAL-MEMO.md) reopens for uncertain loss and biased estimators. [Search](bibliography/). Priority OPEN. The prior and pilot weights were chosen during analysis. [Exact certificate](checks/). Keep the **real** PIF1 independent emitter class and its two pooled data caps, 98000 unknown slots plus 2000 known pilots per design. The common vacuum transmission η is unknown in [e,1], e=.955, fixed across modes, settings and time. It is applied before any ideal readout. Use common stationary thermal channels as in VLE3. No differential drift, coherent storage across copies or extra marginal records. Compare worst expected squared Euclidean error over the complete disk of radius R=.35 and the stated nuisance range.

## BLC1 · PROVED · Single-copy trace at arbitrary radius

Give the signal-only comparator knowledge of nominal η=e for the lower bound. At radius t and releases l₁,l₂, put l=√(l₁l₂), p=e/2, a=p(1−p), h=el, w=h²t². Up to a known basis change the covariance is pI+h θ·σ. Every single-copy POVM has classical Fisher trace at most

    F(l,t)=2h²(a−w)/[(a−w)²−(1−e)²w].

To prove this, refine by number as in PIF5. The empty and double probabilities are (1−p)²−w and p²−w. The single block is qI+h θ·σ with q=a+w by subtracting the double probability from the covariance. The number probabilities depend only on radius. The normalized block has radial Bloch coordinate β=ht/q with radial and transverse derivatives h(a−w)/q² and h/q. The squared radial derivative divided by 1−β² is at least the squared transverse derivative since

    (a−w)²−(q²−w)=(1−e)² w ≥ 0.

Thus the Bloch effect argument of PIF5 upper bounds the conditional Fisher trace by the radial quantum information: for effect weight v and Bloch vector n the contribution is at most the latter times v(1−βn₁). Measuring in the radial basis attains the bound including the number flag. In that basis there are two independent occupations p±ht. Their radial informations sum to the displayed F. The center follows by continuity.

## BLC2 · PROVED · Optimized lower bound without unbiasedness

At fixed z=t²/R² the function F is convex in l and in z separately. Indeed it is the sum of h² times reciprocals of the two occupation variances. Expanding 1/[x(1−x)]=1/x+1/(1−x) for x=p±ht and summing cancels odd powers, leaving positive coefficients in l² and z. Convergence holds uniformly since ht≤eR<p≤1−p. Hence F(√(l₁l₂),t)≤[F(l₁,t)+F(l₂,t)]/2.

At z=j/10 the [program](checks/disk.py) certifies

    985 F(l,t) ≤ M_j [−log(1−l)],    0≤l<1,
    M=(2934,3005,3081,3165,3256,3357,3468,3593,3734,3894,4079).

Replace the logarithm by its first 48 positive terms, divide by l and clear the positive denominator. The polynomial is checked by the Bernstein subdivision identity of VLE2. Since the per-arm total log cost is below 985, the piecewise linear interpolation of M bounds the total trace by convexity, also with classical feedback by conditional score addition and pathwise budgets. Known pilots have no θ score.

Give θ density proportional to (1−z)⁴. The variable z has density 5(1−z)⁴, and prior Fisher trace equals 80/(3R²) by integrating 64z/[R²(1−z)²]. The code integrates the interpolant exactly, adding this prior trace. The disk integration-by-parts argument of PIF5 yields

    signal-only minimax risk ≥ 4/(96445876991/29400000) > .001219.

This holds for arbitrary biased estimators and adaptive single-copy signal POVMs. The comparator even knows its loss and could use every data slot.

## BLC3 · PROVED · A fixed nominal score works over the loss interval

Use VLE3 unchanged, with 1414 active slots in two equal groups and the two quadratic scores designed at e. Let t=η/e in this section. The nominal reports (group mean divided by nominal J) have mean tθ. Total variance is at most 1/828 uniformly.

Indeed for the ideal reference pair the central eigenvalues at e are x_±=e(1±√(1−λ))/2, λ=.501702. In the central eigenbasis the nominal score entries have a common modulus factor divided by w_xy=(x+y)/2−xy for x,y among these two values, since the tangent couples opposite rails with equal magnitudes. The central variance at t is proportional to

    Σ_{x,y} [t(x+y)/2−t²xy]/w_xy².

This concave quadratic has negative slope already at one by the rational interval test in the code. The actual thermal covariance differs from the ideal at the same η by at most 10⁻¹⁰ in operator norm by PIF3 with carrier 64, even at unit transmission. The VLE3 two-factor variance perturbation bound therefore holds relative to the nominal score norm throughout. Linear and opposite quadratic variance corrections cancel as before, since the score remains fixed and the channel symmetry is unchanged. For explicit slack, VLE3's certificate uses its computed ε rather than the rounded 10⁻¹⁰. That same ε bounds the perturbation here since η√(1−λ)≤1. The certified effective factor above 414 gives the claimed variance.

## BLC4 · PROVED · Paid calibration and constructive upper bound

On each known pilot release two occupied memories at fraction .8 with identical real envelopes. Measure the two emitted modes. Each occupation before loss is .9 by SPF1, and the arms are independent. Thus the 4000 independent reports have mean .9η. Their average divided by .9 gives an unbiased estimate X of η. Pilot release and drive are outside the data caps but inside the 100000-slot allowance as in PLR3, with identical pilot privileges for the comparator. This assumes the same loss on the data and calibration banks.

Let v=(1−.9e)/(4000·.9e). Then Var(X/e)≤v since .9η≥.9e>1/2. Multiply both nominal reports by the independent weight W=.99−.95(X/e−1). The function t E W=t[.99−.95(t−1)] lies in [.9897,1] by concavity and the endpoint and tangent checks. Hence the full risk is at most

    (.99²+.95²v)/828 + R²[.0103²+.95²v/e²] < .001203.

This follows by conditioning on the pilots, using E W² for the variance and E(tW−1)² for squared conditional bias. The [receipt](experiments/disk.txt) also compares dividing by the gain clipped to [e,1], with and without an additional .99 factor. For that option projection cannot increase the absolute gain error, so the relative rms error is at most √v<.0065. The linear correction gives the best of these certified upper bounds. The result proves a strict separation, not a precise estimate of the optimal advantage.

## OPEN

The small margin cannot be presumed robust to differential loss, dead time, pre-loss processing or extra side records. Test whether calibration can be made internal to the data, and challenge the comparison with a phase-invariant marginal branch.
