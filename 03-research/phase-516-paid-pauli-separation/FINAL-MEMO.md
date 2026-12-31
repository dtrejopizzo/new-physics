# CLOSED · Paid minimax separation in a structured lossy device

## Record check

[515-1](../phase-515-internal-loss/FINAL-MEMO.md) reopens with pilot counts, bounded phase error and timing noise. [Search](bibliography/). Priority OPEN. The parameter box, allocations, index cut and choice of orthogonal marginal pair are post-design. We specialize the ILX3 response family. The result is an upper bound against an ideal marginal lower bound, without a claim about all coherent receivers.

## PPS1 · PROVED · A continuous source class with a marginal floor

Use the [TPRX1](../phase-512-three-port-reference/FINAL-MEMO.md) frequency convention μ=dx/(2π), x in [−π,π], with known positive carrier and second time moment ≤M²=5/4. Loss is root expected squared Hilbert-Schmidt distance to the input density operator. The source is any mixed state in this ball. Within it take the two pure packets (e₁±i e₃)/√2 for the real normalized Dirichlet modes e_j=√2 sin(j(x+π)/2). They are orthogonal and their derivative energies equal (1+9)/8. They have equal energy densities. Both modes are even on the band, so their inverse transforms are real before the common carrier, yielding equal time densities as well.

Any adaptive schedule choosing a bare time or energy measurement per independent copy has identical records by induction, including any independent calibration records and classical processing. Even unlimited perfect samples give worst RMS loss ≥1/√2: average the two squared losses around their midpoint and use squared separation two. This does not apply to coherent processing before the marginal measurements.

## PPS2 · PROVED · Complete resource and nuisance model

The observed amplitude matrix on the band is √k [[1,1],[1,exp(−iθ)]], constant with unknown k in [.25,.285], |θ−π/2|≤α=.02 radians. It is a contraction since its squared operator norm is k(2+√(2+2 cos θ)). Hidden modes are empty. Assume ideal number and energy detection after this contraction with correct pair assignment, no background, and known band boundaries with L=256 equal cells. Only complete pairs in the source square contribute, all others give zero. This includes lost electrons in the denominator. Each input has one electron. Use reference h of TPRX1 on input two with phase exp(i(τ+J)x), unknown |τ|≤t=.1 and fresh independent symmetric J with RMS ≤σ=.02. Its characteristic function χ satisfies |1−χ(u)|≤σ²u²/2. Timing parameters are in envelope Nyquist units. The same law persists between pilot and source, except for a commanded relative phase slope. This assumes an accurate actuator and repeatable reference envelope.

Use m=15000 independent pilot pairs with h also on input one. On n=35000 independent signal pairs put the unknown source on input one. The pilot controls the second rail alone. Count both inputs for exactly 100000 electrons.

## PPS3 · PROVED · Simultaneous gain and timing calibration

Use random ordering with energies x,y, ports a,b indexed 0,1. Write u=y−x, d=sign(cell(y)−cell(x)). Set γ=16/15, q=2k²/γ² with endpoints q_min,q_max. On pilot trials let C indicate a complete in-square different-port pair and H=d(1_{10}−1_{01}) there, zero otherwise. Expanding ILX1 for the flat pilot plateau gives

    E C = q [1−cos θ ∫ χ(u) cos(τu) dμ²],
    E H = q sin θ ∫ d χ(u) sin(τu) dμ².

Indeed the two different-port densities are k²/γ² times one minus χ times cos(τu∓θ), with minus for 01. Project the sample mean of C onto the q interval to obtain q̂. Put g=q/q̂. Since H²≤C and |cos θ|≤α,

    RMS(g−1) ≤ G = √[q_max(1+α)/m + q_max² α²]/q_min.

Define F(z)=∫ d sin(zu) dμ². The triangular gap law gives E|u|=2π/3, E u²=2π²/3 and E|u|³=(2π)³/10. As in RCR4, F′ on [−t,t] is bounded below by s=2π/3−(2π)³t²/20−2π/L²>0. Project the sample mean of H divided by q̂ onto the range of F and invert to obtain τ̂. By adding the centered H fluctuation, its bias relative to qF(τ), and the random gain error times F(τ), the RMS timing error is at most

    U = [√(q_max(1+α)/m)/q_min
         + (q_max/q_min)(α²/2 + π²σ²/3) + (2πt/3)G]/s.

Here 1−sin θ≤α²/2. The denominator is bounded deterministically, so no independence of the two estimates was used.

## PPS4 · PROVED · Finite uniform recovery

Apply slope −τ̂ on the reference. Use the ILX5 weight replacing k² by γ² q̂/2. Conditional on pilots its complex signed density is

    g [(1−cos θ) Re W + i sin θ Im W],
    W=ρ(x,y) exp(i(τ−τ̂)u) χ(u).

This follows by taking the two same-port terms minus both different-port terms for the real contrast and subtracting the two different-port terms for the imaginary one. The direct terms cancel. First separate (g−1)W, then g times the quadrature distortion. Since ‖ρ‖_HS≤1 and RMS(g)≤1+G, the RMS discrepancy from ρ is bounded by

    B=G+(1+G)α+2πU+2π²σ².

The last terms follow from the maximum absolute gap. No independent multiplication of random error bounds is needed.

The integrated real part of W is nonnegative and ≤1, being an average of expectations on normalized constant-modulus modes. Hence the complete in-square probability is ≤4k²/γ (interference subtracts a nonnegative multiple), and its different-port part ≤2k²(1+α)/γ. Squared weight is g²γ²/(4k⁴) on complete pairs counted once plus the same contribution on different ports. Thus the expected conditional variance of each averaged Fourier coefficient is ≤(3+α)γ(1+G)²/(2k_min² n).

Use TPRX2 with R=8, w_j=max(1,|j|), retaining D_R ordered entries w_i w_j≤R. Conditional fluctuations are centered, omitted entries orthogonal to retained ones and cell projection contracts the signed-density error. Including physical projection as in TPRX2, the resulting RMS bound is

    √[D_R (3+α)γ(1+G)²/(2k_min² n)
       + (1+M²)²/(R+1)² + (√(8M²/L²)+B)²] + M²/(R+1)².

The [certificate](checks/paid.py) and [receipt](experiments/paid.txt) list pilot pairs, R, gain, timing and state RMS ceilings (last three in millionths). Only the stated structured model and ideal weight evaluation are certified. The bound is below .455 and below 65% of the marginal floor. This is a relative RMS reduction, not a classification probability. No claim of a gain over arbitrary signal-subspace measurements, a thermal sea, or laboratory validation follows.

## OPEN

Can the same separation be proved under measured frequency dispersion and imperfect pair resolution, and which coherent signal-subspace benchmark is appropriate at matched resources?
