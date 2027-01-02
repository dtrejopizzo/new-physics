# Finite carrier construction and static interaction errors
## Record check
[GS screen](bibliography/), [interaction](../phase-2689-interacting-counters/LAW.md), [embedding](../phase-2688-passive-trine/LAW.md), [packets](../phase-2678-complement-disk/LAW.md). Reopen IC2689E with a finite design rather than a carrier limit. This is a sufficient construction, not a bandwidth optimum.

## FB2690A · CONDITIONAL · Cost and source
Keep the four CD2678 positive angular-frequency bands with WT≥200, incident amplitude product D≥D₀>0 and c=16/25. The independent spectator is the compression to the complement of the four reserved source modes of the sharp negative-frequency sea or a thermal multiplier P(ω)=1/(1+exp(ω/θ)) with 0<θ≤W/4 in angular-frequency units. The captured modes must vanish at the aperture endpoints. Price the RMS angular frequency ||l′||₂ of each normalized captured superposition l by Plancherel. This is not a hard spectral cutoff, a bound on instantaneous coupler slew or a specification of an actual capture device.

## FB2690B · PROVED · Taper and null spaces
Let χ be one on |t|≤T/4, linear down to zero at |t|=T/2 and zero beyond. For incident column isometry F put G=F*χF. By CD2678D's second moment argument, I−G has norm at most δ=64π²/(WT)²≤0.016. Set B=√c χF G^{-1}. Then F*B=√c I and cI≤B*B≤c G^{-1} by projection and χ²≤χ. Define S=(I−B*B)^{1/2}, A=S/√(1−c) and R=(B−√c F)/√(1−c). These columns or matrices are real in frequency coordinates by evenness of χ and reality of F. We have

    ||R||² ≤ cδ/[(1−δ)(1−c)] < 0.171²,
    A²=I−R*R,    ||A−I|| < 0.015.

Choose four mutually orthonormal frequency-real window vectors u₋,u₊,u₁,u₄ perpendicular to F and B. For each in turn use the real span of the first twelve normalized Dirichlet sine harmonics on the shifted interval, with odd-in-time harmonics multiplied by i to ensure frequency reality, modulated to the selected carrier. Use −4W for u₋ and +4W for all others. Modulation preserves frequency reality. At most eleven real orthogonality constraints leave a nonzero normalized solution. No measured background data enter these choices.

Take U columns u₁,(u₋+u₊)/√2,i(u₋−u₊)/√2,u₄. Then L=B+US is a window isometry with F*L=√c I and residual columns E=R+UA. All columns belong to H¹₀ of the window. For any unit coefficient vector the frequency RMS is bounded by

    ||L′|| ≤ √c(9W+4/T)/(1−δ) + 2√(1−c)(4W+12π/T) < 13W.

Here the derivative operator on each modulated subspace has norm at most carrier magnitude plus the largest Dirichlet frequency. The factor two bounds the four-column derivative by its Hilbert–Schmidt norm before unitary mixing. In particular the integrated squared derivative is bounded even after the passive Fourier readout.

## FB2690C · PROVED · Uniform coherence
Each modulated packet has mass outside ±2W of its own carrier at most (12π/(2WT))² by the derivative bound after demodulation. Hence ⟨u₋,(I−P)u₋⟩ and ⟨u₊,Pu₊⟩ are at most ε=0.0094, using exp(−8)<1/2500. Since P is a positive contraction the corresponding vector errors are ≤√ε. U₂,U₃ have imaginary covariance of magnitude at least 1/2−ε by reality of the two original vectors. Replacing U by UA changes that entry by at most 2||A−I||. The R-only term is real. In the two cross terms the only imaginary column of U is U₃. Because R is perpendicular to u₋ and u₊, its overlap with PU₃ is bounded by ||R||√(2ε) per column, subtracting u₋ from Pu₋. The two coefficients are A₃₃ and A₃₂, with absolute sum ≤1.015. Thus

    |Im ⟨E₂,P E₃⟩| ≥ 1/2−ε−0.030−1.015·0.171√(2ε) > 0.43.

Compression to the reserved complement does not change these matrix elements since F*E=0. Complex conjugating the covariance convention can reverse the sign but not this bound. This calculation includes thermal leakage and uses no external probe particle.

## FB2690D · PROVED · Interaction angles
For U_gate=exp(i n₁(α n₂+β n₃)), conjugating a₁†a₄ now gives factors 1+(exp(−iα)−1)n₂ and 1+(exp(−iβ)−1)n₃. Only the product of both occupation terms carries signal by IC2689C. The other transitions in the Fourier readout still acquire at most one occupation factor. Thus the complex slope is multiplied relative to the π,π design by

    r=(exp(−iα)−1)(exp(−iβ)−1)/4.

For |α−π|,|β−π|≤0.2 radians the modulus is at least (1−0.1²/2)². Hence |K r|>0.083 D by C. These are unknown but fixed gate errors. For example two constant commuting density couplings of duration Δ with angular rates α/Δ and β/Δ implement these angles up to the Hamiltonian sign; each integrated absolute rate is at most π+0.2. No finite switching transient is inferred.

## FB2690E · PROVED · Calibration
Apply the inverse real M of IC2689D to the two bits. In complex coordinates the varying mean is a z with a=K conjugate(r), since the transition is i K r conjugate(z). Use the balanced signal/center and ±1 standard schedules of PT2688E, n and m trials respectively. Affine offsets within each four-trial group cancel. Let Y,Z be the two complex contrasts for az,a. Their variances are ≤36/n,9/m by the norm bound of IC2689D. Set g=0.083 D₀. Project Y conjugate(Z)/max(g²,|Z|²) onto the disk. By RC2679D's stable inversion inequality and independence the worst squared risk is bounded by

    (36/n+9b²/m)/g².

This proves order and calibration, not a useful 100000-shot advantage over all receivers. For each fixed channel the smallest singular value of the raw two-mean derivative is at least √2 g/3. Hence any further fixed perturbation of that derivative smaller in operator norm preserves rank, though the scalar calibration formula need not survive arbitrary perturbations.

## FB2690F · NO-GO · Resource boundary
A fixed passive two-counter setting on the same incident family without the density gate has constant marginals and one affine coincidence slope. Every classical postprocessing of that record has derivative rank at most one, precluding simulation of this fixed rank-two experiment. This does not exclude labeled random passive settings. If either density angle is zero modulo 2π the Fourier pair's two means are constant, and the full two-bit law again has rank at most one. Both couplings are necessary for this readout. No claim that every interacting instrument needs both.

## FB2690G · NUMERICAL · Certificate
[Checks](checks/control.py), [output](experiments/control.txt). Rational enclosures use π²<10 and π<22/7. Exact finite carriers certify the existence of these subspaces without fitting a truncation to the Fermi kernel.
