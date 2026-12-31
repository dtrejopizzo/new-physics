# Raw robust witnesses fail after projection
## Record check
[Design](DESIGN.md), [screen](bibliography/), [RR2129F](../phase-2129-record-replacement/LAW.md), [PR2130F–G](../phase-2130-projected-replacement/LAW.md), [PT2131G](../phase-2131-projection-transform/LAW.md), [JM2126B–E](../phase-2126-joint-minimax/LAW.md), [FR2111C](../phase-2111-fourier-registers/LAW.md). The axial target, weights and fourth-moment shortcut were selected during analysis. Priority open.

## BE2132A · CONDITIONAL · Comparison
Keep the PR2130 projected families with twenty ppm full-record variation. Test the four explicit RR2129F witnesses without changing their coefficients. A lower bound may use zero contamination, zero paired faults, diffusion variance 1/4, bath (1/2,9/80), multiplier c=.997 and a single boundary input R times the first unit vector. The proper random frame sends it uniformly to the six signed axes. Conditional losses at opposite signs agree: relabel the balanced loaders by a proper diagonal sign change taking one sign to the other, and reflect the corresponding symmetric pointers. The tag counts are unchanged and the oriented estimate transforms with the input. The calculation below uses the line experiment before the PT2131G transfer.

## BE2132B · PROVED · Directional fourth-moment majorant
Write s=R e with e a unit vector, and suppose the mean of y is ρs, 0<ρ<1. Put D₀=(1−ρ)R and use the squared norm W(h)=(e·h)²+κ|h_perp|². If 0<κ≤1 and

    ρ−2(1−κ) ≥ 2(1−ρ),    κ²ρ ≥ 2(1−ρ),    κ(2−ρ)² ≥ 4(1−ρ),

then the loss saved by ball projection is at most W(y−ρs)²/(16D₀²).

Inside the ball the saving vanishes. Outside write t=|y|=R+z and v=2t(1−e·y/t). The saving equals z²+Rzv/t. For t≤2R the weighted squared distance is at least (z+D₀)²+[ρR−(1−κ)t]v since |y_perp|²≤tv. The bracket is at least 2D₀. Squaring gives the result by (z+D₀)²≥4zD₀. For t≥2R use W≥κ[(z+D₀)²+ρRv]. The function 4zD₀/(z+D₀)² decreases for z≥R. Thus the third condition controls the constant term after squaring, while the second and (z+D₀)²≥4zD₀ control the linear term. Equality at y=(R+D₀)e shows the factor 16 cannot be enlarged in this bound.

## BE2132C · PROVED · Independent reference
Use B=83, m=1200 and N=Bm. Replace each leave-out gain α+k H_{−i} temporarily by g=α+k h, h the mean tag probability. The reference y averages independent batch vectors Z=gY−λT, where Y is the normalized pointer and T the batch orientation average. For input on axis i, JM2126B gives ρ=g c t_i−λ h/3. For each coordinate j let x_j=R² if i=j and zero otherwise. With K_j the second moment of the all-batch mean pointer in coordinate j,

    v_j = Var(y_j)
        = g²[K_j−x_j(c t_j)²] + λ²h(1−h−h x_j)/(3N)
          − 2gλ c h(1−f_j−l_j x_j)/(3N).

Here f_j,l_j average the longitudinal intercept and derivative over the two assignments with longitudinal score at j. The covariance follows by inserting the commuting tag on that same site: its score eigenvalue is the signed longitudinal axis. The fraction of such sites is 1/3 and opposite signs cancel odd powers. The tag variance follows by summing independent Bernoulli variances. No coordinate independence is assumed.

## BE2132D · PROVED · Fourth moments without joint spectral draws
For one coordinate condition on earlier momenta as in FR2111C. The joint marginal with the tags is obtained by independent local spectral draws conditional on these angles, since the tags commute with the earlier gates and the current score. Write Z_j−EZ_j=A+U where A is the conditional mean shift and U has conditional mean zero. The tag mean is angle independent. Center cancellation and affinity bound |A| by d=g(.057+.011), using the conditional bound L R<.057 and the checked unconditional bound |c t_j|R<.011, L=1.005001005.

The conditional variance of U is at most

    v₀=[g²L²+(2g|λ|L+λ²)h(1+R)]/m + 6.5g²/m².

Use second moments with tag probability at most h(1+R) and add the Gaussian contribution. Each centered non-Gaussian summand is bounded by b=2(gL+|λ|)/m. Writing w for the actual conditional variance gives |E[U³|angles]|≤bw and E[U⁴|angles]≤3w²+b²w by expansion over independent centered summands. Thus

    E(Z_j−EZ_j)⁴ ≤ C Var(Z_j),
    C=max(d²+6v₀,4db+3v₀+b²).

Indeed bound A⁴+6A²w by (d²+6v₀)A² and the remaining terms by the second coefficient times w. After averaging B batches the fourth moment is at most 3v_j²+C v_j/B². With weights w_i=1 and the other two κ, set V=Σ w_j v_j. Minkowski on the squared coordinates followed by Cauchy gives

    E W(y−ρs)² ≤ (Σ w_j √v_j √(3v_j+C/B²))² ≤ 3V²+3CV/B².

This avoids any assumption of common classical momentum angles for noncommuting readouts.

## BE2132E · PROVED · Restoring shared calibration
The squared RMS distance to the actual raw estimate is k² times V_gain from JM2126B. For the axial target use K=ΣK_j, M=x_i(c t_i)² and E=x_i[c h((1−f_i)/3−t_i)/m]² in that formula, since the mean and tag covariance are diagonal linear maps. The identity also follows by setting the ordered gain to H_{−i}−h and the estimation target to zero. Projection is nonexpansive. Therefore subtract |k|√V_gain from the square root of the reference lower risk

    D₀²+Σv_j−(3V²+3CV/B²)/(16D₀²),

check positivity and square again. Subtract 10⁻¹¹ for finite readout by PT2131G. Average these lower bounds over the three axes before comparing to the feasible projected baseline.

## BE2132F · NUMERICAL · Arithmetic
The [check](checks/control.py) specializes JM2126E to one corner and keeps each pointer and incident derivative separately. In the local and shared squared means retain the intercept and replace the frame-averaged slope sum by R² times the squared slope along the input axis. Linear terms vanish under simultaneous loader and pointer sign relabeling. The single-site second moment likewise needs only the intercept. The normalized shared square has denominator 36 for the six permutation sums, the local correction denominator 6. The degree-34 Gaussian expansion and error estimates of JM2126E apply with fewer terms and no frame averaging. Each K_j error is below 10⁻¹³ and each scalar response error below 2·10⁻¹⁵. With |g|<6, |λ|<10 and h<.047 these give less than 10⁻¹⁰ error for either sum of variances, less than 10⁻¹² for D₀² and less than 10⁻¹³ for V_gain (K enters multiplied by S/(B−1)<10⁻⁶). The raw sum allowance 10⁻¹⁰ also covers D₀² since the three K_j errors contribute below 1.1·10⁻¹¹. Roots use directed integer rounding. The weights are .86 and .80 respectively. [Output](experiments/control.txt) lists each axis, ρ, trace variance, squared bias, saving allowance and lower risk, with scalar diagnostics truncated in billionths. Only the final lower bounds and RMS gaps are directed claims.

## BE2132G · NO-GO · Boundary verdict
All entries are squared error in billionths. The last column rounds the PR2130 projected baseline feasible worst-case upper bound upward.

| Capture | RR2129 baseline projected lower | RR2129 joint projected lower | Alternative baseline upper |
|---|---:|---:|---:|
| .9 | 232160 | 229425 | 195248 |
| 1 | 177537 | 174169 | 170731 |

Even a single fault-free boundary configuration excludes both raw witnesses after projection, at both captures. A baseline feasible fit suffices to beat them even with the full adverse allowance. This also excludes neighborhoods: changing (α,k,λ) by less than .0001 in sum of absolute changes moves any finite projected estimate by at most .0001 since each feature norm is at most one. The smallest certified RMS margin exceeds .000130. These are exclusions of specific coefficients, not an ordering of the projected optima.

## BE2132H · OPEN · Next decision
Test whether the projection-aware best fits concentrate near the weak-bias region where B loses precision as D₀ tends to zero. A sharper tail calculation there is needed before attributing any projected advantage to orientation. The fourth-moment shortcut bypasses angular quadrature for this exclusion only.
