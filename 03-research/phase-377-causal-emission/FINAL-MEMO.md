# CLOSED · Direct emission onto a thermal chiral field

## Record check

[376-1](../phase-376-swapped-calibration/FINAL-MEMO.md) reopens with a source mechanism. [Search](bibliography/). Priority OPEN. This changes the input family and permits holes. It does not implement an exact positive-energy replacement. The theorem is conditional on the specified passive Markov dynamics, fresh independent channel pairs, prepared memory states and the SWC1 response model. The mathematical statements below concern that model. [Checks](checks/) certify constants independently of the derivations.

## CME1 · PROVED · Weak emission and disturbance

On each trial prepare two fermionic memory modes in the gauge-invariant quasifree state with one-particle covariance I/2+θ₁σ_x+θ₂σ_y for ||θ||≤.35. This unknown coherence is the supplied signal. The rail fields are independent thermal chiral channels at zero chemical potential, with occupation F(ν)=1/(1+exp(ν/τ)), allowing the sharp limit. Use opposite carrier modes on |t|≤T/2

    h(t)=c T^(−1/2) cos⁸(πt/T) exp(2πi·32t/T),    s=(h+conjugate(h))/√2,

zero elsewhere, with c⁻²=binomial(16,8)/2¹⁶. Positive ν means the Fourier kernel exp(−2πiνt). Orthogonality of the two carriers follows from the harmonic support through index eight of the squared envelope. Thus s is real and both h and s are normalized. No channel-dependent phase is required to emit s.

For any desired normalized port b and release fraction λ<1 set

    R(t)²=1−λ∫_{−T/2}^t |b|²,   κ(t)=√λ b(t)/R(t),
    x′=−|κ|² x/2−conjugate(κ) y,    y_out=y+κ x.

Here y is incoming amplitude and x the memory amplitude. Differentiating |x|² gives input minus output intensity. The inverse follows by substituting y=y_out−κx and solving backwards, so the map including final memory is unitary and has a passive CAR implementation. Integrating x/R gives output √λ b x_initial + L y with L=I−K and

    K(t,v)=λ b(t) conjugate(b(v)) 1_{v<t}/R(v)².

Hence LL*=I−λ|b〉〈b| and ||K||²_HS≤λ²/[2(1−λ)²] by integrating over the ordered square. No unaltered background approximation is made.

Take λ=u=.01 and b=s on data exposures. The output covariance is the diagonal pair of L F_i L* plus the memory covariance tensored with u |s〉〈s|. For identical nominal seas the single-rail compression on s at θ=0 equals exactly 1/2: L*s is real and the thermal occupation satisfies F(ν)+F(−ν)=1, so the background contributes ||L*s||²/2=(1−u)/2. The actual signal derivative span is s on the two rails.

At a sharp sea the mean number of holes per rail relative to the sea is

    Tr P₋(I−C_out)P₋ = u/4 + ||P₋ K P₊||²_HS,

where C_out is the marginal rail covariance. This follows by inserting LL* and ||P₋s||²=1/2. Likewise the electron excess above the edge is u/4+||P₊ K P₋||²_HS. Both lie between .0025 and .0025+.00715² and coincide by reality. Thus the source carries coherence with zero mean net excess charge at the sharp edge. It is not an electron-only injector. The unobserved residual memory is discarded and excluded from both receivers.

## CME2 · PROVED · Quiet port without an unchanged bath assumption

For τT≤1.25 the thermal occupation in h before emission is bounded by

    (4/16)¹⁶+exp(−16/1.25) < .0017².

Indeed the envelope has harmonics only through four on the interval and vanishing endpoint derivatives through order seven. Its extension has an L² eighth derivative bounded in norm by (2π·4/T)⁸. Plancherel bounds the probability of detuning at least 16/T from the carrier by the first term. At frequencies above 16/T the second term bounds F. Consequently

    〈h,L F L* h〉 ≤ (||√F h||+||K||_HS)² ≤ (.0017+.00715)² = B.

In particular the bound remains valid when the two thermal frequencies differ and vary from trial to trial. The signal power in h is exactly p=u/2=.005. As in SWC2, balanced rotations into the ± eigenbasis of the chosen Pauli axis give occupations q_i±p θ_j before the private swap, with q_i≤B+p/2. This uses the arithmetic mean of the two bath contributions.

## CME3 · PROVED · Physical pilot contrast and risk

Keep SWC1–3 including two detectors, all 100000 slots, random allocation, private swaps, precommitted nuisances, mean dark floor at most .0002, individual gain at most .955 and mean gain at least .90. Here dark floor means the click probability for a vacant measured mode. The detector acts on h. For the explicit implementation take the physically realizable subset of responses with d_il+g_il/.955≤1 from SWC1. A .955 capture into empty memory followed by classical reporting then suffices. All nuisance values, including the incoming baths, must be independent of the private assignment.

For the 1000 bright and 1000 dark pilots use the same source release control in both cases, b=h and λ=.8. Prepare both memories occupied or both empty respectively. At each fixed trial the difference of the two potential mean occupations is .8 per arm by CME1, irrespective of the common scattering remainder for that trial. The full or empty covariance is invariant under the balanced rotation, with each pilot arm receiving the same averaged bath. Divide the difference of arm-averaged sample means by .8 before clipping to [.90,.955]. No assumption that the vacant pilot yields an empty output is needed.

The SWC3 sampling calculation now bounds the L² error of this estimate relative to the population gain by 2·.01582/.8. The axis sample gain error remains ≤.00226. Using the same signed count contrast, 49000 shots per axis, and divisor p times the clipped gain gives total worst-case squared disk error at most

    [.0002+.955(B+.0025)]/[49000(.90·.005)²]
    + .35²[(2·.01582/.8+.00226)/.90]² < .003.

On the nominal identical sharp seas the ideal signal-bank covariance is I/2+u θ·σ by CME1. Its eigenvalues are within .016 of half filling (a deliberately loose bound). The entire output transforms covariantly under a relative channel phase, since L acts independently on each rail. The HYA1 hybrid argument therefore applies unchanged, with arbitrary allocations of separate phase-invariant classical records and joint access to cropped signal states. Even granting the exact radius and 100000 ideal signal copies gives minimax risk at least

    1/[2·100000·u²/(.25−.016²)+1/.35²] > .0113.

The ratio of the certified bounds is below .27. The comparison does not grant access to the input memories, simultaneous recycling of marginal outputs, or a different encoder.

## CME4 · PROVED · Peak and rate requirements

For h the dimensionless peak √T sup |h| is below 3 and T^(3/2) sup |h′| is below 680 by differentiating the carrier and taper. For s the corresponding bounds are 4.26 and 970. Both have rms frequency about zero at most 36/T by harmonic support on the interval, first-derivative Plancherel and zero endpoint values. These are not strict Fourier cutoffs. For a port with bounds M,V and R≥r₀, the coupling satisfies

    √T sup |κ| ≤ M/r₀,    T^(3/2) sup |κ′| ≤ V/r₀+M³/(2r₀³).

Use .99 for weak release, .44 for pilot release, and .21 for the time-reversed denominator of DPA4 capture with .955 transmission. All three require less than 15 and 5000 respectively in the indicated units. The pulses have zero endpoint coupling and slope. This does not price coherent switching between channels, resetting the dots, timing jitter, making the input state or establishing independent thermal trials.

## CME5 · NO-GO · No claim against re-encoding

If both sides may choose the source, let the comparator emit h instead of s at the same u. Its entire cropped signal bank is then h. The bound in CME2 is unchanged since the disturbance estimate uses only the normalization of b. Now p=u, so the same pilot and swap estimator on the signal bank alone has variance bound [.0002+.955(B+.005)]/[49000(.90·.01)²], strictly smaller than the assisted variance bound above, with unchanged bias bound. This defeats extension of the .0113 lower bound to freely reprogrammable sources. It does not rank the two optimal receivers by their upper bounds. The certified advantage concerns recovery for a fixed real emission pulse.

## OPEN

Test whether a physically justified source constraint protects the comparison. Account for correlated thermal trials, finite memory preparation and control error. The result is two-channel estimation with holes and a specified receiver comparison, not universal single-electron phase reconstruction or a completed hardware gate.
