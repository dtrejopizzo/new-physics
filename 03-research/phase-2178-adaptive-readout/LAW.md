# Adaptive rotations and a finite separation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [fixed comparator](../phase-2177-loss-converse/LAW.md), [pilot](../phase-2176-polar-contrast/LAW.md), [tensor bounds](../phase-2172-exchange-symmetry/LAW.md), [prefix method](../phase-2169-free-tensors/LAW.md), [prior](../phase-2168-separable-gap/LAW.md), [exchange and source](../phase-2167-exchange-standard/LAW.md). All derivations internal. Prior radius, gain divisor, pilot count and envelope choices exploratory. Priority open.

## AR2178A · CONDITIONAL · Menu
Keep LC2177A's independent pairs, fixed tensor throughout the equal-marginal ball |s|≤R=.15, N=40000 signals, survival q=.9702, and fair physical spectator routing with assignment logged. Occupations are independent Bernoulli p in [.47,.53], occupied rotation π+δ about z with |δ|≤.2. Two fixed unknown spectator efficiencies are in [e,1]. No false clicks. Keep erasure of incomplete pairs. Price risk by N times expected squared Bloch error, worst over the stated ball and nuisances.

Extend both readers to choose arbitrary independent orbital rotations on the two registers after the current flags and any previous data, before the fresh fair conjugate tetrahedral coin. Exchange is also allowed. This assumes storage and trusted fast local gates. The lower experiment may even know true occupations, p, δ, efficiencies and T. It covers any one fixed tensor separable throughout the ball. The construction assumes h=−tr(T)/3≥h₀ throughout, with the same tensor for every s. ES2167B's isotropic example at κ=h₀≤.70 realizes each tested class. No extra reference particles or prior realization of s are given.

## AR2178B · PROVED · The loss of directional sensitivity
Conditional on the history, occupations and all controls, absorb local rotations into orthogonal matrices A,B acting on measurement directions. For four tetrahedral lines v_i with unit representatives write u_i=A v_i, w_i=B v_i, m_i=(u_i+w_i)/2, f_i=|m_i|², d_i=1+u_iᵀT w_i. Vertex probabilities including the coin are 3(d_i±2m_i·s)/32. The remaining rotated singlet has maximally mixed marginal reductions, hence no derivative. Exchange has zero derivative as well since its nonzero spectral projectors are locally rotated Bell projections and the zero projector is their complement.

Positivity on the full ball gives d_i≥2R√f_i. A line with f_i=0 has zero information, including identically absent outcomes. Define D_i=d_i/f_i for other lines and infinity otherwise. Then D_i≥.30 and D_i≥d_i. For any subset of k lines the sum of d_i is at least k minus the norm of their projector sum, by the product decomposition at s=0 as in FT2169B with independent rotations. Thus the third and fourth ordered prefixes of D are at least 5/3 and 8/3. The second needs a different argument because independent rotations can oppose one another.

## AR2178C · PROVED · Two-line tradeoff
For any pair of lines let P project onto their span, with a top unit eigenvector a of their projector sum. That sum is (2/3)(P+aaᵀ). Write M=(A+B)/2 and c=|Ma|≤1. The P contraction with AᵀTB is ≥−1 by separability at zero. The a contraction is ≥−1+.30c by product positivity along Aa,Ba at the worst marginal. Consequently

    d_i+d_j ≥ 2/3+.20c,       f_i+f_j ≤ (2+4c²)/3.

The second inequality follows by resolving the projector sum along a and its orthogonal partner and using ‖M‖≤1. Since D_i−d_i=D_i(1−f_i)≥.30(1−f_i), the effective sum is at least 2/3+.20c+.40(1−c²)≥13/15 by concavity on [0,1]. Infinite entries are harmless. Thus all four effective prefixes dominate those of (.30,17/30,.80,1). By FT2169C's decreasing convex comparison the reciprocal sum is at most 10/3+30/17+5/4+1. Equivalently, for each t the sum of (t−D_i)_+ is the maximum over k of kt minus the kth prefix, including k=0. Integrate against 2/t³ to obtain the claim.

## AR2178D · PROVED · Adaptive converse
At |s|<R the trace contribution per informative line before survival is

    (3/4) D_i⁻¹ / [1−(2m_i·s/d_i)²] ≤ (3/4) D_i⁻¹ / [1−|s|²/R²].

This is pointwise before history averaging. Even though selected orientations can depend statistically on s, the policy conditional on a given history contributes no score. Fresh scores are conditionally centered, hence orthogonal. Sum over 20000 pairs and multiply by q². Revealing independent occupations and survival adds zero information.

Use SG2168's prior proportional to (1−|s|²/r²)² on radius r=.068. For U=|s|²/r², radial integration gives E U=1/3 and E U²=5/33 (integrate powers against √U(1−U)²). With x=r²/R² the expected inflation is at most 1+x/3+5x²/[33(1−x)] by the geometric remainder. Call the resulting per-pair trace ceiling after survival F. The joint prior-data score has squared mean norm at most 20000F+42/r². Integration by parts gives expected dot product of estimation error with that score equal to three, with vanishing boundary term. Projection to the ball allows bounded estimators, and the common interior score bound justifies integration. Cauchy–Schwarz yields scaled worst risk at least

    18 / [F+42/(20000r²)].

This also covers private randomized policies by conditioning on their seed. Taking the prior average of a fixed-direction reciprocal before choosing the orientation would not justify this bound.

## AR2178E · PROVED · Feedforward and pilot
Use m=2500 uncorrected exchange pairs as in PA2176C. For double survivors with discordant clicks use its signed reading, restoring source order. Its conditional mean is k' sin δ with k' in [c₀,.70], where c₀=(3h₀−.70)g₀/2, g₀=.47/(1−.53e). Indeed XS2172B gives k≥(3h₀−.70)/2 and the missed-site vacancy is at least g₀. Second moment ≤.85. Set c=(c₀+.70)/2 and estimate the half angle by the sample mean divided by 2c. Given positive pilot count, its absolute systematic error is at most

    E=(1−149c₀/(150c))/10

since 149/150≤sin δ/δ≤1. Its variance averaged with the positive-count indicator is ≤L=.85 f(m,a)/(4c²), with a=2q²(.47e)(1−.47e) and f(n,b)=(1+3/(nb))/(nb) by PA2176C.

On each remaining pair apply a π phase to each register whose own spectator clicked, then read the fair cube. For detector i the net transverse multiplier after averaging independent occupations and clicks is

    r_i=1−p+p(2η_i−1)exp(iδ).

The raw cube mean has axial coefficient one and transverse multiplier r̄=(r₁+r₂)/2, by the antipodal formula. Put D=1.06(1−e), b=1−.995(1−D). After removing δ/2 the real part of r̄ is (1−d)cos(δ/2) and imaginary part (2p−1−d)sin(δ/2), with d=p(2−η₁−η₂)≤D. Thus 1−b≤|r̄|≤1 and the angle differs from δ/2 by at most J=(.006+D/10)/(1−b). The term D/10 retains the phase shift from missed clicks.

## AR2178F · PROVED · Joint error
Averaging the fair assignment cancels the skew term in XS2172C. The expected cosine of the relative rotation is Re(r₁ conjugate(r₂)) by independence. With ideal clicks this is 1−2p(1−p)(1−cos δ)≥.99. Each r_i changes by at most D and has modulus at most one. Hence by the singlet formula each coordinate second moment is at most

    V=1−h₀+(7/15)(.01+2D).

Take the mean over complete data pairs, rotate its transverse part back by the estimated half angle and divide only that part by t=1−b/2. Project onto the ball. Return zero for either empty count. Conditional on counts, pilot and data are independent. Rotation preserves the transverse variance sum. The modulus ratio lies within b/(2t) of unity and is at most 1/t. Using 2(1−cos z)≤z², the total scaled risk is bounded by

    N [3V f(20000−m,q²)/t² + R²{[L+(E+J)²]/t + (b/(2t))² + 10⁻¹²}].

Both count probabilities exceed .45 for the tested envelopes, so the empty event has probability at most 2 exp(−.45m)<10⁻¹². This charges at most 35000 additional single-register phase operations, with no extra copies. Their latency, bandwidth and imperfections are outside this estimate.

## AR2178G · NUMERICAL · Decision
[Exact replay](checks/control.py) and [results](experiments/control.txt) give the lower floor then upper bounds in millionths. Rows give e in thousandths and columns h₀=.650,.685,.695,.700. For e=.99 and h₀=.695 the ceiling 2.836814 lies below the floor 2.980743 by over 4.8 percent of the floor. Input singlet mass is at least (1+3h₀)/4=.77125 here. The .685 column also separates at .99. These are sufficient ranges without claims of threshold optimality. The floor holds even when the comparator knows actual occupations. The upper procedure uses clicks alone for feedforward.

## AR2178H · OPEN · Boundary
At the original e=.95,h₀=.65 the certified interval still overlaps (ceiling 4.732891). Neither this overlap nor the fixed-axis result orders those adaptive risks. Next exploit the measured singlet rate after correction to price residual attenuation instead of paying for its entire range. The conditional argument still requires the conjugate coin after controls, separate pair readout, a stable tensor and erased partial pairs. No blanket comparison to arbitrary separable POVMs, independent priority or hardware validation follows.
