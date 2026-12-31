# Equal logical experiments with different passive optima
## Record check
[Design](DESIGN.md), [screen](bibliography/), [LE1463B](../phase-1463-late-exchange/FINAL-MEMO.md), [CR1599D](../phase-1599-common-recovery/FINAL-MEMO.md), [FA1903A–C](../phase-1903-filled-aperture/LAW.md). Reopen 1903-1 and 1903-5 with dependent dot occupations. One preparation, no dot word disclosed, and the same loading law for all input phases and the center.

## CP1904A · PROVED · Change the blind sector only
Use the two-electron disk on A=12 and B=34 of FA1903. Denote the complementary pairs of words by L=(12,34), U=(13,24), V=(14,23). Use the four independent Fermi complements and dot capture coefficients of CR1599D. Write t=0.9, h for the spectator offset before dot loading, d for the dot intensity and m₀=(0.05−h)/d. The dot distribution starts as independent Bernoulli(m₀). Add ξ to each exact word in U and subtract ξ from each exact word in V, |ξ|≤0.01. This is positive since 1/2≤m₀≤5/7. Marginals do not change. The input is independent of this distribution.

For a source word J in L and dot word W the site probabilities are t J_i+h+d W_i conditionally independent (bits indexed by i). The center law averages over the two J. Its generating polynomial in occupation variables z_i is the expectation of Π[1+(z_i−1)(t J_i+h+d W_i)]. The signed change from independent loading is exactly

    ξ d² (z₁−z₂)(z₃−z₄).

Indeed terms of orders zero and one in W cancel, higher than two vanish on the perturbation, and the two unused base probabilities coincide within each source half. In each half the alternating difference (z_i−1)[1+b(z_j−1)]−(z_j−1)[1+b(z_i−1)] is z_i−z_j. Thus only the four cross words change. Independent gauge symmetry as in FA1903 leaves the sole disk coherence c(θ₁−iθ₂)/2 with c=t². The one-body matrix is I/2 throughout. With α=0.95², β=0.05² the three total word-pair masses are

    p=α²+β²,      u=2αβ+2ξd²,      v=2αβ−2ξd²,

equally split within each pair. The full accessible family is the same logical experiment with a fixed blind remainder for each loading. For known laws, either family converts to the other by leaving L intact and replacing the remainder. The full states need not coincide. The loading is a classical diagonal mixture, not evidence of contextuality.

## CP1904B · PROVED · All passive networks
The next bound applies generally to nonnegative pair masses with p≥c>0, complementary equality and no other signal. Use FA1903 passive optics with vacuum extensions and full counting, including random settings. For a refined outcome let a,b be its amplitudes on A,B and let z=|ab|. Absorb the effect weight into the amplitudes. Write U',V' for the products of absolute amplitudes in the two cross pairs. The four-mode wedge identity gives z≤U'+V' by the triangle inequality. Its center probability μ is at least pz+uU'+vV' by the arithmetic-geometric mean inequality. Outcomes outside charge two are blind. The slope vector has length c z. Summing z over outcomes gives at most one by Schwarz on the two normalized columns.

For z>0 choose λ=U'/(U'+V'). Then

    μ/z ≥ p+λu+(1−λ)v.

Define F_r(b)=b J(cr/b) and G(b)=c²/b using [AR1901B](../phase-1901-aperture-recovery/LAW.md). Both are decreasing and strictly convex for r>0, b≥c by the positive even series for J, with G independent of r. A record's phase-averaged relative entropy to the center is Σ z F_r(μ/z) and its center Fisher trace is Σ z G(μ/z). Consequently the worst-phase entropy and trace are bounded by F_r(p+min(u,v)) and G(p+min(u,v)) respectively. Classical coarsening cannot improve either. The same reasoning applies to continuous randomized settings by integration.

For the U option mix rails (1,4) and (2,3) on balanced splitters. One click per splitter selects the span of L and U. Every informative sign word has center mass (p+u)/4 and slope length c/4. The V option mixes (1,3) and (2,4) instead. Uniform phase choice attains the respective bounds, with the setting recorded. When u≠v the optimal option therefore changes with the sign of ξ. The radial trace proof in FA1903C gives unchanged minimax classical reconstruction error r(1−c/2)/2 with a pure signed decoder. The unrestricted classical entropy optimum F_r(p) is also unchanged. At nonzero ξ the optimal passive entropy strictly improves over independent loading at fixed p,c, although the wrong pairing performs worse.

## CP1904C · PROVED · Commitment before the sign is known
Fix |ξ|>0 and let b_±=p+2αβ±2|ξ|d². The receiver cannot condition on the sign. For either objective function f=F_r or G the optimal worst-sign value is

    [f(b₊)+f(b₋)]/2.

Indeed refine any common network choice and average the two signs of loading with equal probabilities. Its z and λ in B do not change. Convexity bounds each contribution by z times the chord between the endpoints, evaluated at the corresponding mixture weight. The weights exchange under sign reversal, so the average is at most the displayed value. For entropy the additional uniform phase average bounds the minimum. Randomly select each of the two pairings with probability one half and retain the choice. The resulting value is constant in sign and, for uniform axes, in phase. Strict convexity gives a strict gain over f((b₊+b₋)/2), smaller than the known-sign gain. If the uncertainty set includes zero the robust optimum instead equals the independent value by the same design and Jensen.

Here Fisher information treats the loading as fixed. At the center the phase score is odd within informative signs while the loading score is even, giving zero cross Fisher block for the paired protocol. Even if the center in the entropy comparison may use a different loading parameter, the lower bound survives: conditional signs at the center are uniform at every loading. The KL chain rule adds a nonnegative flag divergence minimized at the actual loading. The upper bound still follows by choosing the actual loading. This is not a finite-sample calibration guarantee.

## CP1904D · NUMERICAL · Scale and controls
The [script](checks/control.py) enumerates the diagonal probabilities for a nominal algebraic coefficient pair d=3/40, h=1/250 within the scalar ranges. It verifies signs, unchanged masses, and both Fisher comparisons at |ξ|=1/100. [Output](experiments/control.txt). These coefficients are not a measured temperature or a claim that one specific taper realizes both exactly. The formulas hold over the stated physical coefficient range. The small change at this control does not meet the macroscopic gain gate.
