# CLOSED · A tapered signal-plane receiver dominates the nominal science experiment

## Record check

[1007](../phase-1007-fixed-bin-monitor/FINAL-MEMO.md) route 1007-2 reopens for matched controls. [738](../phase-738-matched-plane-risk/FINAL-MEMO.md) used a different source and risk. Here the family is [999](../phase-999-aperture-phase-ceiling/FINAL-MEMO.md) and the comparison is by exact simulation. [Design](DESIGN.md), [sources](bibliography/), [certificate](checks/plane.py), [receipt](experiments/plane.txt). A preliminary scan varied taper powers 4,6,8 and divisors 100,200,400,800. The selected design was subsequently enclosed using rational bounds. An initial scan mixed floats with rational arguments and failed before comparison. The certificate uses fractions throughout.

## MPO1 · PROVED · Common experiment and competing design

Consider the nominal stationary subexperiment of FBM4. Keep duration 12, 100000 trials, known source templates and unknown continuous θ in [−1,1], exact waveforms in monitor coordinates, zero timing offset and vacuum science background. The carrier is fixed. Keep unknown constant efficiency η in [0.8,1], unknown common handedness h and the same separate orientation feed. Monitor both designs with the same 1024 trials, fixed bins, noise, rounding and reset. Retain 800 orientation trials and 98176 science and blank trials in balanced blocks for the Fisher test, allowing independent science sign choices for the simulation test. Use all records, even on monitor rejection, for this comparison of statistical experiments. If a particular decoder abstains, reproduce its stopping decision on its simulated record. No claim of equal conditional experiments after selection.

Let U(y), V(y) be the cosine transforms of the unnormalized u₀,v₀ of APC999B at argument 6y on [−1,1] in frequency. In the carrier frame use the two real envelope components

    a(y)=(1−y⁶)³ U(y),    b(y)=(1−y⁶)³ V(y)/100.

Use a±ib with the same normalization √(q/(6S)), q=3/4, S=∫(a²+b²). These are linear combinations of the two exact time-domain signal templates with one common real gate. Thus this is a tapered signal-plane strategy. We do not claim that multiplication by the gate preserves the literal untapered span. Both designs can choose their smooth waveform subject to identical caps. No additional carrier, counter, coherent source pilot, memory or field access is used. The orientation commands are unchanged.

## MPO2 · PROVED · Physical bounds and contrasts

For each design put X=∫Ua, Y=∫Ub, Z=∫Va, W=∫Vb, N=∫u₀² and M=∫v₀². Set

    H=(X²+Y²)/N+(Z²+W²)/M,   k=2(XW−YZ)/(√(NM) H).

By the overlap expansion of [1001](../phase-1001-blank-calibrated-coherence/FINAL-MEMO.md) the sign j science probability is p_j=η C(1+j h k θ) where C=6q H/(4π S). Blank probabilities vanish. The exact enclosures are

| Design | H/S | k² |
|---|---|---|
| FBM4 | (0.629,0.630) | (0.127,0.128) |
| Tapered plane | (0.861,0.862) | (0.204,0.205) |

Both determinants are positive. For reproducibility the program integrates the degree-39 cosine expansion with the original polynomial spectra. The two L¹ norms are bounded by 2 and 310 by Cauchy–Schwarz. Each transform error is below 10⁻¹² by the Taylor remainder. For time derivatives of order m=0,1,2 before tapering it is bounded by 310·6^(40−m)/(40−m)! <10⁻¹⁰, by differentiating the truncated series and applying the real Taylor bound. The taper has absolute value ≤1 and first two time derivatives bounded by 3 and 9 (differentiate the three factors). Hence after multiplication the sum of the component errors for each derivative is below 10⁻⁸. In the overlap integrals both transform errors are below 10⁻¹², the profiles have absolute values below 13 for either design and the transforms below 311. The length-two product rule for errors gives absolute errors below 10⁻⁸ in X,Y,Z,W and S. The code propagates these bounds before division.

For the new design the polynomial approximants to the sum of component absolute values are bounded by 2 for each time derivative through order two. On each eighth of [0,1] the program converts each polynomial to Bernstein coefficients by the binomial formula and uses the convex combination bound on paired coefficients. Parity supplies the other half. Since S>1 and √(q/6)<0.36, even including remainders the normalized components have combined absolute bound below 0.73 for each derivative. Thus [1003](../phase-1003-physical-transfer-envelope/FINAL-MEMO.md) PTE2 applies within the same baseband amplitude 19 and slew 130. The coupling tables require no extra measured values. They can be computed to step accuracy by the same midpoint rule as FBM1, enclosing U,V and the normalization primitive by converging Taylor polynomials, then enclosing the positive inverse square root by bisection. The denominator is bounded below by 1/4 before taking the square root. Nominal table rounding is parameter independent.

## MPO3 · PROVED · Exact decision order

Use subscripts p for the tapered plane and f for FBM4. The enclosures imply C_p>C_f and k_p>k_f>0. Consider the candidate rule that would randomly swap the two labels with probability (1−k_f/k_p)/2. A mixture of entire swaps would correlate the two outputs. The failure is visible in the double-click cell.

First independently thin both clicks with retention C_f/C_p. Write A=η C_f and x=A h k_p θ. The two probabilities are A±x. To simulate independent probabilities A±r x with r=k_f/k_p one must increase the double-click probability by (1−r²)x². Label mixing alone does not do so. Accordingly the exact comparison below uses **independently randomized command labels before acquisition**, one per requested FBM4 science slot. Each requested j is executed as j with probability (1+r)/2 and as −j otherwise. Discard the randomized label, then thin the click as above. The resulting marginal is η C_f(1+j h k_f θ). Independent coins and fresh preparations give the full product law. This policy keeps the same numbers of science trials, blanks and monitored settings, with balanced signs in expectation. It requires freedom to choose the sign independently per slot. If exact balance is mandated the simulation argument does not apply.

The unchanged orientation record is copied. Nominal monitor data in the two designs have known distributions independent of θ,η,h in the monitor frame, so one may sample the FBM4 monitor law independently for the simulated decoder. The real monitor allocation is still charged. The simulation is a mathematical decision kernel and uses no unknown nuisance parameter. Consequently an admissible randomized tapered-plane design matches any FBM4 decision rule for the whole continuous family in this subexperiment. For an exactly balanced schedule the following separate information comparison applies.

## MPO4 · PROVED · Strict balanced local comparison

At θ=0, fixed handedness and interior unknown efficiency, the per-science-shot Fisher information averaged across balanced signs is ηC k²/(1−ηC). The cross score with η cancels since the probability derivatives in θ have opposite signs and the efficiency derivatives agree. The independent orientation stage supplies no θ score. Thus this is also the efficient information for local estimation with unknown η. The discrete sign is held fixed for local derivatives, not assumed learned without error for global decisions. The ratio plane to FBM4 exceeds

    (861·204)/(630·128) > 2.17,

since the complementary-probability factor further helps the plane. The trial ratio is unchanged including calibration. This rules out uniform Fisher superiority of FBM4 over the matched class even under exact balance. The ratio does not imply the same factor for finite-sample risk.

## NO-GO · Limits of the comparison

Separate marginal blindness survives. A uniform advantage of the fixed-bin science design over all tapered signal-plane designs does not. The calibration advances remain useful but do not certify a many-body advantage. A fixed paired swap was rejected because of the second-order term above. Unknown nonvacuum backgrounds, drift and off-nominal plants can break the simulation. In particular thinning an unknown additive offset also thins its mean. Next seek a genuinely background-dependent gain against optimized plane controls with the same nuisance and aperture. Independent priority review pending.
