# CLOSED · Finite delay exchange readout

## Record check

[428-1](../phase-428-energy-exchange-reference/FINAL-MEMO.md) reopens with a causal scattering network and finite count window. [Search](bibliography/). Priority OPEN. The seven-path choice, error envelope and gate scan were added after the analytic design. No fabricated device is assumed.

## FER1 · PROVED · Exchange visibility from adjacent delays

Keep EER1 with rectangular bands β=4/9, slot delay dT=9T/4, unknown signal ρ and one independently selected reference σ. Replace the energy PVM by a stationary passive device. Split one input into K paths with amplitudes a_m, Σ|a_m|²=1, apply delays mdT for 0≤m<K, then a discrete Fourier unitary. The splitter column extends to a unitary by orthonormal completion with unused vacuum inputs. At dimensionless energy e the transfer to output j is

    H_j(e)=Σ_m a_m exp(im(2πde−φ_j))/√K,   φ_j=2πj/K.

Number-resolve both particles, including same-port pairs. First integrate time over the line. By Plancherel a port effect is multiplication by |H_j|² on the input. Since every band covers one full phase turn, its mean there is 1/K and its mean times exp(2πide) is exp(iφ_j)γ/K with γ=Σ_{m=0}^{K−2} a_m conjugate(a_{m+1}). Consequently for any two slot vectors the diagonal port expectations are 1/K and the off-diagonal element equals that first harmonic times their coefficient inner product. Expanding the two-row wedge as in EER1 and mixing gives the ordered law

    Pr(j,l)=K^(−2) [1−|γ|² tr(ρσ) cos(φ_j−φ_l)].

For K≥4 the first and third cosine moments under the uniform law vanish and the second is 1/2 by summing roots of unity. The score −2 cos(φ_j−φ_l)/|γ|² is unbiased for the overlap when γ≠0. The whole-line second moment is 2/|γ|⁴. No clock timestamp or energy assignment enters this score.

## FER2 · PROVED · Sharp harmonic ceiling at fixed integer delay depth

For any scalar path polynomial of degree ≤K−1 the modulus of its first intensity harmonic divided by its nonzero mean is at most cos(π/(K+1)). Indeed the ratio is bounded by Σ b_m b_{m+1} for the normalized absolute coefficients b. This is the Rayleigh quotient of the symmetric path matrix with off-diagonals 1/2. Its K sine vectors sin((m+1)jπ/(K+1)), j=1,...,K, satisfy the recurrence with zero endpoints and have distinct eigenvalues cos(jπ/(K+1)). The top eigenspace is simple and strictly positive. Equality requires and suffices that the magnitudes be proportional to its first vector and the phases form an arithmetic progression modulo 2π, by equality in the triangle bound. The Fourier network with a_m=√(2/(K+1)) sin((m+1)π/(K+1)) attains it at every port simultaneously (normalization by summing squared sines). This is a harmonic bound within integer-delay polynomial readout. It is not a general Fisher or minimax optimum.

Set K=7, γ₀²=(2+√2)/4, B=2/γ₀². Use −B cos as the score even under errors. Maximum nominal path delay is 6dT=13.5T. Allow phase increments of successive paths at the spectral midpoint to differ from one arbitrary common increment by ≤α radians. The common increment may change between attempts. Projecting γ along that common direction gives γ₀ cos α ≤ |γ| ≤ γ₀ for α≤π/2. The whole-line mean changes by at most sin²α ≤α². With arbitrary unbounded relative errors no such lower bound follows.

## FER3 · PROVED · Finite gate, tolerances and selection bias

Assume actual nonnegative delays differ by ≤hT from nominal, including a separate midpoint phase in FER2. After stripping that phase the occupied energy span 5Δ/2 gives operator error ≤(5π/2)h by the exponential chord inequality and path normalization. The two-particle isometries differ by ≤v=5πh by telescoping. For pure unit vectors the trace distance is √(1−|overlap|²)≤ their norm distance, hence every output law changes in TV by ≤v, also for mixtures. Apply this comparison on the full line only.

Count in [−R,7d+R] in units T, allowing a common gate displacement of magnitude ≤1. Implement this as a port-time POVM followed by time integration inside the gate, with outside hits lost. The time transform is an isometry on the occupied spectral interval. A fixed clock shift common to both slots is included in the gate displacement. Assume isolated attempts, no prior clipping, static settings through each attempt and no other input particles. Before recombination each wave packet in each path has its center at least L=R−1−h from either edge. Unitarity of recombination preserves the sum of intensities pointwise in time. The two occupied orbitals contribute additively to expected missed number by orthogonality. Thus XSC2's oscillatory tail estimate, without jitter, gives

    Pr(any missed) ≤ E missed ≤ l = 2[1/L+5/(πβ L²)]/(βπ²).

This accounts for the actual skewed delays without requiring a common spectral phase across paths. The equalities of FER1 need not hold after truncation.

Keep EER3 probe trace-distance tolerance τ. Allow pair port mislabelling probability ≤q conditional on the setting and in-gate double capture. Extend mislabelling by identity outside the gate. For each setting P put f_P=tr(P Eρ), where the unknown input law is independent of setting. Let m_P be expected score multiplied by the in-gate indicator, and z≥1−l the setting-averaged gate success probability. The whole-line comparison and censoring bounds give

    |m_P−z f_P| ≤ τ+α²+2B(v+q)+(B+1)l.

Indeed full-line score expectation differs by at most the first three terms, deleted scores cost Bl and normalization costs at most l. This comparison uses the common denominator z, not the survival probability of each setting. It allows setting-dependent gate selection.

Use constant independent per-electron efficiencies ≥.8, iid attempts, and the first n=30000 retained pairs among 50000 attempts. This includes 50000 reference electrons. If insufficient, output I/3. Otherwise use the EER2 projected mean with the nominal randomized probe weights. Constant efficiency cancels. The EER3 dual norm inequality bounds squared bias before projection by 12 times the squared displayed error divided by (1−l)². Since squared scores lie in [0,B²], whole-line second moments are bounded by B²(1/2+q+v). Deleting nonnegative terms cannot increase their unnormalized expectation. Including count failure gives the squared Hilbert–Schmidt mean-state risk bound

    96 B²(1/2+q+v)/[n(1−l)]
    +12[(τ+α²+2B(v+q)+(B+1)l)/(1−l)]²
    +2 exp(−12),

whenever μ=32000(1−l)>n and (μ−n)²/(2μ)>12 by XSC3. Unknown common phase slopes or gate displacements may depend on latent preparation within the stated iid law. The source delay dT itself and the relative phase frame of the probes are still trusted.

## FER4 · PROVED · Model budgets

The [check](checks/router.py) uses τ=.01, α=.1 radians, h=.0001 and q=.001. It tests the path polynomial and Fourier moments and rounds all risk terms upward. The [receipt](experiments/router.txt) gives

| R | Gate duration | Miss probability upper | Risk upper |
|---|---:|---:|---:|
| 24 | 63.75T | .022936 | .157644 |
| 32 | 79.75T | .016425 | .102791 |
| 64 | 143.75T | .007657 | .049408 |

These numbers price the gate and delay depth, not the preparation time of strictly bandlimited orbitals. The .125 target is a design threshold, not a lower bound against all alternative receivers. The EER4 energy-only symmetry argument cannot automatically be applied to a finite time gate. Material dispersion, interactions, thermal background and detector dead time have not been validated. No experimental gain is inferred.

## OPEN

What is lost if each output only reports presence, so same-port pairs no longer give two registered hits? The simple EER2 normalization may then confound efficiencies and overlap.
