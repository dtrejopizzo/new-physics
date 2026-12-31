# CLOSED · A finite visibility and slew certificate
## Record check
[Coverage](bibliography/). Reopen [1719 C](../phase-1719-streaming-reflection/FINAL-MEMO.md) for unflagged memory noise. Register widths and timing examples selected after design. Priority OPEN.

## MF1720A · PROVED · Exact pulse feasibility in a specified control family
Use the alternating two-input banks, calibrated scores A,B and sine register of 1719 A–C with N=100000, b=N/2, M a power of two ≥4 and spacing h. Assume direct access to H(t)/ℏ=g(t) p⊗A in the rotating frame with p_j=h(j−M/2). Require unit pulse area, zero endpoints, |g|≤G and Lipschitz constant L, both caps positive. Units are inverse time and inverse time squared. The operator amplitude and slew are bounded by Mh times those caps since ‖A‖≤2. The shortest duration is
    t* = 2/√L if G≥√L, otherwise 1/G+G/L.
Indeed the largest possible area at time t is the integral of min(G,Ls,L(t−s)) over 0≤s≤t, namely Lt²/4 up to 2G/L and Gt−G²/L thereafter. Its unit crossing is attained by that envelope, and commutation gives the intended gate. Include other storage exposure t₀ per bank in τ=t*+t₀. This prices the envelope only, with no strict Fourier cutoff or synthesis of the generator.

## MF1720B · PROVED · Exact unobserved damping moments
Keep all physical bits in the cyclic reflected Gray encoding c(j)=j XOR floor(j/2). During each τ assume independent Markov dephasing in that basis with single-bit coherence exp(−τ/T₂), including any idle part, no flips or relaxation. Preparation and final measurement are ideal. Phase damping commutes through every diagonal coupling. Successive codewords differ by one bit since increment flips a trailing block and Gray differencing cancels all but its leading flip, including the cyclic endpoint. Two successive changes must be distinct by injectivity. Thus the forward cyclic shift S and its square acquire factors z=exp(−bτ/T₂) and z², as in [1403 A](../phase-1403-meter-dephasing/FINAL-MEMO.md).

For eigenvalue a of T=Σ A_l, let u=ha and let f_j be the sine amplitudes of 1719. The conditional first and second moments of the final statistic D=(S−S*)/(2ih) are
    z cos(π/M) sin(u)/h,
    [1−z²(C cos(2u)+w cos((M−2)u))]/(2h²),
where C=Σ_{j=0}^{M−3} f_j f_{j+2}, w=f_{M−1}f_1. Indeed the zero endpoint kills the one-step wrap but leaves one two-step wrap. These conditional moments are for the marginal meter alone, sufficient for the score residual since its pulled-back moments are functions of T. The second bank statistic is unchanged in marginal law since damping preserves all momentum populations. No error flag or postselection is used.

## MF1720C · PROVED · Fisher trace certificate
Put ε=bτ/T₂. In the purification residual argument of 1719 the x cost per input is E[D²−2TD+T²]/N using B's conditional moments. Equivalently take the classical marginal meter law and T spectral law, since all meter effects commute with T. The y cost is bounded by 32 E p² as before. We have
    C+w ≥ 1−2π²/M²,   w ≤ 2π²/M³
from ‖(S²−1)f‖≤2‖(S−1)f‖ and the endpoint formula. Hence the second moment exceeds sin²(u)/h² by at most (ε+π²/M²+2π²/M³)/h² using 1−z²≤2ε. The cross term increases the residual relative to the ideal sine statistic by at most (2ε+π²/M²) E T², with E T²≤N by directional contraction from the input Pauli sum (pull back the SLD measurement).

For a single centered A the absolute moments of order k≥2 are ≤2^(k−1) by the same variance bound and norm cap. Independent expansion of T⁶ leaves partitions 6, 4+2, 3+3 and 2+2+2, bounded respectively by 32N, 60N², 40N² and 15N³. Taylor's inequality |sin u−u|≤|u|³/6 now yields the per-input total gap bound
    h⁴(15N²+100N+32)/36
    + (ε+π²/M²+2π²/M³)/(Nh²) + 2ε+π²/M²
    + 32h²[(M²+2)/12−M²/(2π²)].
The last term uses the exact 1719 B momentum variance and sin v≤v for v≥0. Subtract this gap from 1.39−8δ under the bank error assumption of 1719 C. This is local Fisher trace at the disk origin. It compares to separate two-input banks only.

## MF1720D · NUMERICAL · Storage and pulse tradeoff
[Exact rational replay](experiments/local.txt) uses δ≤0.001 and T₂≥50000000τ. For M=64,h=1/800 the result exceeds 1.338, for M=128,h=1/1024 it exceeds 1.342. Both beat 4/3. For example G=1/tₚ and L=2/tₚ² give t*=1.5tₚ, so the requirement is T₂≥50000000(1.5tₚ+t₀). The register retains coherence z≥0.999 over the run. Halving that T₂ budget in the seven-bit example loses the certificate. The original thirteen-bit spacing yields a vacuous bound even at the larger budget because phase error is divided by h. Neither failure proves impossibility.

OPEN — compile the diagonal controlled score and sharp second readout with physically allowed electron interactions, charging preparation, timing, leakage and readout errors. No experimental feasibility, global optimality or pillar closure follows.
