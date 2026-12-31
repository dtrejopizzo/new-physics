# CLOSED · The diagonal jump determines the leading sea cost

## Record check

[453-1](../phase-453-local-scattering/FINAL-MEMO.md) reopens for Fermi-sector rather than full scattering norms. [Search](bibliography/). Priority OPEN. The finite-carrier tail controls and polynomial example were added after identifying the diagonal term.

## ESC1 · PROVED · Exact sector accounting

Use one fixed lossless Markov cascade on the real chiral line as in LSC4. The combined register is finite, the coupling column B is compactly supported Lipschitz, the register generator is bounded on the interaction interval, and the field block is D=I−K with

    K(t,s)=1_{s<t} B(t)* Φ(t,s) B(s).

Let U denote the initial-register to outgoing-field block. Its columns are compact H¹ since they are minus B* times the initial propagator. Use the unitary Fourier convention exp(−2πiet). Shift the envelope carrier by ν>0, i.e. D_ν=M_ν D M_ν*, U_ν=M_ν U where M_ν multiplies by exp(2πiνt). This is realized by replacing B by exp(−2πiνt)B, leaving the internal generator unchanged. For a modulated code the matched inverse construction has this covariance by the outer-product ODE. All limits below keep the envelope, action and register dimension fixed.

Let F select negative energies and J=I−F. Take an initially independent sharp sea and gauge-invariant register covariance S. The output covariance is D_ν F D_ν* + U_ν S U_ν*. By row unitarity the expected holes H and particles P satisfy

    H = ‖F K_ν J‖²_HS + ‖F U_ν (I−S)^(1/2)‖²_HS,
    P = ‖J K_ν F‖²_HS + tr(U S U*) − ‖F U_ν S^(1/2)‖²_HS.

The unshifted register term is intentional residual emission. For LSC1 with n source particles and empty receiver it equals n(λ−λ²) by the emitted and transferred column norms. Both subtracted and added low-frequency register terms are o(ν⁻²), since ν²‖F U_ν‖²_HS is bounded by the sum of the column Fourier second moments below −ν. These sums tend to zero by integrability.

## ESC2 · PROVED · A common carrier asymptotic

Set a(t)=‖B(t)‖² and

    C(a) = (1/(4π²)) ∫₀^∞ h |â(h)|² dh.

Then ν² H → C(a) and ν²[P−tr(U S U*)] → C(a). In particular the leading term is independent of the internal rotation at fixed intensity. It is sensitive to the envelope, even when the action is fixed.

Proof. Write k(x,y) for the two-variable Fourier kernel with signs minus on output and plus on input. In distributions ∂_t K=a(t)δ(t−s)+R, ∂_s K=−a(t)δ(t−s)+T. Here R,T are ordinary derivatives inside the triangle, zero outside, both in L² by bounded coefficients and vanishing endpoint coupling. Thus

    2πi x k(x,y)=â(x−y)+R̂(x,y),
    2πi y k(x,y)=â(x−y)−T̂(x,y).

For holes substitute (x,y)=(e−ν,f−ν) on e<0<f and use the first equation. The scaled kernel ν k converges in L² on this quadrant to −â(e−f)/(2πi). Indeed |ν/(e−ν)|≤1, so the regular remainder has norm at most ‖1_{x<−ν} R̂‖₂/(2π). The diagonal term's error squared is bounded by

    (1/(4π²)) ∫₀^∞ h |â(−h)|² min(1,h/ν)² dh,

since at separation h=f−e the allowed e interval has length h. The integrand without the minimum is integrable by a∈H¹. For particles use the second equation on f<0<e with the tail of T̂ in y<−ν. The limiting squared norms agree because a is real. This gives controlled convergence by Plancherel and the triangle inequality. No exchange of an increasing-action limit with the carrier limit is justified.

## ESC3 · NO-GO · Finite-carrier transparency

If B is nonzero, C(a)>0 by Fourier injectivity and reality. Moreover neither crossing norm can vanish even at one finite carrier. A zero quadrant integral forces the continuous Fourier kernel to vanish on an open rectangle. Compact support makes it entire separately in each frequency by differentiation under the integral. Applying the one-variable identity theorem twice gives K=0. Its distributional derivative would then have no nonzero singular diagonal, contradicting a≠0. This concerns a compact-time causal field block with identity feedthrough. Arbitrary scattering phases or buffered noncausal maps are outside the statement.

## ESC4 · PROVED · Normalization check

For real compact H¹ intensity one has

    32π⁴ C(a) = ∫∫ |a(t)−a(s)|²/(t−s)² dt ds.

Indeed Plancherel at fixed time difference gives multiplier 2−2cos(2πh(t−s)). Integration against inverse squared difference gives 4π²|h|, by scaling and the unit L² norm of the Fourier transform of the unit interval indicator. Nonnegative integration justifies the order. For B(t)=max(1−t²,0) scalar, the [check](checks/) integrates the divided polynomial inside the square and the two exterior half-lines exactly. The [receipt](experiments/edge.txt) yields C=2/(9π⁴) and action 16/15. This is an analytic fixture, not a hardware measurement.

## OPEN

Can action and duration alone impose a sharp lower bound on C? A nonzero asymptotic coefficient does not estimate the disturbance at the earlier carrier +2. The result concerns a fresh sea, not the state conditioned on previous detector clicks.
