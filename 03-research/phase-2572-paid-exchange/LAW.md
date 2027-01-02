# Pay the reference before comparing phase risk
## Record check
[Design](DESIGN.md), [screen](bibliography/), [RA2571](../phase-2571-rail-audit/LAW.md), [PI2569](../phase-2569-pair-information/LAW.md), [earlier paid reference](../phase-1948-calibration-price/LAW.md). Reopen the free angle by using a matched standard. This compares two specified accessible measurements, not all joint or label-resolving measurements.

## PE2572A · CONDITIONAL · Experiment
Use RA2571 with y=r exp(iθ), 0<r<p, known rail phase origin and free θ. A signal encodes β=2φ modulo 2π. A standard uses the same stationary density family at β=0, costs one pair and has no information about β by itself. For four-port trials the parity flag is odd with probability p. Given odd, the sign mean is (r/p) cos(β+θ+α) on signals and (r/p) cos(θ+α) on standards. All other data are parameter independent except possibly for θ in even label counts, which we explicitly hold fixed. Errors are for β, without lifting φ. Pairs are independent after decoding. Allow adaptive classical choices but no quantum memory across pairs. The comparator may use any rail-only separable effect within each pair and all pairs as signals. Both receive the same source family.

## PE2572B · PROVED · Sharp local allocation
For T pairs let a,b,c be expected counts assigned to rail signals, four-port signals and four-port standards. Rail standards can only waste budget here. Put J=r²/p. For the direction β speed one and θ speed h the conditional information is bounded in total by

    a x² + J [b(1+h)² + c h²].

This follows from PI2569B for β and RA2571C, summing conditional scores of zero conditional mean. Minimize in h to bound efficient information by a x² + J bc/(b+c), taking the term as zero when unused. Local quadratures give equality as a design supremum, with vanishing pilot fractions for unknown angles and radii as in [AG2567C](../phase-2567-adjoint-grid/LAW.md). Indeed the two observed angles are estimated separately and differenced; radial scores vanish at quadrature. Thus the best per-pair rate among these choices is max(x²,J/4), attained with rails alone or equal four-port signal and standard weights. For the OC2570 favorable example x=.30,r=.27,p=.5 the paid four-port ratio is only .405. The earlier 1.62 fixed-response advantage does not survive this price. This conclusion is local and excludes inverse or conjugate controls.

## PE2572C · PROVED · Finite risk bounds
Use squared chord loss L=2−2cos(estimated β−β). For any rail-only comparator take the uniform β prior at fixed source nuisance. Write R for its average risk. Periodic integration by parts of sin(estimated β−β) times the likelihood gives expected sine times score equal to 1−R/2. Differentiation is justified by finite trials and bounded single-step log derivatives at the full-rank rail states used here (effect probabilities dominate the minimum eigenvalue times effect trace, and derivatives are bounded by the derivative norm times trace). Independent estimator randomization adds no score. Since sine squared is at most L, Cauchy gives

    (1−R/2)² ≤ T x² R, hence worst-case risk ≥ 1/(1+T x²).

For four-port detection take n=T/4 pairs per quadrature per source, α=0 or −π/2. Score even events zero. Estimate each complex mean by its two sample means and subtract their arguments (assign angle zero at the origin). Each mean has modulus r. In its own rotated axes the perpendicular error has second moment at most p/n by independence and sign second moment p. The radial coordinate falls below (1−δ)r with probability at most exp(−n δ²r²/2) by weighted Hoeffding: the sum of squared ranges is 4/n. Otherwise the absolute angular error is at most the absolute perpendicular error divided by (1−δ)r by the arctangent inequality. On simultaneous success the squared chord of the difference is at most twice the sum of squared angular errors. Else use loss four. Uniformly over the two phases,

    risk ≤ 4p/[n(1−δ)² r²] + 8 exp(−n δ² r²/2).

No pilot, branch selection, assumed phase alignment, estimator unbiasedness or asymptotic approximation enters this upper bound.

## PE2572D · NUMERICAL · One budget
Set T=50000 decoded pairs (100000 electrons), δ=.2, p=.5, 0<x≤.10, .40≤r≤.45. The entire phase torus exists by RA2571B since (|x+y|+|x−y|)/2 ≤ sqrt(x²+r²)<p. Even label blocks can be fixed. On this family the uniform four-port bound is below .001563 and every rail-only strategy has worst-case risk at least 1/501. Thus even the conservative upper bound is below .784 times the lower bound. This is a minimax separation, not a pointwise dominance statement. A continuous-label realization of B's two swap sectors in RA2571 uses normalized (f tensor h ± h tensor f)/sqrt(2) for orthonormal positive-frequency packets f,h on disjoint bounded bands. Such correlated internal states are a source resource. This embedding does not establish a passive chiral preparation, simultaneous sharp time support, or a shot bound before capture.

## PE2572E · NO-GO · Unmatched standards
If the standard offset is θ+η for an unrestricted unknown drift η, the four-port signals and standards are unchanged by (β,θ,η)→(β+s,θ−s,η+s). On the above torus the two opposite β values can therefore have identical laws. Their chord losses always sum to four, so four-port-only worst-case risk is at least two, attained by a uniform guess. Even a small open drift interval removes local active information by the same tangent. Rails are unaffected. Matching is substantive.

## PE2572F · NUMERICAL · Replay
[Control](checks/control.py) uses rational arithmetic to verify region, cost and risk inequalities. No data or external calibration.
