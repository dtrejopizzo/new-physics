# CLOSED · Transport cost of asynchronous quantum exposures

## Record check

[863](../phase-863-differential-clock-link/FINAL-MEMO.md) DCLK1 treats snapshots. Here four temporal controls need not agree, even inside an arm pair. [862](../phase-862-finite-phase-controls/FINAL-MEMO.md) supplies the residual-offset comparison. The one-dimensional transport identity is classical background, derived below for clarity. [Search limits](bibliography/). Analytic results only.

## FETR1 · PROVED · Exact two-field law

Work on the positive-energy packet ports of [836](../phase-836-edge-grating/FINAL-MEMO.md) and DCLK2. On each port take J equal to bin index on the occupied energy bands, zero elsewhere, with a finite cutoff covering all populated bands. This bounded self-adjoint multiplier on all of L² of the positive energy axis commutes spectrally with the free energy multiplier E on the domain of functions with Eψ square integrable. Use separate ports in fixed fermionic order. In the free interaction picture apply

    H(t) = −ℏ q(t) f(t) J

on each port, adding these terms on the fixed finite particle sector. The four compactly supported nonnegative area-one response densities q are S for signal, P for pilot, A for link arm one, B for link arm two. Use the same profile for all ports of a given class. The dimensionless fields are f=α for S,A and f=α+β for P,B. They are real lifts with independent Lipschitz bounds μ,ν in radians per bin per time, including arbitrary constants. The bounded generators commute, so direct differentiation gives the exact final multiplier exp(i J∫q f). No finite-time truncation of packet support is invoked. This is controlled spectral phase accumulation, not a proof that a local capture dot implements these multipliers. Assume independent storage and no other access to the fields.

Denote the integrated phases by s,p,a,d respectively. The observed signal coordinate is w=exp(i s)z, the pilot phase is p and a constant-total-charge link sees δ=d−a. The missing rotation from w exp(−ip) to z is p−s=δ+ε where

    ε = ∫ α (P−S−B+A) + ∫ β (P−B).

For a signed zero-mass profile g set T(g)=∫ |∫_{−∞}^t g(u)du| dt. Then the exact residual half-width is

    b = μ T(P−S−B+A) + ν T(P−B).

Indeed integration by parts gives the upper bound, and derivatives equal to minus the Lipschitz constants times the respective cumulative signs attain it. Reversal and scaling fill the interval. For probability profiles U,V, T(U−V) is their Wasserstein-1 distance. For any coupling the distance of two times is the integrated absolute difference of their half-line indicators, giving the lower bound by averaging. Coupling both generalized quantiles to one uniform variable nests the indicators for each threshold, attaining equality.

Crucially, after selecting either extreme path one may shift β by a constant to set δ arbitrarily, then shift α by a constant to set p arbitrarily without changing δ or ε. The apparent w can be fixed by choosing z. Thus the DCLK1 lower-bound ensemble of uniform δ and independent endpoint signs is feasible even for overlapping windows. In the oracle experiment granting w and p, with D consecutive available second-arm charges at fixed total, exact minimax squared disk risk is

    1 − cos²(min(b,π/2)) cos²(π/(D+1)).

For completeness, a link effect on the charge components gives posterior first harmonic at most cos(π/(D+1)) by the path Rayleigh bound of [859](../phase-859-shared-phase-budget/FINAL-MEMO.md). Averaging the two admissible residuals ±min(b,π/2) multiplies this by the corresponding cosine. Posterior mean risk on the unit orbit yields the lower bound. For b below π/2 the sine link and phase readout of DCLK1 attain it by shrinking the rotated apparent point by the product of the two cosines. Otherwise zero reporting attains one. The minimax statement does not allow waveform-resolving interventions during the exposure.

When μ,ν are positive, zero additional drift cost at D>1 requires and suffices that P=B and S=A almost everywhere. Common-field cancellation alone only requires P+A=S+B. For S=P and A=B uniform on centered intervals of lengths 2 and 1 respectively, the centroids agree but b=ν/4 by the quantile formula. Affine test paths miss this penalty. For translated equal shapes with matched arms the snapshot age law is recovered exactly.

## FETR2 · PROVED · Sharp causal control frontier

Require both link responses to finish by time zero and both later responses to start at or after g≥0. Let each response be globally Lipschitz, bounded by peak M>0 and slope magnitude K>0, with free compact support on its allowed side. In units of time, put

    h=min(M,√K),  a₀=h/K,  L=1/h+h/K.

The minimum possible b is ν(g+L). It is attained by a unit-area trapezoid on [0,L] with rise and fall times a₀, peak h and slope magnitudes K, shifted by g on the later ports and reflected about zero on the earlier ports. At h=√K the plateau disappears.

To prove this, the trapezoid has area h(L−a₀)=1 and mean L/2 by symmetry. Every competing right-sided density starts at zero and is bounded by min(Kt,M), so cannot exceed the trapezoid before its falling segment. On that segment competitor minus trapezoid is nondecreasing by the slope bound, and after L the difference is nonnegative. The difference therefore changes sign at most once from negative to positive, in the weak sense. Equal area implies the competing cumulative never exceeds the trapezoid cumulative. Integrating their difference proves mean at least L/2, with equality only for the same continuous profile. Reflection gives the left-sided result. For ordered B,P their transport distance equals the difference of means, at least g+L. The other term is nonnegative and matching the two arms within each epoch makes it zero. For ν>0 equality in b requires the optimal P and B and, if μ>0, cancellation of the common term. This minimizes risk but need not uniquely minimize it on the saturated plateau.

The bounds price the response q in inverse time and its slew in inverse time squared. They do not directly bound total Hamiltonian amplitude for arbitrary field offsets. For |f|≤F, |f'|≤V the interaction norm per port is bounded by ℏ‖J‖MF and its almost-everywhere derivative by ℏ‖J‖(KF+MV). Imposing finite F can restrict the converse ensemble, so only the sufficient construction transfers automatically.

## FETR3 · CONDITIONAL · Operational test

Under DCLK3 assumptions the integrated phases replace the snapshots exactly. Use 64 correlated link ports, 32 pilots, 7680 audits and 92224 signal electrons with the same independent errors. The entire comparison below 3.937824 in scaled risk follows for b≤0.0004. For ν>0 the optimal ordered schedule therefore suffices when

    g ≤ 0.0004/ν − L.

A negative right side means this certificate cannot apply. Conversely if ν(g+L)≥0.0063 the oracle lower bound alone rules out the 3.94 target for every allowed ordered profile, by the endpoint test of DCLK3. Between these thresholds no general verdict follows. If overlap is permitted identical profiles across epochs can eliminate the mismatch even for long responses. No experimental timescale is inferred without physical control data.

## FETR4 · NO-GO · Random arrival is a different channel

Replace coherent accumulation on the link by one unrecorded common time drawn uniformly on [0,T], applying the instantaneous phases then. Let α=0 and β(t)=β₀+2πt/T on that interval, with ν≥2π/T. Every off-diagonal charge difference is a nonzero integer and its averaged exponential vanishes. The link is independent of β₀. Use identical uniform pilot and signal profiles with coherent accumulation, adjusting the arbitrary common offset as needed to hold p fixed (the constant common phase cancels in the link). Fix w=1 by the source choice. The missing rotation β₀+π ranges over the circle with identical data, forcing risk one. In the coherent four-profile model the same matched windows have b=0 and risk strictly below one for D>1. Thus a response histogram alone cannot justify the Hamiltonian model.

## OPEN

Derive the response channel from finite-band scattering or capture, including time information retained in the detector and environment. Test whether a local positive-energy device can realize the commuting profiles with the postulated storage and shot accounting. All gates and priority remain open.
