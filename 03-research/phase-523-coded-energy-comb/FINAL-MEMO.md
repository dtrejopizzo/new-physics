# CLOSED · A coded continuous phase with a macroscopic receiver gap

## Record check

[522-1](../phase-522-timing-moment-test/FINAL-MEMO.md) reopens by changing the common source and bounding a fourth moment instead of near equality. [Search limits](bibliography/). Priority OPEN. Comb parameters, loss and offset stress are post-design. This does not improve the certificate for the original signal.

## CEC1 · PROVED · Uniform passive ceiling

Keep the two rails, carrier, measure μ and reference h of [EFC1](../phase-518-energy-fibre-control/FINAL-MEMO.md). Take carrier above 6π/5+1. Use Q=509, d=255, δ=1/(4Q), w=δ/32 and c_j=δ n_j with n_j=j² mod Q for 0≤j<d. Translate the normalized packet

    f(r)=√(4π/w) cos(πr/w) on |r|≤w/2, zero outside

to c_j and superpose with coefficients exp(ijθ)/√d. These disjoint cells have distinct centers. The [exact check](checks/comb.py) also enumerates all 32640 unordered pairs including repetitions and verifies uniqueness of (j+k,n_j+n_k mod Q). Score an estimate within circular distance π/d of θ. Both classes receive this same continuous family and h, possibly multiplied by exp(−iτx) for a fixed reference offset |τ|≤1/10.

Grant the passive class of [PTF1](../phase-521-passive-timing-bound/FINAL-MEMO.md) total energy E, ordered ports and unwrapped relative time z. Use positive Fourier exponent in x. At each output write a_j,b_j for the Fourier amplitudes of the direct and exchanged terms including sign, isometry and 1/√(2d), excluding exp(ijθ). Integrated over z, μ(E) and summed over ports, S=Σ(|a_j|²+|b_j|²) has integral one by Plancherel.

Translate the entire score integral by z→z+u_l for each integer |l|≤254, u_l=2πl/(Qδ), retaining the decoder at the translated argument. Average these equal integrals. Replace the translated amplitude by

    p_l=Σ exp(ijθ)[a_j exp(2πi n_j l/Q)+b_j exp(iE u_l−2πi n_j l/Q)].

Indeed the direct x lies within w/2 of c_j and the exchanged x within w/2 of E−c_j. The phase replacement error in L² is at most |u_l|w/2 by Plancherel. Cells within an orientation are disjoint and opposite orientations have orthogonal port tensors at each energy even after the isometry. Thus the replacement preserves global norm one for every θ,l. The change in any event probability is bounded by this L² error by half the L¹ difference of squared moduli and Cauchy–Schwarz. Averaging costs at most πw/(2δ) since mean |l|≤Q/4.

At fixed unshifted output average over uniform θ and l. For the direct sum alone the fourth moment is 2(Σ|a_j|²)²−Σ|a_j|⁴ by the pair check and character orthogonality. The reflected sum has the same formula with b since the common E phase cancels. The L⁴ triangle inequality and (√A+√B)²≤2(A+B) give fourth moment at most 8S² for their sum. The decoder arc indicator has second moment 1/d even when its center depends on l. Cauchy–Schwarz bounds the approximate mean score density by √(8/d) S. Integrate and use worst ≤ mean, also conditioning on any independent receiver randomness. Hence even lossless passive success is at most

    √(8/d)+π/64 < 0.227108.

## CEC2 · PROVED · Coherent energy transfer

Copy the occupied signal cell into a degenerate d-level register by controlled permutations from label zero. Conditional on j shift signal energy by −c_j and reference by +c_j. These are total-energy invariant unitaries on the distinguishable rail sector. At each physical total energy H use translation modulo H in the first physical energy on (0,H), with no wrap on the prepared support by the carrier margin. Extend by identity on other occupation sectors. This charges joint coherent transfer up to 1/4 on the input, with no claim of small transfer on arbitrary inputs.

The signal now factors out. Reference overlaps at separation s have real part at least

    R=(23/24)(15/16)(1−1/3200)

by the common plateau of length at least 2π−1/4, nonnegative tapers, γ=16/15 and cos(τs)≥1−(τs)²/2. Measure the label with effects |vφ><vφ| dφ/(2π), vφ_j=exp(ijφ), normalized by orthogonality. Integrating over the correct arc pairs conjugate terms and gives for every θ

    success ≥ 1/d + (2R/d²) Σ_{k=1}^{d−1}(d−k) sinc(k/d) > 0.694678,

where sinc(t)=sin(πt)/(πt). All weights are positive. The check uses 3<π<22/7 and the alternating lower polynomial through degree six in πt (decreasing tail), decreasing in squared argument by the checked negative derivative discriminant. Clip below at zero.

Even with independent flagged survival 4/5 per electron and uniform fallback on any failure, success exceeds 0.446005. The [receipt](experiments/comb.txt) certifies a gap above 0.21889 against the ideal passive class. This comparison grants more survival to the passive receiver and more coherent control to the transfer receiver. It concerns phase estimation on a specified code, not arbitrary wave functions or sharp canonical pairs.

## OPEN · Physical price

The signal rms time about launch is π/w=65152π in reciprocal envelope units by the weak derivative norm (zero boundary traces and disjoint cells). Long tails are allowed. No finite gate, control slew, thermal sea, or laboratory implementation has been certified. Next bound the gap with finite launch duration and finite interaction time separately. The four pillars remain open.
