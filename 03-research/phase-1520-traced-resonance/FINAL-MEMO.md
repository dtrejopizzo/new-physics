# CLOSED · Quadratic overlap control at finite times
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1519-4. Post-design choices are the spectral taper, duration and constants. Retain [1519 A–B](../phase-1519-resonant-packets/FINAL-MEMO.md) including the same repulsive potentials, k=8π, homogeneous free leads, capped independent trials and [1518](../phase-1518-local-accumulator/FINAL-MEMO.md) correction. The quantity reduced here is the time between preparation and terminal readout in the prescribed flight model. Neither external packet synthesis nor release to the subsequent continuum apparatus is timed.

## TR1520A · PROVED · Transmission curvature
Write x=p−k and use |x|≤w=.015. In 1519 B the spatial generator derivative has norm ≤1.5 and its second derivative norm ≤.05 since 2V/p²≤7k²/(16p²)<.5 and p>24. A derivative insertion splits at most one of the two barriers. Two insertions split at most twice. Thus the full transfer derivative has norm ≤2·1.5·1.5³<11 and the second derivative has norm ≤4·1.5²·1.5⁴+2·.05·1.5³<46 by ordered integration, counting both orders. At k every complete barrier has identity transfer, so the first derivative norm there is ≤2·1.5·1.5²=6.75. Hence for the lower diagonal entry d in the traveling basis, |d−d0|≤(6.75+23w)|x|. Subscript zero denotes evaluation at k.

Since t d=exp(−2ip) and |d|≥1, the first-order difference satisfies |t−t0|≤10|x|. Subtracting the linearization of this product and dividing by d0 gives

    |t−t0−t'0 x| ≤ (2+23+10·6.75)x² ≤93 x².

Here use the identity d0(t−t0)=Δexp−t Δd, keeping the remainder of Δd multiplied by t, whose modulus is at most one.

## TR1520B · PROVED · A finite-time matrix element
Take the normalized momentum amplitude f proportional to cos(πx/(2w))^10 on |x|≤w, zero elsewhere. Its mean deviation is zero and variance ≤2w²/(10π²): integrate the derivative of x|f|² and use x tan(πx/(2w))≥πx²/(2w). Write F_s for its free propagation, using unitary Fourier normalization and energy p²/2. Start at F_{−T} with T=300. Let U be evolution under a fixed conditional potential for 2T. Then

    |<F_T,U F_{−T}> − ∫ |f(p)|² t(p) dp| ≤ 2J,
    J=140 sqrt(2T/(19·24)) [(10π/(2w)+2+19/24)/(24T)]^10.

To see the limiting identity, replace the free plane waves by the left incident stationary solutions of 1519 C. This exact solution converges in norm to the incoming packet at negative infinite time: the reflected and transmitted packets on the wrong half-lines vanish there, and the compact interior contribution vanishes as well. Explicitly one momentum integration by parts on a wrong half-line gives a pointwise bound C/(|s|+|y|) for large |s| by the phase derivative ±y−sp and the compact C¹ amplitudes. Its square is integrable with vanishing integral. On the fixed interior use the same estimate with stationary solutions as amplitudes. At positive infinite time the free test packet lies on the right up to vanishing norm, so Plancherel on the transmitted packet gives the displayed integral in the limit.

For the finite error compare the matrix elements at times ±T and ±S, S>T. Expand the latter at ±T. Duhamel on each exterior time interval against the free input or backward free test costs at most the corresponding integral of ||V F_s||. For y in [0,2], the temporal Fourier amplitude in energy is exp(ipy) f(p)/p. Its tenth derivative is (p⁻¹∂p)^10 applied to this amplitude. After removing exp(ipy) the derivative terms are powers of p⁻¹ multiplying (∂p+iy)^j f. Before the last differentiation the denominator exponent is at most 19. Each differentiation thus costs at most (10π/(2w)+2+19/24)/24 in the sum of L² bounds, with an initial factor 1/sqrt(24) after changing dE=p dp. The f derivative bounds follow from orthogonality of the trigonometric modes on the support and zero boundary traces through order nine.

Temporal Plancherel and integration over two spatial units give the weighted L² norm with weight |s|^10. Cauchy–Schwarz on each tail uses ∫_T^∞ s^(−20) ds=T^(−19)/19. Since ||V||≤140, each tail costs ≤J.

## TR1520C · PROVED · Traced error for a full aperture
Put b=93·2w²/(10π²)+2J. By A and B each conditional output, after removing its central phase, has inner product with F_T within b of one. Resolve into its component along F_T and its orthogonal remainder. The latter has norm ≤sqrt(2b), so every pairwise overlap differs from its ideal phase by ≤4b (two projection errors and one product of residuals). Products across K distinct lead groups cost ≤4Kb by telescoping since all factors have modulus at most one. This uses the independently prepared packets of 1518 in orthogonal lead groups.

For fixed routes and labels the phase correction moment of 1517 B is a single adjacent shift on the pointer, up to parity. In the off-diagonal signal block the corrected multiplier is therefore a sum of pairwise products of overlaps, weighted by the adjacent seed products s_j s_{j+1}. Their sum v≤1, so no dimension factor appears. Averaging gives multiplier error ≤12.8b. The timing arm has fair-label mean overlap modulus ≤4b on each hit by the same argument. Thus the two risk bounds are

    marked upper = [112/100000+(12.8b)²] exp(1.92)/cos²(π/17),
    timing lower = 4/[24+100000 L_info (exp(−3.2)+(4b)²)],

with L_info as in 1519 D. They are respectively below .0087 and above .0113. The same central cancellation need not hold if preparation is shifted: the extra term is t'0 E x. For a single rectangle of positive height, matching gives t=exp(−ipℓ)/(cos(hℓ)−i(p/h+h/p)sin(hℓ)/2), h=sqrt(p²−2V), width ℓ. Differentiating at resonance gives t'0/t0=iℓ(k²/h0²−1)/2, nonzero. A relative phase against a free arm can therefore carry a first-order bias.

## Decision
Flight duration falls from 1200000/(8π) to 600, a factor above 79. This is a sufficient duration, not a speed limit. The free packet has spatial tails and RMS width about its translating center bounded by 10π/(2w)+T w at the endpoints by momentum differentiation. No compact support is claimed. Next price systematic detuning and finite barrier fabrication tolerances, including loss of phase cancellation. Priority and all gates OPEN.
