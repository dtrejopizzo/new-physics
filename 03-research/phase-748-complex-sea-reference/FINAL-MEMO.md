# CLOSED · Two quadratures and an internal complex reference

## Record check

[747-1](../phase-747-signed-memory-algebra/FINAL-MEMO.md) leaves a pre-control phase ambiguity. [746](../phase-746-sea-calibrated-buffer/FINAL-MEMO.md) prices a scalar reference. Here the two components share one complex transfer. [Search limits](bibliography/README.md), [check](checks/complex.py), [receipt](experiments/complex.txt). The pole, taper, allocations, phase range and numerical margins are post-exploration. This is not a full priority review.

## CSR1 · PROVED · Global identification at arbitrary common phase

Keep the known continuum envelopes and smooth pole compensation of SCB1. Use a shorter edge δ=.0002 and known pole times at most .00025 aperture units. The same derivative inequalities in the check give command magnitudes below 40 and slew below 700000 in the units of SCB1. These are faster additional actuators than in phase 746. The empty memory initialization, known filled background and exact reset remain assumptions.

Write C=R₀+r x+i(D_b+s y) for the off-diagonal entry of the tapered signal compression before the write factor κ. Write B=R_b+iD_b for the corresponding sea-only entry. From SCB2 and the updated check, r,s are in (.247,.250), |B|>.034, |R₀+iD_b|<.026, |C|<.276 on the disk. In particular the untapered R_b is re−g v/2 in MPR2 notation. These bounds use the same overlap error E and real and imaginary sea errors as SCB2.

Assume an unknown common phase θ multiplies the entry before all real signed controls. Apply a trusted relative phase ψ at this stage, commuting with θ, followed by the four real settings in SMA1. The phase multiplies just one write component, so the control bounds are unchanged. The physical error must factor as this same phase before the permutations in every setting. The signed mean is Im(exp(iψ)A C) with A the unknown signed response coefficient times exp(iθ), and likewise with B for injection disabled. This holds for a fixed downstream measurement as in SMA1. Choosing ψ and ψ+π/2 gives the imaginary and real parts, respectively. Undo the known rotation to get the complex population means U=A C and V=A B. For A nonzero,

    C = B U/V,     x=(Re C−R₀)/r,     y=(Im C−D_b)/s.

This uses two settings on independent ensembles, not sharp simultaneous measurements on one electron. It identifies the entire continuous disk including unknown real coherence. The phase need not be small. Only a calibrated relative quarter-turn is needed for this identity.

## CSR2 · PROVED · Paid local information advantage with bounded phase

For quantitative statements use the [745](../phase-745-buffer-calibration/FINAL-MEMO.md) passive analyzer and contraction after the signed settings, with signed population transfer g≥.90. Thus A=η q₀ g exp(iθ). The analyzer is fixed in the imaginary basis and the real settings precede it. The half-difference second moment bounds apply unchanged by trace invariance. Both schedules below have 16 blocks, costing 94000·22+15·60·21=2086900 time units and 94000 total shots, including all sea-only pilots. They are separate experiments.

At the AIF2 operating point denote the nominal entry by C_* and γ=C_*/B. Use signal phases 0 and π/2 with 83000 and 4160 trials. Use pilot phases arg γ and arg γ+π/2 with 6500 and 340 trials (arbitrary orientation if γ=0). Each block count here is divided equally over the four signed settings. The pilot orientation is an additional known phase determined by the templates. No unknown phase enters the commands.

Let Û and V̂ be the rotated-back complex means. For the score proof freeze the true phase and consider Im(exp(−iθ)(Û−γ V̂)). The phase here is a proof coefficient, not a proposed data estimator. At the nominal point its mean is zero, its derivative in every nuisance direction including x, complex transfer and internal phase is zero, and its y derivative is η q₀ g s. For |θ|≤.05 radians, independence and the pilot rotation bound its variance by

    η [ m(1/83000+.05²/4160) + m_b |γ|²(1/6500+.05²/340) ],

with the SCB3 moment bounds at the new taper. Indeed only the sine coefficient multiplies the short quadrature. The check bounds |γ|² by the sum of squared component errors divided by the squared lower magnitude of B. As in SCB3, the resulting information ratio increases with q₀. The efficient information exceeds 1593η, versus the [TVR3](../phase-743-temporal-routing/FINAL-MEMO.md) instantaneous ceiling of 1579η, including the sea-reference convention of SCB3. The ratio is local and does not apply uniformly over all θ.

## CSR3 · PROVED · Phase-uniform risk and minimax rate

Now use 16000 signal and 78000 sea-only trials with equal quadrature allocations in each and phase origins zero. Set a=.81·.092, so |A|≥a. Define H=V̂/B and estimate C by

    Û conjugate(H)/max(|H|²,a²).

Apply the real affine inverse from CSR1 and project to the disk. For the regularized reciprocal L=conjugate(H)/max(|H|²,a²), |L|≤1/a and |AL−1|≤|H−A|/a. For |H|≥a the latter follows by division. Inside the circle, after clearing denominators the difference of squared sides has sign determined by (a²−|A|²)(a²−|H|²)≤0. Independent signal and reference blocks make the conditional noise cross term vanish. Therefore the worst squared Euclidean risk is bounded by

    [4m_s/16000 + .276² · 4m_p/(78000·.034²)] / (.247a)² < .0861,

where m_s=(.093·.46+.001)/2 and m_p=(.093·.14+.001)/2. The factor four sums two quadrature variances with half the corresponding sample size each. This is an absolute uniform bound, not a comparison with the global risk of the instantaneous class.

Scaling the two sample sizes together gives O(1/N) uniformly under the same stationary assumptions. For a matching order lower bound fix the apparatus and choose the real diameter ±h, h²=1/(N+1). Each electron is then a mixture of the same two pure real-diameter endpoints with weights (1±h)/2. Even revealing all N latent labels dominates any measurement on these independently prepared inputs: sample the corresponding states given the labels and run the original experiment. Pilot states independent of the sign do not help. The two product label laws have affinity (1−h²)^(N/2). Their equal-prior minimum squared risk is at least h² times squared affinity by completing the square and Cauchy–Schwarz as in [737](../phase-737-finite-band-risk/FINAL-MEMO.md). Thus the minimax risk is at least (N/(N+1))^N/(N+1)≥1/[e(N+1)]. This rate concerns available preparations, with fixed overhead and fixed proportions, not a sharp constant.

## CSR4 · NO-GO · Independent phase drift

If the signal and pilots have unrelated phases, the complex division retains their difference. In the allowed binary example of SMA5, all real signed controls and calibrated phase rotations see only the rotated complex entry. The disk contains an open neighborhood of C=0 in entry coordinates because the center has norm below .026 and both slopes exceed .247. Choose a small nonzero C there, rotate it by any small nonzero angle and compensate in the signal phase alone. The pilot is unchanged. Every labelled conditional bit law agrees, hence so do adaptive records. This is a counterexample for the general unknown-measurement class. Richer records may break the ambiguity.

## Next dependency

The remaining issue is the common-transfer hypothesis. Test whether a changing phase can be removed with randomized interleaving under an explicit switch budget or with a simultaneous reference channel. Control speed, known sea calibration, and physical realization remain separate requirements. No hardware or novelty claim is made.
