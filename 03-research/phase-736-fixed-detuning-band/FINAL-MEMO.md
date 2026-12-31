# CLOSED · Switching versus all constant detunings

## Record check

[735-1](../phase-735-mixed-frequency-design/FINAL-MEMO.md) covers only endpoints. [Search limits](bibliography/README.md). Direction size, subdivision, prior widths and thresholds were selected during analysis. [Check](checks/band.py), [receipt](experiments/band.txt). Priority OPEN.

## FDB1 · PROVED · Uniform weak direction

Keep MFD1, including the same four rested pulse shapes, known transfer, independent trials, no standards, stationary d in [0,.001], η in [.9,1], d+η≤1, disk ||z||≤1. At detuning ω in [−10,10] write the Bernoulli row a=(1,c,X,Y) on θ=(d,η,ηz₁,ηz₂). At θ₀=(.0005,.95,0,0), p=aθ₀ lies in [.0005,.17] by the phase 732 load cap q≤.17 and the occupation contraction. Positivity gives ||(X,Y)||≤c. For every ω one vector v works simultaneously for all four rows:

    |v₀|≤.23, |v₁|≤187, max(|v₂|,|v₃|)=165, (av)²≤p(1−p).

Here are details of the continuum enclosure. With real capture weight w=h exp(−∫_t^1 h²/2) for filtered drive h, let b_f,b_g integrate wf,wg against exp(i(5−ω)t) on [0,1], using the real LCD envelopes centered at .6. Then X+iY is the conjugate of b_f times the unconjugated b_g. By even power spectrum the sea term is q/2 minus the oriented integral from zero to ω of |∫w exp(iνt)|²/(2π). Add the average of the two overlap powers to obtain c.

For the 8000 aligned midpoint cells of width Δ, |w|≤1, |w'|≤1.5, |w''|≤7.25 inside each cell by h'=drive−h, |drive'|≤4. The tail integral error from whole cells is ≤12Δ²/24 by differentiating h², plus ≤2Δ²/8 on the half cell. Hence the exponential weight error is ≤Δ². Band support within ±5 of total width ≤6 and unit spectral norm bound each envelope derivative of order j by 5^j via Cauchy. After modulation use 20^j. Thus overlap errors are ≤(1+(7.25+60+400)/24)Δ², and raw sea transform errors ≤(1+138/24)Δ². Load error ≤Δ². Squaring with moduli ≤1 and integrating over length ≤10 with factor 1/(2π) leaves each row coefficient error below .000005 including arithmetic.

Indeed the check expands each discrete product in differences of times through degree 70 via binomial moments. Remainder ≤15^71/71! per unit absolute product mass before integration. At 48 decimal digits the sine and cosine series errors for arguments ≤3 are ≤3^49/49! plus rounding. Even allowing 10⁻³⁸ absolute rounding error per elementary bounded step (exp and square root correctly rounded), division by |t−.6|≥1/16000, 8000 tail additions and 8000 moment additions leave moment errors below 10⁻²⁸ (tail errors enter weights divided by 8000). Product errors amplify by at most 4 exp(30) using absolute binomial sums. Coefficient accumulation and Horner rounding add less than 10⁻¹⁰ by the same absolute sum times 10⁴ operations at relative error ≤10⁻⁴⁶.

Second frequency derivatives of individual products are bounded by (∫w)²≤q since |t−s|≤1. The integrated term uses one derivative and contributes ≤q/(2π), so every curvature is below one. Linear interpolation therefore requires total allowance ε=.000005+width²/8. For each leaf, inversion merely proposes v. At both endpoints the check bounds |av| by the absolute computed shift plus ε times the last three absolute components summed. Its square is below the Bernoulli variance at the computed p decreased by .95ε with slack 10⁻²⁰ (48-digit final operations on magnitudes below 1000). This extends inside by convexity of the squared envelope and concavity of variance on the interpolated lower mean, using monotonicity below half. The 1059 leaves include singular frequencies.

## FDB2 · PROVED · Deterministic fixed choice

Let R be worst mean squared disk error. For N≥16000000 take θ₀±v/√N. The bounds above give η≥.90325, d+η<1 and signal norm ≤165√2/4000, so both are admissible. Half the target distance is at least 165/(.95√N) by averaging reciprocal gains. For each outcome with central probability b the affinity contribution is b√(1−x), x=(av)²/(Nb²)≤1/(.0005N). Squaring gives √(1−x)≥1−.51x here. Summing gives affinity ≥1−.51/N. Conditional iteration over adaptive pulses and common random seeds gives full affinity ≥(1−.51/N)^N>.59 by the cubic binomial lower truncation. Equal-prior squared risk is at least squared half-distance times squared affinity by Cauchy on the posterior mean loss integral ∫2PQ/(P+Q) for transcript densities P,Q. Hence NR>10400 versus MFD2 below 9004.

## FDB3 · PROVED · Private initial randomization

Use one product prior around θ₀ of radii (.0001,.04,.04,.04) inside the feasible set. Each scaled coordinate u has density 15(1−u²)²/16 on [−1,1], score variance 10 by integration. Condition on the policy seed including the fixed frequency. Both outcome probabilities stay above .8 times their center values since the change is ≤.0001+.04(1+√2)c≤.2p. The directional joint score S has second moment ≤25N/16+611768750 by FDB1, centered conditional increments and the weighted sum of prior score variances.

Choose j in {2,3} with |v_j|=165. For g=θ_j/η integration by parts gives E[(estimate−g)S]=E[∂_v g]=v_j E[1/η] by independence and symmetry. The prior vanishes on each face and fixed histories have parameter-independent decisions. Cauchy and Jensen bound disk Bayes risk below by (165/.95)²/(25N/16+611768750). This bound survives averaging seeds because the prior is common. Thus NR>9500 for N≥400000000. Shrink all radii by N^(−1/4). Replace 25/16 by (1−.2N^(−1/4))^(−2) and multiply prior cost by √N. Uniformly liminf NR≥(165/.95)²>30100 versus MFD1 limsup ≤7225, a ratio above 4.16.

These are sufficient horizons only. The 100000-shot comparison, other waveforms, unknown transfer, switching overhead and signal-subspace benchmark remain open. Next test finite budgets before further asymptotic refinement.
