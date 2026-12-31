# CLOSED · Finite capacity forces leakage even with flat responses

## Record check

[Design](DESIGN.md), [screen](bibliography/), [AR1259](../phase-1259-adaptive-reset-leakage/FINAL-MEMO.md), [RW1258](../phase-1258-reset-width-converse/FINAL-MEMO.md). Retain the invariant instrument, translated sine reference and irreversible bit marginal of those records. Fix flags and independent seed. The response at each common history is any nondecreasing function of pre-emission charge, including step functions. No derivative condition. The earlier adjacent slope bound can vanish. We instead compare distant inputs and sum the cost along paths.

## FR1260A · PROVED · Uniform separation

Take n survivors, W≤K√n, low input (q,J), high (q+b,J−b), both feasible, J/n in [1/4,3/4], β√n≤b≤L√n with fixed positive β,L,K. Total variation between discharge words through m=floor(n/2) is bounded below uniformly for sufficiently large n by a positive constant depending only on these three parameters.

Mix the inputs equally, with identity B in {0,1}, high indexed by 1. Write R_i for initial charge plus the first i bits of a uniform weight string, Y_i for cumulative emissions, F_i for their full history. Then 0≤R_i−Y_i≤W. Given past and R_{i−1}, the increment has probability (q+J−R_{i−1})/(n−i+1). Thus AR1259A applies unchanged to separated initial points by the same nonnegative minors. Given the past, both u(Z)=P(B=1|Z,past) and the discharge probability f(Z) are nondecreasing on the predictive support of Z=R_i, of diameter at most W+1.

For independent copies Z,Z' put D(g)=E|g(Z)−g(Z')|/2. For increasing functions (allowing ties)

    Cov(u,f) ≥ D(u)D(f),     Cov(Z,g) ≤ (W+1)D(g).

Indeed expand each function in upper thresholds with nonnegative increments. Two nested thresholds of probabilities a≤c have covariance a(1−c)≥a(1−a)c(1−c), and D adds linearly with threshold values a(1−a). The second bound follows by independent differencing.

Let π_i=P(B=1|F_i), V=E(π_m−1/2)²≤TV/4 since E|π_m−1/2|=TV/2. For j=0,1 write r_{ji}=q+jb+i(J−jb)/n and μ_{ji}=E[R_i|B=j,F_i]. Stop at the first posterior outside [1/4,3/4] or either absolute mean deviation ≥b/8, capped at m. Count breaches at m as exits. Missing branches already trigger posterior exit. The processes

    M_{ji}=E[1{B=j}(R_i−r_{ji})|F_i]/(1−i/n)

are zero-start martingales through m. The bridge transition multiplies each previous centered mean by (n−i)/(n−i+1) before observing the next bit.

On a step up to and including stopping, predictive deviations are therefore at most b/8 and predictive means differ by at least b/4. With all covariances conditional on the past, π=π_{i−1}, and C=Cov(u,f),

    Cov(Z,u) ≥ 3b/64,    Cov(Z,f) ≤ 64(W+1)² C/(3b).

The latter covariance dominates each branch covariance weighted by its posterior because within-branch covariances and the between-branch term are nonnegative by order. The covariance of 1{B=j}(Z−r_{ji}) with the next bit equals that weighted within-branch covariance plus the predictive deviation times ±C. Hence after dividing by 1−i/n its absolute value is at most A√n C, with A=2[64(K+1)²/(3β)+L/8].

For a binary observation of predictive probability a the variance of the updated conditional expectation equals squared covariance with the bit divided by a(1−a), by regression on its two values. Deterministic steps contribute zero. The posterior uses the identical denominator and covariance C. Orthogonality of stopped increments gives E M_{jτ}²≤A²nV at the stopping time τ. Posterior exit costs probability at most 16V. Otherwise a mean exit forces |M_{jτ}|≥b/32 for some j. Thus exit probability is at most (16+2048A²/β²)V.

Under low input, X=R_m−q has hypergeometric law. With uniformly positive probability X exceeds its mean by more than W+b/8. Indeed summing the sampled bit variances with pair covariance −(J/n)(1−J/n)/(n−1) gives variance ≤n/4. Chebyshev puts at least 3/4 within √n, hence some atom there has mass ≥c/√n. The successive probability ratio

    (J−x)(m−x)/[(x+1)(n−J−m+x+1)]

is 1+O(1/√n) uniformly within (K+L/8+3)√n of mJ/n, by expansion with all factors of order n. Multiplying or inverting O(√n) ratios preserves a constant fraction of that atom throughout this band. Sum over a √n interval beyond the target. On this event Y_m>r_{0m}+b/8, forcing μ_{0m}≥Y_m and hence exit. The mixture pays at least half this probability, proving the claim. Constants can be very small for large K.

## FR1260B · PROVED · Leading risk obstruction

For fixed survival p>0, d/√N→λ in (0,∞) and W=O(√N), condition on n≥pN/2. Use b=floor(min(d,√n)/8), starting reference indices l in [d/4,d/2] plus the known common translation, and J in [n/2,n/2+√n/4]. For each starting pair walk b edges increasing l and decreasing J. Endpoint root distance H=||√P−√Q||₂ dominates TV by Cauchy-Schwarz, even with the full emission word. By FR1260A, triangle and Cauchy-Schwarz the sum of squared adjacent distances along each path is at least c²/b for uniform c>0. Each edge occurs at most b times among Θ(d√n) paths, hence distinct edges contribute at least a constant times d√n/b².

Every such edge has ideal harmonic weight at least a constant times 1/(d√n). Both sine amplitudes are interior of order 1/√d and the central fair binomial masses are of order 1/√n by the same concentration and ratio argument with ratio (n−x)/(x+1). RW1258's branch norm bound therefore gives excess uniform chord risk Ω(1/n) over the unrestricted ideal even granting all classical emissions to the decoder. Averaging flags (typical probability tending to one) and independent seeds preserves Ω(1/N), with worst risk at least uniform risk. Any bounded-ratio subsequence thus prevents attaining the ideal leading coefficient. Together with [SL1257](../phase-1257-single-ladder-efficiency/FINAL-MEMO.md) this makes W/√N→∞ necessary and sufficient for attainability in this architecture.

## OPEN

The [finite check](checks/flat.py) tests the covariance step and counting ratios only. Phase-sensitive feedback may invalidate the classical bridge marginal. Test that assumption next. No conclusion about general coherent memories, universal thermodynamic ceilings or priority.
