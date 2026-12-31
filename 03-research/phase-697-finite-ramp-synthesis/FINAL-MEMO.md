# CLOSED · Synthesizing an adaptive analyzer from a short ramp menu

## Record check

[696-1](../phase-696-finite-clock-lock/FINAL-MEMO.md) admits quantized ramps and finite switching. [Search limits](bibliography/README.md). The interpolation order, margins, slopes and reset time were selected in analysis. [Checker](checks/synthesis.py) and [receipt](experiments/synthesis.txt) bound rational constants only. No optimal cardinality or priority assertion.

## FRS1 · PROVED · Ten physical waveforms

Keep the two bins, .30 floors, lock box, ideal contrast and fresh streams of FCL2–3. Write τ=t/L. A desired setting (a,b) in the box gives conditional sign mean sin(β·x−a−bτ) with x=(1,τ). Use only intercepts ±1/4 and slopes −1/2,−1/4,0,1/4,1/2, adding the same π/2 analyzer offset. The slope is dimensionless and physical angular speed is slope divided by L.

For A=1/4 the two coefficients for intercepts ±A are (cos a/cos A ± sin a/sin A)/2. They are nonnegative by monotonicity of tangent on the box, sum to at most 32/31 by cos A≥1−A²/2, and synthesize exp(−ia) exactly. For slope use the four consecutive nodes bracketing the target between the middle two, taking either choice at zero. In units h=1/4 these have relative locations −1,0,1,2 and evaluation point u in [0,1]. Lagrange weights sum to one. The two exterior weights are −u(1−u)(2−u)/6 and −(1+u)u(1−u)/6, the others nonnegative. Absolute sum is 1+u(1−u)≤5/4. The real sine response after exact intercept synthesis has fourth slope derivative bounded by one. Its interpolation error is at most

    h⁴ (1+u)u(1−u)(2−u)/24 ≤ 3/32768.

Indeed subtract the interpolant and a multiple of the monic nodal polynomial to create a fifth zero at the target. Four Rolle steps give the fourth derivative remainder, with node cases exact. The product bound follows from u(1−u)≤1/4 and (1+u)(2−u)≤9/4.

Multiply the two lists of weights. Sample one physical setting with probability proportional to absolute weight before each fresh electron. Multiply the sign by the sampled weight's sign and the total absolute sum W≤40/31. Misses remain zero. This synthesizes the update mean, not a new physical POVM with negative probabilities. The envelope must be independent of the random choice. If realized in-window phase differs from command by at most ε radians pointwise, sine Lipschitz continuity adds at most Wε bias in the signed mean. The perturbation must precede the sign draw and preserve the click law.

## FRS2 · PROVED · Risk with error in the control

Use μ=19/128 from FCL2. With e=β−z, the weighted vector update G has conditional alignment at least μ||e||²−B||e|| and second moment at most V, where

    B=(5/4)(3/32768+(40/31)ε),     V=(25/16)(40/31)².

Use the same clipping and step 1/[μ(n+1)] as FCL2 with this μ. From 2B||e||≤.1μ||e||²+10B²/μ and nonexpansive clipping,

    R_n ≤ (1−1.9/(n+1)) R_{n−1} + 10B²/[μ²(n+1)] + V/[μ²(n+1)²].
    R_n ≤ C/(n+1)+D,    C=V/(.9μ²),    D=10B²/(1.9μ²).

The second line holds initially since C exceeds the box diameter squared. Substitution cancels constant D terms and leaves slack .9C/[n(n+1)]≥V/[μ²(n+1)²]. For ε≤10⁻⁴ and 50000 emissions each of signal and reference, differencing estimates gives joint normalized mean square error at most 4(C/50001+D)<.11². Hence the root mean square energy error is below .11 ℏ/L. This is a sufficient tolerance for a fixed budget. The constant D does not vanish with sample size, consistent with the fixed-menu obstruction.

For arbitrary uncalibrated differential slope errors ±ε in the signal stream only, take true normalized signal slopes ±ε with zero intercept and analyzer errors ±ετ respectively. For ε≤1/4 and admissible positive bands the two laws agree on every history with the same reference stream. Their worst squared slope risk is at least ε² by averaging losses. Thus O(N^(−1/2)) differential phase accuracy is necessary for uniform O(1/N) risk in this error model. This argument does not cover a common error removed by the reference.

## FRS3 · PROVED · Slowly growing menus with bounded variance

For integer m≥1 let F_n(v)=|sum_{j=0}^{n−1} exp(ijv)|²/n and K=2F_{2m}−F_m. Counting index differences gives Fourier coefficients (1−|j|/n) positive part for F_n. Thus K has coefficient one through |j|≤m and vanishes at |j|≥2m. On the 3m equally spaced angles v_l around the circle use slopes A cos v_l. For desired slope A cos v use weights K(v−v_l)/(3m). Discrete exponential orthogonality reproduces every trigonometric polynomial of degree m because no nonzero frequency in the product reaches 3m. The absolute sum is ≤3 since both shifted nonnegative kernels average to one on the grid.

The sine response as a function of slope has all derivatives bounded by one. Taylor expansion at zero through degree m becomes a trigonometric polynomial of degree ≤m after cosine substitution. Hence synthesis error ≤4 A^(m+1)/(m+1)! uniformly including endpoints. Use the same two intercepts and signed sampling with W≤96/31. In FRS2 replace 3/32768 by this error and 40/31 by 96/31. Choosing the least m with error ≤N^(−1/2) and ε≤N^(−1/2) yields O(1/N) risk for N shots per stream using ≤6m settings. Since at least half the factorial factors are ≥(m+1)/2, m=O(log N/log log N) suffices asymptotically. FCL3 supplies the matching risk rate. This is an upper bound on menu growth, not a lower bound of the same order. Digital sampling and coefficient arithmetic are idealized.

## FRS4 · CONDITIONAL · Reset and latency

For a phase actuator with bounded velocity and acceleration, subtract the common π/2 offset. At aperture boundaries the command magnitude is ≤3/4 and speed ≤1/(2L) for either menu. Return to zero phase and speed over 4L, wait until the next choice is available, then reverse such a segment with the appropriate reversed endpoint velocity to reach the next start over 4L. Specifically from phase p and velocity v use

    p(1−3s²+2s³) + 4Lv s(1−s)²,   s in [0,1].

The two basis derivatives have absolute bounds 3/2 and 1, second derivatives 6 and 4. Therefore peak speed ≤25/(32L) and acceleration ≤25/(32L²) almost everywhere, including the linear apertures. The joins are continuously differentiable. If readout and decision latency from aperture end is at most H, center spacing 6L+max(4L,H) suffices. Assume reset during inactive time does not affect the next input or the reference phase.

For the ten-setting menu a speed cap below 1/(2L) cannot track an extreme ramp exactly, or below (1/2−ε)/L within tolerance, by endpoint displacement. A change from +1/(2L) to −1/(2L) over a gap g requires peak acceleration at least 1/(Lg) for exact tracking by integration. These are necessary bounds for the specified waveform class. The construction does not enforce strict Fourier bandwidth, finite jerk, or a material-specific coupler transfer function.

## OPEN

Test a specified causal filter and electronic coupling against the phase tolerance and reset schedule. Determine whether the unrestricted envelope ambiguity persists under that filter and whether sparse capture permits comparable rates. No experimental validation or fivefold gain follows.
