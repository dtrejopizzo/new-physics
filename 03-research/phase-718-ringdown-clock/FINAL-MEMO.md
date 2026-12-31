# CLOSED · Fixed-pole ringdown as a time standard

## Record check

[717-1](../phase-717-blank-clock-calibration/FINAL-MEMO.md) rules out robust exact reset. The present resource is terminal observation before reset, with a known physical pole and an independently timed aperture. Route searches on ringdown and pole calibration included unobserved tail bounds. [Search limits](bibliography/README.md). The translation ratio, terminal template zeros and phase extension were selected during analysis. No novelty claim.

## RDC1 · PROVED · A fixed pole separates gain and time

Use a fresh empty dot and fresh filled chiral input on each physical interval [0,T], with the same private randomization and predictable readout slope and intercept as [714](../phase-714-filtered-dot-risk/FINAL-MEMO.md). Read dot occupation at T. Ignore the subsequent output. Pay idle time W before the next aperture. Only the classical filter retains memory. Assume a known stable time constant τ>0, unknown clock scale α∈[a,1] and unknown coupling gain g∈[g₋,g₊] strictly positive and finite, both constant. For a nominal nonnegative continuous piecewise linear command u, zero outside its grid,

    τ c' + c = g u(t/α).

Scale all commands to respect the positive amplitude and slew caps at the worst parameters. The convolution is positive and the drive uniformly bounded. Starting from rest, each aperture therefore starts with 0≤c(0)≤C exp(−W/τ), by the homogeneous idle decay and the global amplitude bound. No command is required to annihilate the tail. The fixed read time, dot replacement and fresh leads are explicit resources.

First compute the ideal response from zero initial filter state. Use a triangular hat H supported on [0,2Δ] and its translations by jΔ for j=0,1,2 with 4Δ<T. Write C_α for the unit-gain response to the first hat. At times beyond 2αΔ it equals B_α exp(−t/τ), where

    B_α = (α/τ) ∫ H(s) exp(αs/τ) ds > 0.

Translation invariance and subtracting the tail from the total squared norm give the three exact loading energies

    E_j = g² [ U_α − (τ/2) B_α² exp(−2T/τ) exp(2jαΔ/τ) ],
    U_α = ∫₀^∞ C_α(t)² dt.

Consequently (E₁−E₂)/(E₀−E₁)=exp(2αΔ/τ). This recovers α, then g from either difference. All denominators and energies are bounded away from zero by positivity and compactness. Bounds may be exponentially poor when T/τ is large.

For real c the source-off occupation at T is (1−exp(−E_j))/2 by [713](../phase-713-slew-noise-transition/FINAL-MEMO.md). Include the same three commands at √2 times amplitude and an empty command, seven equiprobable private labels. Estimate each loaded-minus-empty click difference by averaging seven times the signed click with the two relevant label indicators. With n shots these estimates differ from the realized mean slope times the ideal occupation differences by squared mean error O(1/n+exp(−2W/τ)). Indeed each residual adds c(0)exp(−t/τ) to the ideal response, changing squared norms by O(exp(−W/τ)) uniformly. The conditional expectations thus have that much error and the centered bounded increments are martingale differences. This argument permits correlation of the residual with the past.

For each j the ratio of the doubled-energy difference to the original equals 1+exp(−E_j) in the ideal targets. Recover E_j by subtracting one and taking negative logarithms. Floor all denominators at their known positive lower bounds and clip intermediate scalar values to their compact physical ranges before logs or square roots. The resulting maps are Lipschitz on the bounded score range and exact on ideal targets. Thus

    E[(α_hat−α)²+(g_hat−g)²] ≤ C (1/n + exp(−2W/τ)).

For a nondegenerate gain interval, joint squared error cannot beat order 1/n even at fixed α. Fix a constant readout with positive slope, zero intercept and initial filter at rest. Conditional on the same history the whole response scales with g, including its tail. Writing V for its bounded unit-gain integrated square on that shot, click probability is η(1−exp(−g²V))/2. Its gain derivative is O(V), the probability is ≥cV, and the complement ≥1/2. Zero V gives identical trials. The adaptive KL argument of BCC1 gives the stated two-point lower bound using gains separated by a small constant times n^(−1/2). This is a joint calibration lower bound for blank records.

## RDC2 · PROVED · Phase estimation with charged memory suppression

Use the single-pole [CLK2](../phase-715-clock-alias-risk/FINAL-MEMO.md) template construction, imposing also zero jets of orders 0,1,2 on both templates at T. This is a restriction of the source design, not a property assumed of arbitrary previous packets. T is beyond the last support. The same proof by imaginary-frequency growth works with degree-two polynomial coefficients at T, so the normalized real even disjoint-band templates exist. They remain fixed across carriers. Keep the nominal J-step grids and dyadic menu of [716](../phase-716-clock-menu-cost/FINAL-MEMO.md). Allow any bounded nonnegative interpolated commands with zero ends on these grids, no extra knots. The full phase disk and its identical-marginal imaginary diameter remain available.

For an ideal rested shot the overlap with template j is the integral of w(t) j(t) exp(iLt), with w=c exp(−∫_t^T c²/2). At the left boundary c=c'=0 and at the right the template kills all boundary terms through order two. Integration by parts as in CLK1 yields

    (−iL)^3 b_j = Σ_n exp(iLnαΔ) [w'']_n j(nαΔ) + O(1/L).

Jumps are at the physical knots, including zero. Here [w''] is the attenuation times g times the nominal command slope jump divided by ατ. The upper endpoint contributes zero even if a knot coincides with it. Remainders are uniform by bounded cell derivatives through order four, with positive minimum spacing. In particular the response uses only command knots at leading order despite nonzero ringdown.

Use simple positive hats starting at the first and third CLK2 pulse indices. Their first two jumps are nonzero. At α=1 and the original spacing the two leading scaled rows for L⁶ times the excess have determinant a nonzero multiple of sin θ, θ=LαΔ, because the prescribed jets vanish at the other hat knots. The factor stays bounded away from zero uniformly in g. Continuity in the independent angle and parameters gives the MTC2 inverse bound for |sin θ|≥1/4 after shrinking the spacing neighborhood and taking a sufficiently near one. Choose the grid using α_hat L as in BCC2.

The exact scaled diagonal and rows are O(L)-Lipschitz in the unknown parameters. To check this, integrate the leading expansion one further order, retaining jumps of derivative three and the cell integrals of derivative four multiplied by 1/L after scaling. On each moving cell the response is a linear function plus an exponential with smoothly parameterized coefficients by the scalar ODE, and the integrated attenuation is smooth there as well. Differentiating the jumps costs at most O(L) from the phases. Differentiating the cell integrals in physical coordinates adds bounded endpoint terms and bounded integrands. The final shortened cell obeys the same bounds by extension to zero length. Products of the bounded scaled overlaps inherit the estimate.

Use M additional shots with two on/off pairs and a loaded and empty reference as in BCC2, taking a calibration hat for the reference. Its ideal blank probability is uniformly positive and smooth in α,g. Initial residuals change w in L² by O(exp(−W/τ)) by the explicit attenuation formula. Every occupation thus changes by that order since input covariance is contractive. The signed score mean square errors about their ideal slope-weighted targets are O(1/M+exp(−2W/τ)). Estimating the mean slope from the reference with the fitted parameters adds O(1/n+exp(−2W/τ)) squared error. Clip to the slope interval. Divide, rescale by L⁶, subtract the estimated scaled diagonal, invert the estimated rows and project to the disk. As in BCC2 the slope error multiplies a bounded scaled excess, while the parameter error in the response is amplified by at most O(L). Hence

    risk ≤ min(4,C [ L¹²/M + L²/n + L¹² exp(−2W/τ) ]).

For N=n+M≥2, equal splitting and W=(τ/2) log N suffice for order min(1,L¹²/N) with total aperture and idle duration at most N(T+W), excluding preparation and readout overhead. This is a sufficient wait, not a necessity claim.

For a matching shot lower bound fix α=1,g and constant slope with zero intercept. With the extra zero-endpoint conditions specified below, even with residuals the overlap bound is O(||c||₂ L⁻³). Indeed the finite-dimensional input coordinates now include the initial filter value. The map to c is injective by the initial value and ODE, with a uniform inverse bound by compactness over the grid interval as in MTC1. At zero the initial c need not vanish, so this relative bound requires an additional condition: impose template zeros through order two at zero as well. These constraints are compatible with CLK2 since all prescribed positive pulse indices start after zero. For even templates the odd derivative vanishes automatically, and the two remaining constraints add the independent polynomials 1 and frequency squared to the spectral interpolation proof. **The matching lower bound is for this doubly constrained family.** With both boundaries suppressed, the relative expansion and q≥const ||c||₂² give per-shot KL at most C t² L⁻¹² for opposite imaginary parameters ±it by CLK1. Histories fix the residual and blanks add no information. The two-point argument gives the matching rate.

## Next dependency

The known pole and independent readout boundary provide external time standards. Removing them, sharing a lead across shots, or allowing unknown readout transients changes the experiment. Test conditioning and a finite-shot design before inferring a physical advantage. No numerical device performance or universal bound is claimed.
