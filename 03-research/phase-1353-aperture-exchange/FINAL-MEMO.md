# CLOSED · Positive-band loading of a collective exchange analyzer

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Retain the three input rails, three orbital labels per rail, x, and block twirl of [CX1351](../phase-1351-collective-exchange/FINAL-MEMO.md). Encode labels in separate coherent chiral lines before capture (nine lines in parallel). They are logical labels, not three frequencies demultiplexed instantaneously from a single wire. Each input rail contains one excess electron coherent across its labels. Assume independent fresh blocks and the stored-mode operations of [EN1352](../phase-1352-exchange-network/FINAL-MEMO.md), including the auxiliary charge interaction. The receiver reports zero if the final particle total differs from three. All blocks enter the denominator.

## AE1353A · PROVED · Transfer in a specified Markov capture model

Use ℏ=1, the [AT1284](../phase-1284-aperture-transfer/FINAL-MEMO.md) chiral Markov capture equation, and the unitary positive-sign frequency transform. For time 0≤t≤T choose

g(t)=√(8/(3T)) sin²(πt/T) exp(−iω₀t),   ω₀=2b,   bT=1000,

zero outside. With P the projection onto [ω₀−b,ω₀+b] write p=‖Pg‖². The normalized positive-energy input mode in each line is Pg/√p times a line-dependent dispersive phase exp(iφ(ω)). The packet has infinite temporal tails. Removing the carrier leaves a continuous first derivative vanishing at both ends. The squared norm of the weak second derivative is (2π/T)⁴/3 by integrating the cosine squared. Parseval gives 1−p≤τ=(2π)⁴/(3(bT)⁴). The positive spectral lower endpoint is b.

Take capture strength η=0.998 and h(t)=√η g(t)/√D(t) with D=1−η+η∫₀ᵗ|g|². The empty stored mode obeys d' = −|h|²d/2 + h* Ψ. Multiplying by √D and integrating gives d(T)=√(1−η)d(0)+√η a(g). This is a model assumption about the chiral field and coupling. With G=√(8/(3T)) and q=1−η the peak is bounded by G/√q and slew by G(π/T+ω₀)/√q+G³/(2q^(3/2)). Both vanish at the endpoints. This prices finite duration and slope, not a hard control bandwidth.

Within the positive band all modes orthogonal to the prepared mode are empty. Outside the band take independent gauge-invariant quasifree reservoirs per line, with covariance a positive contraction, for example Fermi occupation at any temperature. Assume no cross correlations with the prepared modes. In particular a hot reservoir does not automatically prepare the required empty in-band complement.

The stored signal amplitude in a line is α=√(ηp) times the weighted average of exp(iφ) under normalized |Pg|², up to a consistent conjugation convention. The complementary normalized annihilator has occupation at most ητ/(1−|α|²)≤τ/q, since only the outside-band part contributes. The nine complementary modes are independent and number diagonal. Replacing them by vacuum changes the record in total variation by at most 9τ/q via their nonvacuum probability. This argument precedes the interacting charge detector and needs no quasifree assumption on its output.

## AE1353B · PROVED · Direct moment bound with unequal capture

Assume after common compensation in each rail the residual phase satisfies |φ|≤a=0.04 radians across each band. For instance a delay error Δt and quadratic spectral phase coefficient β/2 obey this if b|Δt|+b²|β|/2≤a after carrier alignment. The amplitude has argument within ±a and squared modulus at least s=η(1−τ)(1−a²/2)² by the real part bound.

In the vacuum comparison the unnormalized surviving state in rail i is R_i=D_i σ D_i* with D_i the diagonal of amplitudes. Its trace is between s and one. The entire three-particle branch is the product of these matrices before the common diagonal twirl, which commutes with A. Losing any electron in this comparison gives the declared zero score because the ideal network preserves total signal number including already counted particles. No nondestructive herald is needed.

For a term H_ij of CX1351B the surviving expectation is the sum over gap-two edges of the squared coherence times the real part of α_{ij₁} conjugate(α_{ij₂}) conjugate(α_{jj₁}) α_{jj₂}, times the remaining rail trace (j₁,j₂ denote the edge labels). The relative phase can reach 4a if the individual residuals are merely bounded separately. Accordingly impose also the within-rail edge condition |arg α_{ij₁}−arg α_{ij₂}|≤a. A sufficient joint input condition is a common phase interval of width a per rail across both labels of every edge, for example residuals in [−a/2,a/2] across all three lines. Then the product has phase at most 2a and the full mean lies between gx and x, g=s³(1−2a²).

For the second moment the same-edge contribution is bounded by 1/9 since diagonal entries only decrease. For distinct edges of the three-rail triangle, trace out the two private rails. The resulting matrices on the shared rail have entries R_i/2 on gap-two positions and zero elsewhere. Taking absolute values term by term in the trace of their product against the shared state bounds it by the same expression with all entries replaced by |σ_{jk}|. The computation in CX1351B therefore gives J=x_max(2/3+1/32)/4. The second moment of the averaged score is at most V=(1/9+2J)/3, using three diagonal and six ordered off-diagonal contributions.

## AE1353C · PROVED · A finite unconditional certificate

Allow additional independent-block record TV error at most 10⁻⁵ for the complete stored network including incomplete inputs. Cap all scores to [−1/3,1/3]. Set ε=9τ/q+10⁻⁵ and B=(1−g)x_max. The mean for each block is in [x−B−ε,x+ε], and variance ≤V+ε by the second moment and bounded score. The [check](checks/local.py) uses the looser V+x_max²+ε. It gives g≥0.986084 and ε≤0.000012342.

Use 66666 independent blocks and the midpoint m and half-width d=5/2048 of the promised interval. Decide high when the sample average exceeds m−B/2 and low otherwise. Report m±(d−t)/2 according to this decision. When |x−m|≤t either report has error ≤(d+t)/2. Else failure requires a one-sided deviation of at least u=t−B/2−ε. The centered bound 2/3 and exponential-series argument of ER1350B's companion ER1350C give probability at most

exp(−66666 u²/(2(V+x_max²+ε+2u/9))).

The first attempted t=0.00237 had exponent between 4.547 and 4.548, insufficient for this bound. Post-inspection t=0.00240 gives exponent above 4.666. The rational Taylor certificate proves failure probability below 1 percent and radius 6197/2560000, about 0.85 percent smaller than d. This small improvement concerns reference calibration only. It uses 199998 excess electrons plus the meter resources, essentially the entire previous budget. The ideal pair obstruction still applies to any independent-pair diagonal twirl followed only by parameter-independent processing.

## AE1353D · NO-GO · Survival alone cannot certify transfer

Allow a constant phase π on the middle label in one rail only. All capture probabilities are unchanged. With otherwise identical real amplitudes the two pair contributions involving that rail reverse sign and the third stays positive. The vacuum-comparison mean becomes −|α|⁶ x/3 instead of |α|⁶ x. Controls of transmitted intensity cannot establish the phase bound. Since every contribution contains the same common diagonal phases and their conjugates, the common twirl does not cure this mismatch.

## OPEN

Calibrate relative transfer phases without sacrificing the confidence budget. The marker energy shifts, coherent storage, interaction fidelity, thermal preparation, gate bandwidth and feedback latency remain physical assumptions. No claim of implementation, novelty or gate closure.
