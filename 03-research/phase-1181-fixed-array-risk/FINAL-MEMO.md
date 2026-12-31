# CLOSED · Feedback beats passive arrays at a finite copy budget

## Record check

Return to [1164B](../phase-1164-fixed-array-fisher-gap/FINAL-MEMO.md) and [1165A](../phase-1165-slater-variance-latency/FINAL-MEMO.md) with a sector-dependent variance. Replace the radial nuisance method of [1180](../phase-1180-radial-dual-barrier/FINAL-MEMO.md) by a pointwise qubit inequality. See [search](bibliography/) and [exact receipt](experiments/risk.txt). Parameters were selected after exploring the bounds. No data fitting or priority claim.

## FAR1181A · PROVED · Exchange correction

Use the D=2 disk of [1162A](../phase-1162-one-way-disk-optimum/FINAL-MEMO.md), a=3/4, b=1/4, t²=ab, k=4t². For fixed global passive counting with r Slater particles and arbitrary vacuum ports the central fractional deficit satisfies

    δ ≥ 1/[48(r+5/2)].

Use exactly the centered statistic of 1165A. In its notation the one-hole cost remains ≤rc₀ where c₀=1/2 is the squared matrix norm of each Q_i. The tail sector costs at most 4c₀ within the fully occupied auxiliary sector. In the head sector the latter cost is at most 2c₀. Indeed for each real matrix coordinate X write Y=GXG. The two particles are a fixed head orbital h and a uniformly mixed Bob orbital j in an orthonormal basis of two. In h wedge j the second moment of the sum of Y on both legs is

    (Y²)_hh + (Y²)_jj + 2 Y_hh Y_jj − 2 |Y_hj|².

This follows by expanding the antisymmetric tensor. The last term is nonpositive. The product averages to zero since the Bob trace in every coordinate is zero by

    Σ_i ||y_i||² Q_i = Σ_i (||y_i||² I/2 − y_i* y_i) = 0.

Here y_i are Bob output rows and both particles lie in G. The two squares summed over coordinates cost at most 2c₀ by compression. Thus the previous variance factor 4 becomes 2a+4b=5/2. The same Cauchy–Schwarz argument proves the claim, also at conditional mean supply by convexity.

## FAR1181B · PROVED · Retaining a central deficit over the disk

Take lossless transmission. Every fixed setting induces an affine probability law w(1+u·x) on the unit disk, with w the center law. With logical effect entries d,e,f as in 1162A set z=(ad−be)/w, w=ad+be. The score vector at zero has length 2t|f|/w. Thus |u|²+z²≤1, E_w u=0 and E_w z=M=a−b=1/2. Let D=1−z²−|u|², h=z−M. Then E_w(D+h²)=kδ.

For |x|≤R<1, l=u·x, choose 0<c<1/(1+R), β=k+M²/[1−c(1+R)]. Pointwise

    (|u|²−βl²)/(1+l) ≤ k(1−l)−2Mh−c(D+h²).

Indeed the difference times 1+l is
(β−k)l²−2Mhl+(1−c(1+l))(D+h²), nonnegative by square completion. Hence for B=I−βxxᵀ/2 the Fisher matrix obeys

    Tr(B I_x B) ≤ k(1−cδ)+β²|x|⁴/[4(1−R)].

The remainder uses l²≤|x|². This holds conditionally on every past history, including random settings disclosed before the shot. There is no within-shot adaptation in the fixed class.

## FAR1181C · PROVED · Full disk squared complex minimax risk

Take N=100000 independent copies, zero filled auxiliaries, perfect transmission and storage survival, no collective processing. The instantaneous fixed array may vary between shots. The one-way receiver suffers unknown stationary dephasing visibility in [0.9999,1] as in 1165B. Normalize both risks by Nt². Then

    fixed minimax > 0.991341 > 0.991255 > one-way minimax.

For the lower bound use prior density proportional to (1−|x|²/R²)^m on radius R=0.31, m=9, c=2/5. Write q=R²/(m+2), s=2qR²/(m+3) for its second and fourth radial moments by beta integration. Pair error with B times the joint prior and likelihood score plus div B as in [1175D](../phase-1175-finite-shot-curvature/FINAL-MEMO.md). Boundary terms vanish, yielding numerator (2−βq/2)². Conditional scores add in second moment. The prior score is −2mx/(R²−|x|²), with squared integral 4m(m+1)/(R²(m−1)) by beta integration. B contracts, div B=−3βx/2 and the cross term costs at most 6β by integrating the prior score against x. Thus normalized risk is at least

    (1−βq/4)² / [1−c/120 + β²s/(4k(1−R))
       + (4m(m+1)/(R²(m−1))+6β+9β²q/4)/(Nk)].

For the upper bound use 1175B with deterministic n=N/2 coincidences per coordinate and g₀=1−2/30000. The verified inequality n(1−g₀)²≤(1+g₀)² makes the squared bias correction nonpositive uniformly. The normalized upper bound is n/[g₀²(1+√n)²]. The [program](checks/risk.py) rounds outward. This compares risks, not a probability of correct binary decisions.

## Next decision · OPEN

The certified separation is small and assumes lossless operation. Test whether a stronger obstruction survives realistic loss and unbounded Slater supply in the continuum aperture. The radial calibration penalty itself has not been transferred. No macroscopic gain, universal ceiling or physical feasibility follows.
