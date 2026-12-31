# CLOSED · Private interleaving and imperfect standards

## Record check

[725-1](../phase-725-charged-readout/FINAL-MEMO.md) used a stationary schedule. Route 691-1 already interleaves hidden probes for a different experiment. [Search limits](bibliography/README.md). Drift tolerance, standard tolerances and moment rounding were selected during analysis. A first rounded upper envelope exceeded 0.032. Separating deterministic denominator error from martingale error and tightening arithmetic gave the [certificate](checks/interleave.py) and [receipt](experiments/interleave.txt). No hardware or novelty claim.

## INT1 · PROVED · Drift class and protocol

Keep the 725 two-pulse experiment, 20 idle units, calibrated dynamics and 100000 trials. Before each private independent arm draw let the environment choose d_i in [0,0.001] and η_i in [0.9,1] with d_i+η_i≤1, using the past. On empty and full standards allow absolute errors in their conditional click probabilities of at most ε=0.000001 and ρ=0.0001 respectively. These bounds apply to actual probabilities in [0,1]. Only the classical filter and the predictable environment can retain history.

For each fixed parameter and policy require some deterministic h in [0.9,1] with |H−h|≤γ=0.001 almost surely, where H is the realized average of the predictable gains. The estimator never uses h. All deterministic drift paths qualify with γ=0. So do arbitrary external paths sampled in advance independently of fresh experimental randomness, by conditioning on the path. The bound permits feedback in the intercept without any extra average constraint. Unrestricted feedback in the gain need not satisfy this condition.

Choose pulse one, pulse two, empty standard or full standard with probabilities 0.405, 0.405, 0.125 and 0.065. The counts are random and their sum is fixed. Define Y_j as total clicks assigned to pulse j divided by n=40500, E as empty clicks divided by r=12500, and F as **one minus full-standard misses divided by t=6500**. These are known design denominators even if an arm is never drawn. Counting misses prevents random full-arm frequency from acting as gain noise. Put G=F−E. Use the projected estimator of CRD2 with these substitutions, returning zero for G≤0.

## INT2 · PROVED · Risk with feedback and charged controls

Use reflected real disk coordinates z and the 725 matrix A, baseline vector h₀, shrinkage s and offset u. Write v=u−z−s A h₀, m=0.9, b₀=s·175+2.6. Then ||v||≤2.6 and ||s A 1+v||≤b₀. Let ξ_Y,ξ_E,ξ_F be the sums of each score's conditionally centered increments. The deterministic one in F cancels under centering. Define

    X = [s A ξ_Y − (s A 1+v) ξ_E + v ξ_F]/h,
    Z = (ξ_F−ξ_E)/h,     μ=(s−1)z+u.

Let T be G/h times the unprojected estimation error, defined by expansion even at zero. Conditional centering gives

    T = μ + X + R₁,     G/h = 1 + Z + R₂,
    ||R₁|| ≤ e = (γ·0.144 + s·276·1.415·0.000002 + b₀ ε + 2.6ρ)/m,
    |R₂| ≤ δ = (γ+ε+ρ)/m.

Indeed the common intercept cancels from the conditional sums. The ideal term Hμ/h contributes the first remainder. Each signal occupation differs from h₀,j+(A⁻¹ z)_j by at most 0.000002 by ARB2, uniformly under filter history. The standard errors enter with the same coefficients as the centered scores. This uses predictable common readout before the draw, not independence of later drift.

### Conditional variance

Let w_j be squared column norms of A. Before centering, only one random score per trial is nonzero, treating F via negative misses. Dropping the conditional mean outer product gives a variance bound by the raw second moments. The standard contribution to the sum for X is at most

    Vcal = [(0.001+ε)b₀²/r + (0.1+ρ)2.6²/t]/m².

For the signal parts let P_j=h₀,j+(A⁻¹ z)_j+0.000002, lying in [0,0.016]. Summed conditional second moments are at most Σ_j s² w_j (0.001+H P_j)/(n h²). Replacing H by h+γ and using h≥m gives E||X||²≤C+l·z with

    k=s²/(mn),    l=k Σ_j w_j (A⁻¹)_j,
    C=k Σ_j w_j (0.001/m+h₀,j+0.000002)+Vcal
      +s² γ·0.016 Σ_j w_j/(n m²).

Since μ is fixed and X centered, E||μ+X||²≤C+(1−s)²+||u||²+||l−2(1−s)u||₁<0.1724².

### Fourth moments and denominator

For martingale increments bounded in norm by d with each conditional second moment ≤W/N and deterministic initial norm ≤M, the terminal fourth moment is at most

    M⁴ + 6M²W + 3W² + 4d W sqrt(M²+W) + d²W.

Expand the fourth power of the norm after one increment. The linear term vanishes. The two quadratic terms contribute at most six times the previous squared norm times W/N. The cubic cross term contributes at most four times the previous norm times d W/N. The fourth term contributes at most d² W/N. Before step i the expected squared norm is at most M²+(i−1)W/N. Summing gives the formula.

For μ+X take M=0.144, d=0.031 and W=s²·0.017 Σ_j w_j/(n m²)+Vcal by the per-shot click cap and twice the maximum raw increment. For Z take M=0, d=0.00035 and W=D=[(0.001+ε)/r+(0.1+ρ)/t]/m². The check gives fourth-root norm below 0.318 for μ+X and RMS below 0.0044 for Z. Denote the displayed fourth moment bound for Z with sqrt(D) replaced by 0.005 by Q.

When |Z|≤1/8−δ, projection and the reciprocal secant from CRD2 bound squared error by ||T||²(1+2.5δ+2.5|Z|). Else loss is at most four. Minkowski, Cauchy–Schwarz and the fourth moment bound give

    risk ≤ (1+2.5δ)(0.1724+e)² + 2.5·0.0044(0.318+e)² + 4Q/(1/8−δ)⁴
         < 0.0315.

The stationary exact-standard adversary of CRD1 remains allowed, hence the adaptive resonant lower bound exceeds 0.0317. The receipt prints floors in millionths, with the strict comparison performed on fractions. This is a narrow model-specific separation, not an order-unity gain.

## INT3 · NO-GO · Exposing the setting

If intercepts can depend on the current label, the shifted records need not identify the whole disk. For z=±0.075i take slope 0.9 and intercept 0.0005 minus the current signed contribution of that imaginary coordinate to the click probability. Its magnitude before subtraction is below 0.075·0.0065 by the ARB row bounds, so both intercepts are admissible. On standards use the same intercept 0.0005 and exact preparations. Conditional probabilities coincide for every history under the two hypotheses. This is a failure of identification with an enlarged nuisance class, not a reversal of the risk ordering.

## Next dependency

Test a wider physically attainable pulse menu. The separation assumes that the arm is hidden from the current gain and intercept, that preparation and transfer are controlled, and that the standards have independently justified error bounds. No claim of full experimental closure follows.
