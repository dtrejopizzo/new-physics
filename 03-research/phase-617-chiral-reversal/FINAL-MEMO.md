# CLOSED · Location of phase errors and the price of reversal

## Record check

[616-1](../phase-616-calibrated-circle/FINAL-MEMO.md) reopens with an explicit transfer. [222](../phase-222-finite-phase-test/FINAL-MEMO.md) uses separate leads under different access rules. [Search limits](bibliography/README.md). Separate spatial rails, guard size and four-arm allocation were selected after design. [Rational check](checks/reversal.py) and [receipt](experiments/reversal.txt).

## CRV1 · PROVED · Exact forward chiral transfer

Use independent one-way envelope leads of common speed u>0. For a two-rail pair on L²(R,C²) take H=−iℏu∂_x+V(x) on H¹, V smooth compactly supported Hermitian. For disjoint spatial strips use V=ℏu b(x)G with real smooth b of integral one and constant Hermitian G on each strip. Let W be the unitary solution W′=−iV W/(ℏu) equal to identity upstream. W and its inverse preserve H¹ by bounded derivatives. H is multiplication by W conjugating the free translation generator, self-adjoint on H¹ by Fourier multiplication on its maximal domain. Thus the downstream transfer relative to free propagation is the spatially ordered product of exp(−iG), exactly independent of frequency. This uses stationary settings throughout a scattering experiment. The linear generator is unbounded below, while the incident and asymptotic output orbitals can have strictly positive frequencies. This is an effective envelope construction, not a microscopic semiconductor or a time-switched scattering proof.

Write D(z)=diag(1,exp(iz)). Strip G=diag(0,−z) produces D(z). A mixing strip with G=π X/2 gives −iX for Pauli exchange X. Surround an internal D(z) by two such mixers for sign s=−1, omit both for s=+1. Since X D(z) X=exp(iz) D(−z), the only additional factor is a scalar on the fixed one-electron rail sector. An external D(λ) after the mixers retains its sign. No path length or reflection error occurs under the stipulated equal-velocity first-order transport.

Apply this to A before the coherent mask encoder of [611](../phase-611-coherent-mask-witness/FINAL-MEMO.md) in separate P and S channels. Let the internal phases be μ_P and μ_S+bθ with b=1 for exposure and b=0 for bypass. Both copies use the same s. Assume identical common initial phase, and differential external phase λ. The relative phase measured by [613](../phase-613-heralded-phase-fusion/FINAL-MEMO.md) is

    φ_{s,b}=λ+s(δ+bθ),    δ=μ_S−μ_P.

Internal common drift cancels even if it varies between attempts. The bypass must remove only θ while preserving δ. A common swap applied to both paths does not cancel differential internal errors. If θ and the parasitic phase both disappear on bypass, only their sum is identified, even with noiseless data from all settings.

## CRV2 · PROVED · Optimal calibration cost for this control alphabet

Assume the ideal labelled angle model CAC1, equal per-attempt weights w>0, and an unknown stationary λ. If δ is known, balanced signs for exposed fraction f give Nwf by orthogonality to the constant column. With unknown stationary δ the nuisance space spans both sign-group intercepts via 1 and s. Let N_s count each sign and f_s its exposed fraction. Projection within groups gives

    I_eff = w Σ_s N_s f_s(1−f_s) ≤ Nw/4.

Omit empty groups. Equality requires exactly half exposed within every used sign. This upper bound applies to all fixed independent measurement schedules in CAC1 for these controls. A single sign with matched bypass suffices. Two signs add an independent diagnostic of reversal. Using only exposed shots makes θ and δ interchangeable. A 96 percent exposure schedule cannot exceed 0.0384 Nw by concavity when δ is unknown. Contrasts at fixed s identify θ modulo 2π from s(φ_{s,1}−φ_{s,0}). The nuisance angles themselves retain a simultaneous π-shift ambiguity.

If each sign has an unknown additional exposure-specific phase error bounded by d≤π/2, compare θ=±d with errors ∓sd on exposed shots. All output laws coincide. Worst expected circular distance is at least d by the triangle inequality, regardless of count budget. Agreement between both signed contrasts cannot detect this aligned bias.

## CRV3 · CONDITIONAL · Positive-frequency finite-window implementation

Use a separate continuum channel for each rail with identical envelope from DTR1 in [608](../phase-608-dispersive-train/FINAL-MEMO.md), common center, dispersion magnitude 1/4 and carrier above zero. This uses parallel leads in place of sequential slots. The six-mode encoders and passive decoders act on rail labels, assumed synchronized and flat in frequency, with the conditional gates still an assumed resource. On each channel take vacuum outside the intended orbital f. With g=128 and the ICD4 real taper T equal to one on the guarded interval and falling to zero in one extra period per end, measure the normalized mode Tf/‖Tf‖. Its squared overlap with f is at least ‖Tf‖² since 0≤T≤1. DTR1 gives overlap squared ≥1−ε² with ε²≤195/16777216. The taper product has baseband RMS angular frequency at most (4π+π/2)/√(1−ε²) per period by the derivative product rule.

The captured annihilator is the incident annihilator times the common real overlap plus an orthogonal vacuum component. Orthogonality of leads gives independent vacuum ports. Thus the capture is exactly common loss, including on entangled inputs by the CAR mode substitution. A filled negative-frequency sea would invalidate that vacuum substitution. With additional uniform transmission 0.95, joint preparation success at least 0.99² and no extra storage loss, the probability of the informative all-single event exceeds 0.35 by STP1. This count test is for estimation, not setting-independent witness admission.

At visibility at least 0.9, independent trials and stable matched δ, take 12500 attempted pairs per arm of the four-arm experiment. For each arm use the first 3750 informative events for the CAC3 angle estimate, otherwise abstain. With component tolerance 0.15 the per-arm error is below 0.24 radians by the tangent disk bound. The union bound over four quotas and eight components is below 0.001 by the receipt. Both signed differences are then within 0.48 radians of θ. Their circular midpoint has the same guarantee. This counts 100000 attempted triples. The full record, not this quota estimator, realizes the quarter-information design at equal response. If δ cancels exactly, CAC3 instead applies with its original known-transfer tolerances and balanced exposure to retain 96 percent of that benchmark. Neither statement includes preparation of physical phase standards or switching transients.

## OPEN

Can the matched bypass be eliminated by an independent observable of the same medium? Test whether many-body output correlations distinguish a target interaction from an aligned one-body phase. Any statistic depending on their sum alone fails CRV2.
