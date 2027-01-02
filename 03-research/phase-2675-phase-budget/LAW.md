# A frame-independent action bound for passive collectors
## Record check
[TP2674](../phase-2674-tunnel-phase/LAW.md), [CB2673](../phase-2673-cascade-budget/LAW.md), [AI2672](../phase-2672-action-information/LAW.md), [GS](bibliography/). Reopen 2674-3 with combined hopping, level and barrier control. Priority open.

## PB2675A · CONDITIONAL · What is free
Use the independent packet disk and accepted preparation model of AI2672. Measure occupations without further coherent mixing. Use the CB2673 passive line with one or two collectors. In laboratory time let the additional Hamiltonian be ℏ times the number-conserving second quantization of a Hermitian matrix H(t), integrable on the common control period. The passive channel, including its induced real cascade rotation, is part of the reference plant. Each signed real reference envelope f_i has its own local clock t_i=t−delay_i. Write the physical coupling as k_i=f_i exp(iφ_i), with absolutely continuous phase representatives, including across dark intervals. Real signs belong to f_i. For the signal benchmark admit only decompositions whose real reference produces real even field rows in retarded time, as in CB2673. A common linear phase νt_i is allowed in the zero-cost comparison. It keeps the reference blind by TP2674E. This is a mathematical reference for a bound, not a promise that every carrier shift is experimentally free.

## PB2675B · PROVED · Joint cost
Let D=diag(exp(iφ_i)), G=D*HD+diag(φ′_i). For each admitted lift define

    A = (1/2) inf_ν ∫ ||G(t)−νI||₁ dt,

where the norm is the sum of singular values. Take the infimum over admitted real profiles and lifts, with infinite cost if none exist. More generally the formula may be evaluated relative to a specified profile, without claiming blindness. This is dimensionless action, not electrical energy.

Under c=R c′ with R=diag(exp(iχ_i)), k becomes R* k, H becomes R*HR+diag(χ′_i), and D becomes R*D. Thus G is unchanged, and lifts correspond bijectively. Noise rephasings preserve the independent diagonal Markov noise, and final occupations are invariant. To compare with the blind carrier use R=diag(exp(i(φ_i−νt_i))). In this frame the couplings equal f_i exp(iνt_i) and the additional matrix is unitarily equivalent at each instant to G−νI. The many-body generator has eigenvalues given by subset sums of those single-particle eigenvalues. Its spectral diameter equals their absolute sum. Subtracting the midpoint scalar, which costs no observable change, gives exactly half that diameter in operator norm. This argument uses laboratory time for perturbations even with propagation delay.

For fixed lift a minimizing ν is any median of all eigenvalues pooled with time measure and multiplicity. The left and right derivatives of the convex integral count masses below and above the trial value, with ties assigned to the corresponding side. For two collectors the eigenvalues are (g₁+g₂)/2 ± √(((g₁−g₂)/2)²+|H₁₂|²), where g_i=H_ii+φ′_i. In particular pure hopping costs ∫|H₁₂|. A detuning canceling φ′ costs zero in the absence of hopping. A frame change alone cannot lower the price. No invariance under physically changing the reference plant is asserted.

## PB2675C · PROVED · From action to information
Fix any real unit disk direction and use the two derivative eigenrays of AI2672C. Let h₀ be the Euclidean separation of their vectors of square-root probabilities under a chosen reference and a its comparison action before taking infima. The two driven root vectors differ by at most h₀+2a by AI2672B or its laboratory interaction-picture version CB2673D. Thus the center directional Fisher is at most

    min(6,6(h₀+2a)²)/(1−ε),  ε=10⁻¹⁰.

The second term follows by the same positive mixture calculation as AI2672C. The first uses (Q₊−Q₋)²/(Q₊+Q₋)≤Q₊+Q₋ directly. An environment-sensitive reference can already have h₀>0. In the blind class all h₀ vanish, so the bound is 24 min(A²,1/4)/(1−ε) by approximation of the infimum. The claim concerns the conditional measurement law, not preparation variance.

## PB2675D · PROVED · Adaptive total resource
For every history require the sum over attempts of min(A_i²,1/4) to be at most B. Each conditional likelihood is affine in the disk coordinates; actions refer to the actual conditional program. Apply AI2672D's weighted divergence proof conditional on past history, then sum the conditional score variances. The pathwise cap gives

    worst squared error ≥ (9/4) / [9/(2b²)+96 B/(1−ε)].

The same proof permits a uniform bound on expected summed cost at every parameter. In particular B may be replaced by the sum of squares or by half the sum of actions since min(x²,1/4)≤x/2. A low mean alone cannot justify replacing the sum of squares by N times squared mean. This covers deterministic barriers, unknown fixed apparatus granted to the estimator and adaptive settings, with only classical carryover.

## PB2675E · NUMERICAL · Necessary comparisons
[Checks](checks/), [results](experiments/control.txt). At b=0.3 and 100000 attempts, attaining RMS ≤0.046 uniformly requires a worst-history capped sum above 10.5, hence an absolute action budget above 21 and RMS action above 0.0102 in the blind-reference class. These are necessary budget limits, not a feasible pulse or the exact optimum. If RMS action is at most 0.005, worst RMS exceeds 0.088. The nominal sea protocol has a paid bound below 0.046 by AI2672E with no extra Hamiltonian in CB2673's compensated plant. Its reference itself senses the signal, so the blind bound does not apply to it.

## PB2675F · NO-GO · Cost is not sufficient
For the single collector in TP2674, the signed scalar obtained by extracting the polynomial phase gives a real even effective reference row. Its nonzero support is dense in the aperture, so two continuous phase lifts differing by integer multiples of π there differ by one constant globally. With H=0, the derivative is odd, a median is zero and the cost is half the total variation. By TP2674C it is below 2.22 and above π/2: on the positive half by t=k₀π/2 the polynomial has turned from its initial quadrant to a purely imaginary direction of opposite imaginary sign. This program is informative.

For a blind control take a real even nonzero target row with dense support and impose instead φ(t)=λt³ on the symmetric aperture. The field row is Hermitian under time reversal, so its spectrum is real and the occupation is blind to all imaginary disk directions. Its cost is |λ| times half the integrated absolute deviation of 3t² from its median, a finite strictly positive coefficient. Choose λ to match the preceding action exactly. Scale the target amplitude down if needed to respect the amplitude and slew caps; the phase cost is unchanged. Thus equal cost does not determine information. The example is a comparison of action alone, not equal captured intensity. A universal equality between this cost and recoverable information is excluded.
