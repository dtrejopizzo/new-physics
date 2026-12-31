# CLOSED · Paid calibration of a two-mode memory with unknown mixing

## Record check

[744-1](../phase-744-coherent-mode-buffer/FINAL-MEMO.md) assumed known scalar storage transmission. [707](../phase-707-randomized-drift/FINAL-MEMO.md) handles a different drift experiment. Here the storage matrix may be unknown and complex, but must be stationary and independent of the chosen write setting. [Search limits](bibliography/README.md), [rational check](checks/calibrate.py), [receipt](experiments/calibrate.txt). Block sizes, thresholds and transmission range are post-design choices. The first global risk target .006 failed the sufficient bound. No data were collected and no priority claim is made.

## BCA1 · PROVED · A scalar response after four write settings

Keep the aperture, tapered capture, emission, empty ancillary ports, common readout and known actuator waveforms from CMB1–2. Replace the scalar loss between write and release by any fixed passive two-mode contraction T with independent vacuum completion. The Hermitian input covariance in the tapered basis is denoted K with half trace P and imaginary off-diagonal D. As in CMB2, D(y)=s(y−y₀) is independent of real coherence x. Here s>.247 and −.101<y₀<−.091 from |D(−t)|<.001 and .09583<t<.09586. The bound P≤.414 applies at x=0. For arbitrary x use P≤.460 by |P_x|<.046.

Write directly into the two imaginary quadrature directions using a fixed unitary U such that UKU† has diagonal P±D. Prepend either identity or a sign reversal on the second output, then optionally exchange the two outputs. In matrix notation use V=X^i Z^j U for i,j in {0,1}, where X swaps and Z=diag(1,−1). This is a rotation of the entire write coupling vector in CMB1: replace its propagator by VFV† and coupling by VK_write. The differential equation and norm and slew bounds are preserved. These four choices require no switching during capture. Release directly to the two detectors.

For bits Y₁,Y₂ take H=(−1)^i(Y₁−Y₂)/2. Average equally over the four settings. Sign averaging removes all input off-diagonals in the rotated basis before applying T. Swap differencing cancels the identity part. Thus

    E H = η q₀ g s(y−y₀),     g=(|T₁₁|²+|T₂₂|²−|T₁₂|²−|T₂₁|²)/2,
    q₀=κ²(∫h w²)²/q  in (.0918,.093).

The common intercept cancels. This works even for arbitrary fixed differential phases, including complete dephasing in the stored population basis represented by independent random diagonal phases before T. Stationarity in distribution and independence across shots suffice in that case. A balanced mixing matrix can give g=0, so the statistic cannot be trusted without a transfer condition or a reference test. This does not exclude information in other statistics.

For a block of l independent trials equally allocated among the settings let H_l be its mean. Because H²≤(Y₁+Y₂)/4 and T†T≤I, the variance of H_l is at most (d+ηq₀P)/(2l). This does not assume independent counts within a trial.

## BCA2 · PROVED · Local efficient information

Use n=86000 unknown inputs and r=8000 independently prepared, known x=0,y=1 inputs of the same disk family. The reference is an additional source capability. The write basis, source labels and waveforms must be trusted. Charge eight blocks and seven changes. The calendar cost is 94000·22+420·21=2076820 units below 2100000 under the phase 744 reset convention. No shot is shared between reference and signal blocks.

Let A=ηq₀gs. At the AIF2 point freeze ρ=(−t−y₀)/(1−y₀). Then |ρ|≤.001/(.247·1.09583−.001). The statistic H_n−ρH_r has mean zero and derivative A along every unit-y tangent, including arbitrary nuisance derivatives of T, d, η and x. Its variance is at most ηm(1/n+ρ²/r), m=(q₀·.414+1/900)/2. Cauchy–Schwarz against the full score and minimization over nuisance directions give

    I_eff ≥ A²/[ηm(1/n+ρ²/r)].

This needs no invertibility of the storage nuisance Fisher matrix. For g≥.90, monotonicity of q₀²/m and the [check](checks/calibrate.py) give I_eff>1830η≥1647. This is a local statement on the indicated input, with the ambient tangent convention of AIF1. It does not require estimating T separately.

**Comparator with reference access.** The [743](../phase-743-temporal-routing/FINAL-MEMO.md) ceiling below 1579η still holds if the instantaneous receiver can substitute any number of these known reference trials for unknowns. Along the same least-bound tangent dy=1 for unknowns, the known reference has fixed state and only the gain changes. Before the parameter-independent forced clicks use the VSI2 notation m_i,J,m, thinning λ=η/(1−d), α=.044 and Q=.113. Then m≤λQ, J≤m₁m₂ and J/m_i≤Q by the unnormalized determinant and load bounds, valid also at the reference. Logarithmic derivatives for single marginals and coincidence are −α and −2α. Exclusive singles contribute at most α²m/(1−Q) since |m_i−2J|≤m_i. Coincidence contributes 4α²J≤α²λQ² and the empty outcome at most α²λQ²/(1−Q). Their sum is below .0003λ. Thus every conditional trial still respects the bound .01577λ. Even counting 100000 free-switching trials the ceiling is below 1579η. No comparison is made to devices with other memories.

## BCA3 · PROVED · Independent pilot test without a transmission floor

For any T under BCA1, v=(.001+.093·.414)/2 bounds the variance per reference trial. Independent centered H values have magnitude at most one. The Bernstein argument of MPR2 yields

    Pr(H_r−E H_r ≥ .0041) ≤ exp(−r·.0041²/[2(v+.0041/3)]) < .05.

Prespecify a single test: certify if the sum of the signed raw bit differences on the reference block is at least 408, i.e. H_r≥.0255. Outside the exceptional event A≥(.0255−.0041)/1.101. Using v also on the unknown block at the local point gives I_eff>1644 in absolute units, above even 1579. Thus for any fixed device with local information at most 1644 the probability of issuing this certificate is below .05. This is a frequentist false-certification bound, not a conditional probability given acceptance. The pilot is part of the full fixed experiment, not a guarantee for inference after selection. No lower bound on acceptance probability or observed pass is asserted.

## BCA4 · PROVED · Finite-sample recovery of one coordinate

Under g≥.90 set a_min=.9 q₀·.90·.247. Use the known template zero y₀ and project H_r/(1−y₀) onto [a_min,∞) to get Â. Project y₀+H_n/Â onto [−1,1]. Since A≥a_min, projection reduces slope error. Independence and zero mean of H_n−E H_n remove the cross term even with the random denominator. For |y−y₀|≤R the mean squared error is at most

    [(.001+q₀ P_max)/2] · [1/n+(R/1.091)²/r] / a_min².

Use P_max=.460 and R=1.101 over the full disk. The bound decreases with q₀ and is below .009. On x=0 and |y+t|≤.1 use P_max=.414 and R=.105 to get below .00075. An earlier exploratory calculation used the true gain in the clipping floor and the center variance throughout the disk. The final calculation uses only the known gain lower bound for clipping and includes the real-coordinate variation. These are absolute risks for y, without an assertion of global minimax separation.

## Limits and next dependency

The unknown storage operation comes after the controlled change of basis. A phase error before that change can rotate the meaning of y, and an uncertain reference may share that error. No result here removes this ambiguity. Next test independently anchored reference uncertainty and finite response of the write actuator. The 744 slew and reset assumptions remain substantial. All four gates and independent priority remain open.
