# CLOSED · A causal three-port delay network

## Record check

[894](../phase-894-finite-response-harvest/FINAL-MEMO.md) FRCH1–3 give the noisy protocol but no finite failure response. Here construct an entire lossless transfer in the ideal delay model. [Search](bibliography/), [check](checks/network.py), [receipt](experiments/network.txt). Constants selected after design.

## CFCN1 · PROVED · Shorter balanced polynomial

Keep FRCH1 notation. On [l,b]=[1/200,8] there is a real polynomial R of degree ≤169 with 0.999≤√D R(D)≤1. For each t≥0 set

    z(D)=(b+l−2D)/(b−l),
    r_t(D)=[1−T_170(z(D))/T_170(z(−t²))]/(D+t²).

The numerator vanishes at −t², so the quotient is polynomial. For D in the interval the relative error from 1/(D+t²) is at most 2(39/41)^170 < 1/2000. Indeed T_n(cos θ)=cos(nθ) and T_n((w+1/w)/2)=(w^n+w^−n)/2 by the same recurrence, with w≥(√b+√l)/(√b−√l)=41/39 at the denominator. Integrate r_t against 2 dt/π and divide by 1+1/2000. Coefficients are integrable by interpolation at 170 distinct interval points since the values are O((l+t²)^−1). The elementary integral of the target is 1/√D, proving the bounds.

## CFCN2 · PROVED · Periodic success amplitudes

Use H(x)=sum_k h(x+512k) in place of the centered real spectrum h. For |x|≥7 the formula of [891](../phase-891-finite-clock-band-cost/FINAL-MEMO.md) implies |h(x)|≤0.01/|x|³ since √(0.1/6)·(1−1/784)^−1/16<0.01. Consequently on |x|≤9 the alias error is ≤4·0.01/500³<4·10^−10 using sum k^−3≤2 for positive k. On the entire fundamental interval use 256 instead of 500. Thus |H|≤√3.6+10^−8 globally. Periodization is continuous by uniform tail convergence. Integrating over a period and unfolding gives Fourier coefficients proportional to values of the centered pulse at multiples of 2π/512 by Fourier inversion. The pulse vanishes outside [−4π,4π], so H is a Laurent polynomial of degree ≤1024 in z=exp(i2πx/512).

Define D_H(x)=H(x)²+H(x+a)²+l with a=1/8. This lies in [l,b]. Use FRCH1's two amplitudes with H and R from CFCN1. Each is bounded by 1/√2. Each has Laurent degree ≤K=339·1024. Multiply both by z^K for a causal delay, using the convention that positive powers delay. At fixed residual energy the known relative phase from that delay is constant and removed on the token. Any known input centering phase can similarly be handled by a constant token phase because paired energies differ by a.

For analysis only compare with replacing H by h in the two numerators while keeping D_H. In the incident band the change of either D from its unperiodized value is below 4·10^−9 by the squared difference bound. Thus the comparison multiplier √D R(D_H) is between 0.998 and 1.001. Each comparison branch still has squared magnitude below 0.502 so their sum needs a separate contraction check: for each branch the unscaled fraction h_shift²/D is at most 3.6/(3.6+l), and the actual squared scaling is ≤1+4·10^−9/l. Their product is below one. Hence the comparison is contractive. On paired residuals this comparison produces a perfect balanced token. FRCH2 applies with 0.998 replacing 0.999 in the good success bound, still above 0.36. Unpaired strips retain the same incident mass bound.

The operator norm difference of the two success maps on the incident band is ≤4·10^−10/√l <6·10^−9 by orthogonal outputs. For a unit input including any spectator the two subnormalized success density matrices differ in trace norm by at most twice that number by expanding the outer products. Failure discards the input and records only a flag, so its difference is bounded by the same amount by partial trace of the success difference. Telescoping 6000 trials costs at most 0.000144 in expected score. This avoids any derivative estimate on the high-degree polynomial.

## CFCN3 · PROVED · Failure and unitary completion

Write A,B for the actual delayed branches. The nonnegative Laurent polynomial 1−|A|²−|B|² has degree d≤2K and equals |C|² for a causal polynomial of degree at most d. Indeed for nonconstant actual degree d multiply by z^d. The ordinary polynomial has nonzero constant and reciprocal conjugate root pairs by coefficient symmetry. Unit-circle roots have even order by nonnegativity along the circle. Choose one root per pair and half the multiplicities on the circle. Their monic product times its reversed conjugate has the same roots, and the remaining scalar is positive by evaluating the Laurent identity at a nonzero point. Absorb its square root. Constants including zero are immediate.

The column v=(A,B,C) has unit norm on the circle. For degree m>0 its top coefficient is orthogonal to its constant coefficient by the mth harmonic of that norm. Project onto the top coefficient with P. Multiplication by I−P+z^−1 P removes the top degree without a negative power and preserves norm. Iteration reduces to a constant unit vector. Reverse the steps, completing the constant vector to a unitary and using factors I−P+zP. Each is a static basis change, one delay and the inverse basis change. The third port is failure. This constructs a causal, lossless full scattering matrix in each total energy fiber, with the second port transferring a to the token. All three channels are assumed open throughout the occupied band, with ideal dispersionless delays, stationary mode converters and orthogonal discarded loss records. It is a transfer model, not a local material Hamiltonian.

At most 694272 delay factors of length 2π/512 are needed, with total response ≤2712π in ℏ/δ units versus 319992π for the earlier success-only upper bound. These are construction budgets, not minimum delays.

## CFCN4 · CONDITIONAL · Physical time accounting

Use the FRCH3 diffusion assumptions. Its bound less 0.000144 still exceeds 0.483. If phase diffusion is Brownian with unit-gap coherence exp(−t/T₂), the increment variance over duration t is 2t/T₂ by the Gaussian characteristic function. Thus sufficient conditions are T₂≥8·10^8 t_load and T₂≥8·10^6 t_read for the actual loading and reading slot lengths. For sequential nonoverlapping slots allocating 2712π ℏ/δ to the network alone, that allocation contributes 8·10^8·2712π ℏ/δ to the sufficient loading lifetime budget. Include emission, guard time, propagation, control and reset in the actual slot. Noise is applied between ideal memory updates, with no noise on the propagating branches. Neither a measured T₂ nor a necessary lifetime follows.

## OPEN

Test smaller networks, branch dispersion and memory noise during gates. The certified response is finite but the element count and coherence budget remain substantial. No realistic device claim or priority clearance. All gates OPEN.
