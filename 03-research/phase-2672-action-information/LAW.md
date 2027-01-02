# An information budget for coherent exchange during capture
## Record check
[OE2671](../phase-2671-overlap-exchange/LAW.md), [CR2669](../phase-2669-complex-rival/LAW.md), [AR2667](../phase-2667-absolute-risk/LAW.md), [GS](bibliography/). Reopen 2671-5 for statistical risk instead of exact simulation. Priority open.

## AI2672A · CONDITIONAL · Comparison
Keep OE2671A including half-filled independent resets, real undriven signal contractions on the symmetrically tapered code, real output rotations, the shared Markov port and the sharp or cold addition model. Cap ∫|J|dt by A on every history in each copy, including all concurrent hopping. Keep the peak and derivative limits. The fixed reflected-band receiver uses zero hopping. The signal side may change all settings between independent attempts and use the whole two-bit law. Grant it known response. Only classical information survives between copies. Standards do not carry the unknown target. There is no extra coherent port, complex envelope or detuning. The restriction to signal contractions is essential. Use ε=10⁻¹⁰ and b=0.3.

## AI2672B · PROVED · Root-probability displacement
For any incident state and fixed program, the Euclidean distance between square-root word probability vectors with and without hopping is at most A. For a discrete sequence of hopping kicks of areas α interspersed with passive capture, the generator a₁* a₂+a₂* a₁ has norm one on the two-level Fock space: zero on empty and full, Pauli X on single occupation. Each kick changes the joint state vector by at most |α| in norm, even with spectators. Purify the input, telescope the unitary products and use reverse triangle inequality on each orthogonal word component. Summing squared component differences gives the assertion.

For clarity this limit also holds for a sea without a full-field density matrix. Divide time into cells. Apply the exact zero-drive capture on each cell followed by a kick of area ∫cell J. Each cell map from levels and cell field to levels has orthonormal rows by OE2671B and extends to a one-particle unitary using only the finite span of its field rows and levels. Restrict the input to this finite CAR space for the kick proof. As mesh δ tends to zero the homogeneous step differs from the true propagator by O(δ_cell²) by the integral equation, since both have identical first-order integrals and uniformly bounded generators. Contractions give accumulated O(δ) error on a fixed aperture. Within a cell the remaining partial propagation differs by O(δ) by boundedness. Multiplying by the bounded capture vector gives O(δ) field-row error in L² over the fixed interval. CAR norm continuity of the output polynomials and continuity of square roots complete the limit.

## AI2672C · PROVED · Directional Fisher ceiling
At center choose any real unit coordinate direction v. The incident derivative i(|v〉〈e₀|−|e₀〉〈v|) has eigenrays (e₀±i v)/√2 with eigenvalues ±1. Their acceptance probability d₁ is common since blocking is real in frequency. Denote the two conditional output laws by Q±. The center acceptance d₀≥1−ε. The derivative of the conditional word law is (d₁/d₀)(Q₊−Q₋) and the central law dominates d₁(Q₊+Q₋)/(3d₀) by the center mixture. At zero action these rays are indistinguishable: the real even signal rows and their blocked images in frequency are real, so the antisymmetric imaginary difference changes neither individual means nor the real adjugate pairing of SQ2668B. This also holds after real output mixing.

By B and the triangle inequality the root distance between Q± is at most 2A. Therefore the directional Fisher information is at most

    (3d₁/d₀) Σ (Q₊−Q₋)²/(Q₊+Q₋) ≤ 24 A²/(1−ε) = C.

Use (√x+√y)²≤2(x+y), omitting null words. Acceptance itself is constant on the disk. This bound is uniform over settings and adaptive histories.

## AI2672D · PROVED · Biased minimax converse
Every conditional probability is affine on the disk and nonnegative even out to radius 1/3 by positivity of the incident matrix there. Thus write p(θ)=p₀(1+g·θ), ||g||≤3, omitting identically zero outcomes. Put M(θ)=I−θθᵀ/b². For g nonzero, ||Mg||²/||g||²≤1−(g·θ)² since 1/b²≥||g||². Hence ||Mg||²/(1+g·θ)≤2||g||². By C the trace of the center Fisher matrix is ≤2C. Thus the conditional expectation of the squared M-weighted score at θ is ≤4C. Conditional scores have mean zero so their cross terms vanish along the adaptive tree. For N attempts and full score Z the bound is 4NC.

Use the uniform disk prior and G=MZ+div M with row divergence −3θ/b². Integration by parts on the disk gives E[(estimate−θ)·G]=E tr M=3/2 because M kills the boundary normal. Indeed differentiate each likelihood times its corresponding matrix row and integrate against the component error. Policies are fixed conditional on history and independent random seeds. Scores are bounded on this smaller disk, and projecting estimates into the disk can only improve risk. The divergence contributes 9/(2b²) to E||G||² and has zero cross term with Z. Cauchy–Schwarz yields the worst expected squared Euclidean error floor

    (9/4) / [9/(2b²)+96 N A²/(1−ε)].

This is a continuous prior bound and permits bias. It need not be tight at zero action.

## AI2672E · PROVED · Sea calibration
CR2669C gives per-word component slope error ≤16/50000 from the ideal four-word law. The signed parity slope is ideally 0.64 I. Its symmetric floor exceeds m=0.636 after subtracting eight times that word error. Apply SQ2668D with this stronger projection floor, unchanged 99998 accepted slots and two retries. The fitted worst RMS is below 0.046 by F.

For a separate local comparison use 50000 attempts per setting, uniformly permuting 22500 signals, 22500 centers and 1250 per signed coordinate standard. Failures are recorded without retry. At zero the parity mean slope row gives a Fisher lower bound by its outer product, since variance is at most one. The acceptance factor is at least 1−ε. Under common nuisance derivatives on signal and center slots, AR2667B gives efficient design-averaged Fisher at least N(1−ε)0.9 m² I/8. This grants signed pilots and does not assert finite-sample attainment. The competitor has at most NC I even with all controls calibrated for free.

## AI2672F · NUMERICAL · Verdict
[Arithmetic](checks/), [scaled floors](experiments/control.txt). At N=100000 and A=0.005 the signal worst RMS exceeds 0.088 versus sea below 0.046. The separate local information factor exceeds 75 at this cap and 2 at A=0.03. At 0.03 the risk floor no longer establishes risk separation. These are conditional comparisons in the scaled apparatus. The action cap has not been established for a device. The proof cannot cover other free quadratures, arbitrary real off-code probes or architectures accumulating coherent action across copies. No universal advantage or hardware verdict follows.
