# CLOSED · One timing bit separates two control classes

## Record check

[527-1](../phase-527-timestamp-slew/FINAL-MEMO.md) reopens by testing an explicit timed decoder at low slew. Keep [TSF1](../phase-526-trigger-slew-frontier/FINAL-MEMO.md), including the same two inputs, ideal paths, independent flagged survival, uniform fallback, fixed port detection and no joint scattering. Compare identical speed caps. [Search](bibliography/). Pairing, sign rule, target and speed values selected after design. Priority OPEN.

## OBB1 · PROVED · Port-only gap estimate

In TSF1 let K=i∂t act on vector H¹. For the contracted decoder harmonic conjugated by U(t), write B for its multiplication operator. Its commutator form has norm at most 2v, as proved there. Compress between two different spectral cells of K. If the upper interval starts at a and the lower ends at b<a, let X denote this off-diagonal block of B. The compressed K operators K₁,K₂ are bounded and Y=K₁X−XK₂ has norm ≤2v. Differentiating exp(−sK₁)X exp(sK₂) and integrating from zero to infinity gives

    X = ∫ exp(−sK₁)Y exp(sK₂) ds,    ‖X‖ ≤ 2v/(a−b).

Indeed the product of exponential norms is bounded by exp(−s(a−b)). Reverse order by adjoints. This removes the spurious width term at zero speed. Dropping sinc factors in the TSF1 uniform prior bound therefore gives a worst success ceiling

    P₀(v) = 1/d + (16/25) d⁻² Σ_{j≠k} 2v/(δ|n_j−n_k|−w).

This covers stationary preprocessing with arbitrary dispersion and any number of output ports. All denominators are positive. A uniform guess attains the zero-speed value exactly.

## OBB2 · PROVED · Stationary sorter and a binary time record

Use the [TPRD1](../phase-525-triggered-port-readout/FINAL-MEMO.md) sorter, with no triggered phase mixer. Pair ports j,j+1 for j=0,2,...,252. In each pair use the fixed phase POVM with vector (1,exp(iβ)) and measure dβ/(2π). It is normalized by integration. Equivalently choose a uniform classical phase in [0,π) before the shot and measure the corresponding balanced two-port basis, adding π to the phase on the minus outcome. Keep this independent seed in both resource classes. Guess uniformly for all unpaired or unused ports.

Given the pair index compute only the following timing bit, where t,u are signal and reference arrivals and Δ=c_{j+1}−c_j can have either sign.

    b = sign cos(Δ(t−u−D)).

Report β for positive b and β+π otherwise. The zero set is null. This is one retained bit conditional on the pair index. It requires resolving a periodic predicate on the relative arrival, not a clock with a single threshold or one bit of internal memory. The port outcome and seed are separate. No time-controlled quantum mixing occurs.

First retain just correctly routed waves as a subnormalized amplitude. At t their common envelope is F(t−D), the Fourier transform of f(r)A(r) in TPRD2, times exp(ijθ−ic_j(t−D))/√d. Its squared envelope mass m is ≥1−ρ by TPRD2. Within a pair the normalized β density relative to uniform is

    1 + cos(θ−Δ(t−D)−β).

Integrating over the correct arc of radius π/d after the binary correction gives [1+sinc(1/d)b cos(Δ(t−D))]/d. The sign is independent of β. For every fixed u, the phase Δ(t−D) modulo 2π is uniform under the normalized squared envelope. Indeed all nonzero integer Fourier coefficients are overlaps of fA with its translate by an integer multiple of Δ. They vanish since |Δ|≥δ>w. Trigonometric polynomial density gives uniformity. Thus the average product of the sign and cosine is (2/π)cos(Δu), by integrating over the two half circles. Averaging u gives at least (2/π)R by the plateau overlap bound of CEC2, including the allowed launch offset.

Wrong routing cannot simply be dropped after a timestamp-dependent decision. For cap-free timing the correct component C and remainder W have global squared norms m and 1−m by disjoint spectral cells within each port. In the success effect the diagonal part is I/d exactly, including unused ports. The off-diagonal part is a direct sum over pairs of matrices with zero diagonal and off-diagonal modulus sinc(1/d)/d, by integrating the phase POVM at fixed times. Its norm is at most 1/d even though its sign varies in time. Replacing the full vector by C **only in this off-diagonal part** costs at most (2√ρ+ρ)/d by Cauchy–Schwarz. Consequently for every θ the full score is at least

    [1 + (16/25)((254/255)(1−ρ)sinc(1/d)(2/π)R − 2√ρ − ρ)]/d.

Here 254/255 is the paired fraction. Uniform fallback preserves the chance term.

## OBB3 · PROVED · A strict separation and its scale

The [rational check](checks/beat.py) uses π<22/7, sinc(1/d)≥1−(π/d)²/6 and √ρ<0.011. At v=1/100000 the [receipt](experiments/beat.txt) certifies P₀ < 0.004518 and binary timing success > 0.005294, a relative improvement above 17 percent and an absolute gap above 0.0776 percentage points. The timed receiver uses zero speed. Strict separation also holds at cap 1/50000. Thus for the post-design target 0.005 at the first cap, exactly one additional retained timing bit is necessary and sufficient within these classes. This is not the 0.327108 target of TSC2.

The phase dependence of the port coherence makes the bit useful. If Δ=0 the uniformity argument breaks. If the sign is replaced by a constant, the displayed cosine averages to zero on the correctly routed waves. No many-body advantage or hardware threshold follows. Next determine whether finite timing precision and finite record duration preserve the separation, and how much of the gain survives at higher speeds.

## OBB4 · PROVED · Finite relative-time counter

Post-design stress test. Use b=+1 outside 0≤t−u<2D and evaluate the cosine at the midpoint of each 1/4 tick inside. The bit defaults to positive before the trigger and after expiry. No separate validity flag reaches the decoder. A 24-bit elapsed counter suffices for 16 million ticks and expiry, excluding the predicate table. The midpoint angular error is at most 1/32. Under correct routing, conditional on u the uniform angle falls within this distance of the two sign boundaries with probability at most 2/(32π). The sign change costs at most twice this in contrast. For the outside window bound the unnormalized correctly routed mass directly. Jensen applied to the arm average representing F bounds its squared envelope by the average of shifted single-packet intensities. The same second-moment computation as TPRD3 now gives outside mass ≤((65152π+40)/D)². Charge twice this mass because a sign flip can reverse the cosine contribution. The earlier single-tail allowance was insufficient and is corrected in the check. The off-diagonal leakage bound still holds unchanged. The resulting finite-counter score still exceeds 0.005. The trigger and tick boundaries are assumed exact, with no jitter or path loss beyond flagged survival.
