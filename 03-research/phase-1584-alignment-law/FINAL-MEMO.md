# CLOSED · First-order price of an unknown coincidence plane
## Record check
[Coverage](bibliography/). Reopen [1583 C](../phase-1583-blind-frame/FINAL-MEMO.md) with a converse. Use the full binary response class of [1582 A](../phase-1582-orbital-width/FINAL-MEMO.md) with zero setting error. The least favorable direction, reflection and constants are post-design. Priority OPEN.

## AL1584A · PROVED · Adaptive lower bound even with the plane
Let R_N be infimum worst expected squared Euclidean disk error for N fresh binary trials. Write g=q/16, w=qz/8, q∈[.8,1], ||z||≤1. The fixed unknown offset c is any value giving valid probabilities p=c+gs+w·v for all |s|+||v||≤1. The real detector plane P determines these coefficients from orbital controls. An oracle knows only P in addition to the model. Then

    liminf N R_N ≥ C=(√24+5+√99)²

even with the oracle and arbitrary feedback.

Fix c=1/2 and interior center θ=(w₁,w₂,g)=(qr/8,0,q/16), 0<r<1. Put H=diag(1/4−w₁²,1/4,1/4−g²) evaluated at this center. For any query let d=(v₁,v₂,s). Its conditional Fisher matrix is ddᵀ/[1/4−(d·θ)²]. Its H-weighted trace is at most one. Indeed dᵀH d+(d·θ)² is convex and bounded by 1/4 on the two poles and the equatorial circle, hence throughout their convex hull. Uniform continuity gives at most 1+o(1) on shrinking neighborhoods. This legitimate submodel also admits the binary effects of 1582 B at c=1/2.

For clarity use independent scaled cos²(πu/2) prior densities on |u|≤1 with widths N^(−1/4) about the center. Eventually the box is interior. The joint parameter score U of the prior and record satisfies E[UᵀH U]≤N(1+o(1)) since conditional scores are martingale differences and prior information is O(√N). Condition on parameter-independent random seeds so adaptive actions on each history are fixed in differentiation. Integration by parts with zero boundary prior gives E[(estimate−z)Uᵀ]=E[J], J the Jacobian of z=w/(2g). By Cauchy–Schwarz, the nuclear norm of E[J]√H is at most √(risk E[UᵀH U]) using the rank-one norm and convexity. This alone gives a weaker bound because radial and gain derivatives point along the same disk coordinate.

To separate them, use instead the vector score

    V=(√H₁₁ U₁−√H₃₃ U₃, √H₂₂ U₂).

Its trace pairing with the error tends to √(16/q²−r²)+r√(64/q²−1)+4/q. Its squared norm has expectation ≤N(1+o(1)): the required per-query inequality replaces dᵀH d by (√H₁₁ d₁−√H₃₃ d₃)²+H₂₂ d₂². The same convexity argument holds because the cross term vanishes at each extreme. Apply scalar Cauchy–Schwarz and then take r up to one and q down to .8. This covers biased estimators and arbitrary adaptive trials.

## AL1584B · PROVED · Blind attainment
Use m a multiple of 1080 asymptotic to N^(3/4) for the [1583 A–B](../phase-1583-blind-frame/FINAL-MEMO.md) tensor averages. Estimate A=q(P−I/3) and z_j A. Every coordinate error has uniform second and fourth moments O(1/m) and O(1/m²) by expansion of independent bounded centered sums (only paired and repeated indices survive the fourth moment). Project the pilot tensor onto the closest allowed q,P in Frobenius norm, using the top two eigenspace and least squares clipped q, with deterministic ties. Projection error relative to truth is at most twice raw error. For two candidates the squared distance is 4(Δq)²/3 + q q' ||P−P'||². Thus the plane error δ in Frobenius norm has fourth moment O(m⁻²). Contract each signal estimate against the fitted tensor and divide by fitted squared norm, then project onto the disk. Since the norm is bounded below this gives a uniform O(1/m) mean squared pilot error.

Choose disk axis 1 along this pilot estimate, arbitrary at zero, and axis 2 perpendicular. Thus E z₂²=O(1/m) in these random coordinates without requiring a well-defined angle at the origin. Use remaining trials in proportions

    λ₁:λ₂:λ₃=√24:5:√99

for the two signed equatorial axes and signed poles, equally divided between signs, rounding in balanced blocks with O(1) unused. Implement the poles by frames inside the fitted plane or its complement. For each equatorial query send the selected real eigenline of the compression into the fitted plane and the perpendicular line outside. Reverse the outside image on half the trials. This cancels the off-diagonal compression error exactly. Each diagonal Rayleigh quotient differs from its ideal zero or one by at most δ² by squared projection distance. For poles the whole compression error has operator norm ≤δ² by the same argument. The mean error is therefore uniformly O(δ²). Without reflection, mixed entries could have first-order error.

Estimate w₁,w₂,g by the respective half differences of positive and negative click frequencies. Given the pilot, errors are independent across groups. With t_j the target component, conditional variances are at most

    [1/4−t_j²+O(δ²)] / [λ_j (N−m)+O(1)]

by concavity of Bernoulli variance within each sign and c(1−c)≤1/4. Form w_hat/(2 max(g_hat,1/40)) and project onto the disk. To justify first order, the unprojected regularized ratio has Taylor remainder bounded by a uniform constant times squared input error: near truth g≥1/20 gives bounded derivatives, and outside radius 1/40 the domain and ratio are bounded. Input fourth moments are O(N⁻²+m⁻²) since δ is bounded. Hence the remainder and conditional bias contribute o(1/N) in mean square, with cross terms negligible by Cauchy–Schwarz.

The resulting uniform upper bound on N times risk, up to o(1), is the expectation of

    (16/q²−z₁²)/λ₁ + (16/q²−z₂²)/λ₂ + ||z||²(64/q²−1)/λ₃.

Replace z₁² by ||z||² with o(1) cost. The bound decreases with q and at q=.8 increases with ||z||². Its maximum equals C. Thus both blind adaptive and aligned oracle minimax risks have the same first-order constant. There are at most 1080 pilot and ten subsequent setting blocks with one feedback boundary. This prices copies, not setup fidelity or time.

## AL1584C · PROVED · Fixed blind schedules pay strictly more
For every randomized nonadaptive schedule independent of P,

    liminf N R_N(fixed blind) ≥ 1080.

Average over a uniform real two-plane P and even disclose it to the decoder after data acquisition. Vary q locally about an interior q₀ holding w=(q₀r/8,0) and μ=c−q/48 fixed, centered at c=1/2. By 1583 A the derivative of p is ⟨P−I/3,L⟩/16. Averaged over P its square is (4/3)²/(20·256)=1/2880 by [1581 A](../phase-1581-orbital-visibility/FINAL-MEMO.md). This holds separately for each query precisely because its distribution does not depend on P. At the center |p−1/2|≤q₀/8. The averaged per-shot information is thus at most 1/[2880(1/4−q₀²/64)] up to uniform o(1) in a shrinking interval. Repeat the one-dimensional prior argument in A for z₁ with derivative −r/q₀ at the center. This gives 2880(1/4−q₀²/64)r²/q₀², tending to 1080. The free offset is essential to this particular path. This converse concerns the response class, not all physical coincidence devices with further offset constraints.

## AL1584D · NUMERICAL · Scope
[Rational bounds](checks/local.py) enclose C and the separation factor in [output](experiments/local.txt). No fixed nonzero leakage is allowed: 1582 B already supplies a common-record floor then. Neither asymptotic result orders actual risks at 100000 trials. Next test the adaptive comparison with finite pilots and residual setting dependence. All gates OPEN.
