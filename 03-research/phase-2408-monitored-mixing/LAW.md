# Phase information in the sum of two monitored positions
## Record check
[Design](DESIGN.md), [screen](bibliography/), [RV](../phase-2407-repulsive-revival/LAW.md), [LR](../phase-2403-local-routing/LAW.md). The weight, constants and loss budget were selected after design. This is an alternative estimation experiment, not an implementation of RV's local Bell test.

## MM2408A · CONDITIONAL · Experiment
Use RV physical indexing on two arrays 0,…,D, D≥1. Prepare a fresh input supported on |00>,|DD>, with arbitrary population t on the latter and lower-left entry z/2 in this order, |z|²≤4t(1−t). Allow a common spatial state. Apply a known relative phase shift multiplying z by exp(−iθ). This can be a diagonal endpoint phase before mixing; it commutes with difference pinching. Take independent repetitions, no environmental record. Monitor the difference of indices by perfect rate Γ Poisson pinches. Apply ωJ_x to the first array and −ωJ_x to the second, with J_x the real symmetric chain of LR2403C for m=D. Measure both final physical indices k,l individually. Both must be resolvable anywhere on their arrays. Independent erasures with known per-electron efficiency η give a zero score when either is lost.

This Hamiltonian acts on the full longitudinal wave packets by tensoring the site matrix with identity and adding the same quadratic kinetic generator in each guide (and identical free transverse generators). These commute strongly, so all formulas remain exact after tracing motion for arbitrary normal spatial inputs independent of the site state. The detector assumes complete collection of that motion. No finite support, thermal or calibration guarantee from RV is imported. In scaled units ω=6/D gives norm three per chain; linear one-unit up and down ramps meet the π peak and slew caps. The relative phase setting can separately use bounded diagonal pulses of constant duration.

## MM2408B · PROVED · Full finite-time likelihood
Each pinch is exactly the uniform phase average of exp(iαN) tensor exp(−iαN), by integer Fourier orthogonality. The random-unitary realization makes the two evolutions conjugates on every trajectory. By the symmetric tensor calculation of LR they are symmetric powers of a common two-level rotation and its conjugate. Put p equal to that rotation's 0-to-1 probability. The squared moduli of the evolved 0 and D columns at k are binomial laws with parameters p and 1−p. If (a,b) is the first spinor column, the second is (−b*,a*) up to global phase. Their pointwise cross product at k is therefore a common phase times (−1)^k binom(D,k)[p(1−p)]^(D/2). The conjugate array cancels that phase.

Consequently S=k+l is sufficient for this experiment: given S=s, the joint allocation has weights binom(D,k)binom(D,l)/binom(2D,s) independent of every unknown. With x=Re(z exp(−iθ)) and n=2D, the conditional sum law is
    binom(n,s)[(1−t)p^s(1−p)^(n−s)+t(1−p)^s p^(n−s)+x(−1)^s[p(1−p)]^D].
Averaging this expression over p gives the exact observed law. At any time the unweighted parity mean contains a population-independent background (1−2p)^n in addition to the phase signal; a random π reversal removes that background in expectation.

## MM2408C · PROVED · Uniform mixing for the required moments
Let y=1−2p, initially one, the vertical spinor Bloch coordinate. Conditional on the jump times, each kick randomizes azimuth uniformly. A subsequent horizontal rotation through angle β replaces y by y cos β+√(1−y²) sin β cos α for uniform α. For the Legendre polynomial P_j normalized at one, the conditional mean is P_j(y)P_j(cos β). To see this, the homogeneous extension r^j P_j(z/r) is harmonic by the Legendre differential equation. Rotation followed by azimuthal averaging stays harmonic and becomes axial, hence proportional to that same polynomial (the Legendre equation fixes polynomial coefficients up to scale); evaluate at the north pole. The same argument averaging (z+i x)^j, harmonic by direct differentiation, gives P_j(cos β)=mean[(cos β+i sin β cos α)^j]. Thus for j≥1 its modulus is at most 1−sin²β/4 by the square-root tangent bound. Starting at the pole, all gap factors multiply, including partial ramp gaps.

Take Γ≥ω>0. In the constant-speed plateau ignore the gap containing its start. After the first kick use the next m complete exponential gaps. With plateau length 2(m+1)/Γ the probability of too few kicks is ≤exp(−(m+1)/4) by the Poisson lower tail. On success bound the product by these m absolute factors and then drop the success indicator in the unconditional expectation over the extended Poisson process. For a gap τ, E sin²(ωτ)=2ω²/(Γ²+4ω²) by integrating the cosine. Therefore
    |E P_j(y)| ≤ exp(−m ω²/[2(Γ²+4ω²)]) + exp(−(m+1)/4) = b.
For any polynomial f(p) of degree ≤n and sup norm ≤1, the expectation differs from uniform p on [0,1] by at most δ=n(n+2)b. Indeed its Legendre coefficients have magnitude ≤2j+1 by orthogonality (from Rodrigues' formula, integration by parts gives norm squared 1/(2j+1) on the uniform interval). Sum from 1 to n. This controls bounded scores of S by B without claiming total variation convergence of p itself.

## MM2408D · PROVED · Exact uniform-limit inference
Integrating B by the integer beta integral gives
    Pr(S=s)=(1+x w_s)/(n+1),    w_s=(−1)^s binom(2D,s)/binom(2D,D).
The population t is invisible in this limit; the two quadratures identify exactly the disk coordinate z. With both quadratures and a fresh known sign reversal of the imprint, all distinct z are separated. The scalar Fisher information at x=0 is
    I=mean_uniform w_s²=binom(4D,2D)/[(2D+1)binom(2D,D)²]
by binomial convolution. For equiprobable orthogonal settings and recorded erasures the Fisher matrix at the origin is η² I times the two-dimensional identity divided by two. For parity alone define C=2^(2D)/[(2D+1)binom(2D,D)], so its signed output has uniform-limit mean 1/(n+1)+xC; more precisely its Fisher information at zero is C²/(1−1/(n+1)²). Use the latter expression for comparisons.

Use θ uniform on 0,π/2,π,3π/2, and report W=2 exp(iθ) w_S/(η² I) on joint detection and zero otherwise. Under uniform p, E W=z since mean w=0. Averaging opposite settings removes the linear term in the second moment. At finite time, C applies to the conditional expectations of w and w², which are degree ≤n and bounded by one. Hence |E W−z|≤2δ/I and E|W|²≤4(I+δ)/(η² I²). Project the mean of N independent reports onto the unit disk. Nonexpansiveness gives worst squared disk risk at most
    4(I+δ)/(N η² I²) + (2δ/I)².
This estimates a continuous coherence, not the entire unknown orbital.

## MM2408E · PROVED · Clock and budget
At D=1024, Γ=.24, ω=6/D, take m=ceil(80(Γ²+4ω²)/ω²). Then b≤2exp(−40). At η=.85 and N=15000 the disk risk is below .019. Unweighted parity retains under one tenth of the scalar information at zero. This uses 30000 input electrons, calibrated phases and efficiency, two arrays of 1025 resolved positions and a very long plateau (over one million scaled units). No claim of laboratory feasibility follows.

At fixed D, fixed target risk below one and fixed sufficiently large N, the same choice gives an upper duration of order Γ as Γ grows (choose N to cover the desired variance and increase 80 if needed for bias). Conversely RV2407F gives variation ≤4H²T/Γ for opposite phases in one trial, H the total hopping norm bound. Coupling N histories and applying DC2405D gives risk ≥1−4NH²T/Γ. Thus linear duration order is necessary and sufficient for this fixed-resource scaling, with different constants. Neither side proves a sharp time constant.

## MM2408F · NO-GO · Independent clocks
Independent rate Γ pinching on each array has the same individual dephasing as the difference monitor when the partner is localized. The exponential-weight argument of DC2405C applies with physical endpoints 00,DD because each chain still has opposite endpoints in the two alternatives. At Γ=.24 its independent-event tail exp(−2Γ·70) is smaller than DC's .12 example, so disk risk exceeds .999 for the same 15000 trials even with site-resolved readout. Thus the long clock by itself does not explain the recovery. This protocol uses conjugate evolution under a shared monitor. The prior strong-monitoring obstruction at bounded duration remains valid.

## MM2408G · NUMERICAL · Scope
[Checks](checks/control.py) certify margins and finite likelihood identities. Priority and control robustness remain open.
