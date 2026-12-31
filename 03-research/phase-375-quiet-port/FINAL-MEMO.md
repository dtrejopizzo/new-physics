# CLOSED · A quiet temporal port per channel

## Record check

[374-1](../phase-374-hybrid-angle/FINAL-MEMO.md) reopens with a different source, discarded port and empty capture memories. This is not a perturbation of the previous code. [Search](bibliography/). Priority OPEN. The weighted derivative argument was added after the statistics to check whether the bandwidth cost moved into the source. [Exact checks](checks/) use rational exponential series bounds. All frequencies are cycles per time and all spectral bounds are second moments, not hard cutoffs.

## QPT1 · PROVED · Source and new readout

Keep the CHR1 parallel channels and disk of radius r=.35 with covariance I/2+θ₁σ_x+θ₂σ_y on the two incident f modes. Use G6a coordinates as in CHR1, now with Gaussian variance σ²=6.25 in z for the squared profiles a,h, means μ=log(198)−3.125 and −32. Keep

    ρ=〈a,h〉, s=(a+h)/√(2+2ρ), g=(1+exp z)s,
    u=1/〈s,g〉, f=√u P₊g, Qf=√u s.

Here Q denotes restriction to the aperture, and aperture inputs to P₊ are zero extended. The source and the two complementary seas are independent as in CHR4. In particular the source replaces the two f orbitals, leaving the thermal covariance compressed on their orthogonal complement. No source correlation with the reference is required.

Since 2<μ<3, the overlap is exp(−(μ+32)²/50)<10⁻⁹. The exponential moments of a²,h² are 198 and exp(−28.875)<10⁻¹¹, respectively, and that of ah is below ρ by the negative midpoint exponent. Hence .009999<u<.010001. Put m=〈s,A s〉 for the compressed step A. The logistic function has expectation at least 1/2 on a² by monotonicity, symmetry about μ and λ(z)+λ(−z)=1. On h² use λ≤exp z. Positivity of the profiles gives

    .2499<m<.50001,   p=|〈h,f〉|²=u(1+ρ)/2.

Measure only h in each channel after the same two Pauli rotations as CHR2. The restricted signal comparator can measure both s orbitals perfectly, including collective processing across copies. The h port is not in that bank. It sacrifices about half the cropped signal amplitude squared to suppress occupation noise. Unlike CHR2 there is no sum over two temporal ports.

## QPT2 · PROVED · Thermal population without a low-energy assumption on f

Let F be the Fermi occupation at thermal frequency τ, τT≤.01, including the sharp limit, and let H be the Fourier transform of h. The negative-frequency mass of H is below 10⁻¹¹ by QPT1. For y=Tν, the dimensionless amplitude H(y/T)/√T has derivative bounded by π using the centered aperture and Cauchy–Schwarz. Its modulus at zero is below .001, since otherwise a left interval of length .001/(2π) contributes at least .001³/(8π) to the negative mass. Integrating the squared upper envelope (.001+πy)² on y>0 against exp(−y/.01) gives

    ||√F h||² ≤ 10⁻¹¹ + .01[.001²+2π·.01·.001+2π²·.01²] < .0046².

Because f has strictly positive frequency support up to a null set, ||√F f||²≤1/2. The actual complementary bath contribution after mode replacement is therefore

    B=||√F (h−f〈f,h〉)||² ≤ (.0046+√(p/2))² < .00299209.

This bound permits unknown common temperature. It does not assume that formation of the incident orbital at nonzero temperature occurs spontaneously.

## QPT3 · PROVED · Hybrid risk with two counters and finite gain tolerance

Let the transmission η be common in [.945,.955] with empty replacement memories. Use 50000 fresh copies for each of the two axes. If Z is half the difference of the two counts after rotation j, its mean is ηpθ_j. Set q=η(B+p/2). The joint covariance in the axis basis has diagonal q±ηpθ_j and off-diagonal modulus ηp|θ_other|. Wick gives

    Var Z = [q(1−q)+(ηp)²(θ_other²−θ_j²)]/2.

Use one prescribed divisor γ=.00475 for each sample mean. With stationary common parameters the quadratic corrections cancel on summing. The worst total mean square is bounded by

    .955(.00299209+p_max/2)/(50000γ²) + r² max |ηp/γ−1|² < .0047,

where p_min=.009999/2 and p_max=.010001(1+10⁻⁹)/2. The estimate needs no pilot given those tolerances. Certifying them experimentally is not priced.

For the sharp nominal nuisance the aperture signal eigenvalues m+u/2±u r lie within .25 of half filling by QPT1. Hence the radius-oracle lower bound HYA1 for adaptive allocations between ideal signal states and separate channel-phase-invariant classical records is

    L=1/[2·100000·.010001²/(.25−.25²)+1/r²] > .0087.

The certified upper bound is below .55 L. This covers arbitrary collective measurements on the signal copies. It excludes coherent return from the marginal branch and interferometers mixing channels before marginal counting. This new design has higher absolute risk than HYA2. No advantage over unrestricted incident access is implied.

## QPT4 · PROVED · Bandwidth of detector and incident electron

In the x representation of G6a the temporal aperture amplitude b is represented by ψ(x)=b(t(x))√(dt/dx). Let W=T dx/dt=2+2 cosh x. The image of T times the physical time derivative is

    Dψ=Wψ′+sinh(x)ψ.

The sign convention can reverse x or z without changing the estimates. Choose inverse phase exp(izx/(2π)). For each normalized Gaussian component with mean z₀ the x density is normal with variance V=π²/6.25 between 1.5 and 1.6. Its logarithmic amplitude derivative is −x/(2V)+i z₀/(2π). CHR5 gives smooth zero extension, also for g. In particular differentiation commutes with the full-line projection P₊, and QP₊g=s implies QP₊g′=s′ inside the interval. Plancherel and the support of g′ yield

    ||T f′||² = u 〈Dg,Ds〉 = u [||Ds||² + ||exp(z/2) Ds||²],

where Dg,Ds here denote the transformed derivatives, with the exponential multiplier applied in spectral coordinates. To see the second equality, multiplication by exp z translates the inverse transform by −2πi. The coefficients W and sinh have that period. Thus Dg=(1+exp z)Ds. Translation by −iπ for exp(z/2) replaces W by 2−2 cosh x and sinh by −sinh. These translations hold directly by Gaussian Fourier inversion, also after multiplying by polynomials and exp(±x), so no domain extension to arbitrary L² profiles is used.

For either unshifted or half-shifted derivative the absolute coefficients are bounded by W and W/2. The half-weighted normalized component has spectral mean z₀+6.25 and unchanged variance. Both sets of means have absolute value at most 32. With X normal of variance V, W≤4 exp|x|, and E exp(±2X)=exp(2V), the derivative norm per normalized component is at most

    4√(2 exp(2V)) [1/2 + 32/(2π) + √(V+4V²)/(2V)] < 191.

Here the last term uses the second moment of each exponentially tilted normal. Thus the detector waveform h has rms frequency about zero below 191/(2πT)<31/T. For s, sum the two component norms. For each weighting the squared sum of component coefficients is bounded by twice the sum of squared coefficients, itself before doubling no larger than the squared weighted profile norm because the spectral overlap is positive. Consequently

    ||T f′||² ≤ 2·191² u (||s||²+||exp(z/2)s||²) = 2·191².

The incident electron has rms frequency below 44/T. This bound concerns the normalized excess orbital, not the filled sea. Both bounds include carrier costs.

## QPT5 · PROVED · One-memory coupling limits

The h amplitude obeys √T |h|≤2 exp(|x|/2−x²/(4V))<3, dropping the normalizing factor (2πV)^(−1/4)≤1. Also

    T^(3/2)|h′| ≤ 8 exp(3|x|/2−x²/(4V)) [5.6+|x|/(2V)] < 2400.

Complete the square at 3V. The remaining absolute deviation divided by 2V times its Gaussian factor is ≤1/√(2Ve)<.5, and exp(9V/4)≤exp(3.6)<37. Apply DPA4 separately in the two rotated channels. With scalar denominator R(t)=√(1−η∫_t^{T/2}|h|²)>.21 and coupling κ=√η conjugate(h)/R, the drift is −|κ|²/2. The prescribed controls satisfy

    √T sup |κ| < 15,    T^(3/2) sup |κ′| < 13000

by differentiating R and bounding 2400/.21+27/(2·.21³). Coupling and first derivative vanish at the endpoints. These are sufficient caps in the passive Markov memory model, not a hardware demonstration. The rms bounds on h and f are not bandwidth limits on κ.

## OPEN

Quantify common versus differential calibration errors and the cost of a realizable thermal replacement source. At T=1 ns the detector and incident rms upper bounds are 31 and 44 GHz respectively but the assumed thermal frequency is at most 10 MHz. A different aperture trades all these requirements together. No independent hardware or priority audit is complete.
