# CLOSED · A causal finite filter bank and its interaction price

## Record check

[532-1](../phase-532-multipass-reference/FINAL-MEMO.md) reopens on causal approximation. [285](../phase-285-lossy-router/FINAL-MEMO.md) already uses matched return. Here a positive polynomial partition permits a 256-channel realization on 65536 cells. [Search limits](bibliography/). Priority OPEN. Taper, tolerances, compression and query test are post-design. The model is ideal stationary single-particle scattering on chiral delay lines. No claim of available hardware.

## CPB1 · NO-GO · Exact spectral steps

Use MAR1 cells indexed by n=dj+q with d=256, N=d², centers n/(4N) and full width 1/(32N). A finite feed-forward sum of delayed copies has an entire scalar transfer in frequency. If it equals a prescribed constant times a common delay on one open cell, the identity theorem fixes that multiplier on every cell. Therefore no such transmitted block realizes the exact step for θ different from zero modulo 2π. Ancillary output ports do not change this argument for the matched scalar block.

## CPB2 · PROVED · Positive partition with small wrong-band weight

Write z=exp(i8πx), with negative Fourier exponent for arrival. A factor z delays a wave by 8π. Let a=4N, M=24N, B=6(a−1). Define b_m by

    Σ b_m z^m = ((1+z+...+z^(a−1))/a)^6,    m=0,...,B.

Use the unit vector b/‖b‖, delay coordinate m by m steps and apply the inverse discrete Fourier matrix of size M, padding with zeros. Output l has power

    p_l(x)= |Σ b_m exp(2πim(4x−l/M))|² /(M Σ b_m²).

The powers sum to one. Assign l to the nearest circular grid center 24n (ties fixed), then to label j=floor(n/d). Let W_j be the sum of powers for label j. These are nonnegative Laurent polynomials of degree at most B.

On cell n, the circular distance from 4Mx to 24n is at most 24/16. Any incorrectly assigned center therefore requires distance r from 4Mx to l at least 12−24/16=10.5. By Cauchy–Schwarz M Σ b_m²≥1. The geometric sum and |sin(πr/M)|≥2r/M for r≤M/2 give p_l≤(M/(2ar))^12=(3/r)^12. At most two grid points have distance in each half-open unit shell. Hence

    1−W_j ≤ 2 Σ_{s≥10}(3/s)^12 ≤ 2(3/10)^12(1+10/11) = ε.

The final bound follows from the integral tail. The Fourier network itself is an explicit realization with M ports.

## CPB3 · PROVED · Compression and causal return

There is also a d-port realization. For each nonzero W_j of actual degree b, multiply by z^b. The resulting polynomial has nonzero constant term, roots off the unit circle in reciprocal conjugate pairs by Hermitian symmetry, and unit-circle roots of even order by nonnegativity on the circle. Form a polynomial f_j of degree b by taking one member per pair and half the multiplicity on the circle. Then z^b|f_j(z)|² on the circle extends to a polynomial with exactly the same roots and degree. Matching at one positive point fixes a positive square scale for f_j. Zero and constant powers are immediate. Thus the column f has norm one on the circle.

For actual column degree h>0 its outer coefficient vectors satisfy f_h* f₀=0 by the constant norm. Let P project onto f_h. Multiplying by I−P+z⁻¹P kills the highest term without creating a negative power. Iteration leaves a constant unit vector. Complete that vector to a constant unitary and reverse the steps with factors I−P+zP. This yields a unitary polynomial matrix V of degree ≤B with first column f. Each factor is a constant basis change, one positive delay and the inverse basis change. No numerical root-solving accuracy is assumed. This is an existence and resource proof, not a fabricated list of splitter settings.

Insert the path phases diag(exp(ijθ)) and return by z^B V(z)* on the circle. The latter is causal: replace each inverse delay factor by z(I−P)+P in reverse order and pad unused degree with common delays. For first-port input and matched first-port output, stripping z^B gives

    Tθ(x)=Σ_j W_j(x) exp(ijθ).

Hence |Tθ−exp(ijθ)|≤2ε on cell dj+q. All other outputs are flagged dumps. The compressed bank uses at most 2B delay stages (including padding) and d paths per layer. The reference and shorter schedule must receive matching common delays so that both settings have the same residual timing law. Two banks have nominal common delay 2B·8π < 79092289 envelope units excluding the phase sections and readout. Individual histories may take up to twice this delay. Constant carrier phases are compensated. The common delay is removed analytically by shifting the time origin of the compensated experiment, not by advancing any signal.

## CPB4 · PROVED · Coverage under aggregate error

Allow uniformly at most 1/50000 additional matched amplitude error per bank on occupied cells after compensation. Assume stationary contractions, no return from dumps, independent uses with no memory, and the other MPR1 noise and loss hypotheses. Write e=2ε+1/50000. Telescoping the transmitted scalar products gives vector error ≤re on r uses by Plancherel. By purification this also bounds the transmitted parts for mixed inputs. Assign zero harmonic to every dump. For any bounded complex readout of modulus ≤1, changing two transmitted vectors of norm at most one changes its expectation by at most twice their distance by expanding the quadratic form. The same bound applies to the finite-window readout. On the pair the additional bias is at most 6e, including any unobserved change of transmission, without renormalizing successes.

The [check](checks/bank.py) repeats MPR2 with radius 1.5·0.024+4b+6e < 0.036416 where b is the ideal timing tail. This is below 0.057 sin(0.7), and the guaranteed contrast exceeds the threshold plus the enlarged radius. Thus the same high-contrast regime and conditional drift assumptions give correct reporting above 99.5 percent within 7/640 radians in 60000 attempted shots. See the [receipt](experiments/bank.txt). This does not extend the exact marginal identity to the approximate output. For any bare measurement including the dump flag the single-use event probability differs from the ideal by at most 2e: use the transmitted effect directly if dump is excluded and the complementary effect otherwise. Do not infer that repeated bare records are perfectly blind.

## CPB5 · PROVED · A phase bank is not a unit query

One physical idealization is a dispersionless forward channel with equation i∂tψ=−iv∂sψ+V_j(s)ψ, v>0, on each path. Integration along characteristics over a common length gives a delay and factor exp(−i∫V_j ds/v). A replicated unknown potential with integral −θ in these units on each of j equal sections, padded by 255−j free sections, realizes the required phase. This uses an effective chiral envelope model, no reflection, equal transit speeds, identical samples of the unknown interaction, and coherent compensation of common delays. It does not derive such replication or a semibounded microscopic Hamiltonian. The energy-domain network acts unitarily also by restriction to positive energies. The chiral transport equation alone does not enforce a filled sea.

For a forward elementary query diag(1,exp(iθ)) with arbitrary θ-independent routing and ancillas, amplitudes after Q sequential query layers are polynomials in exp(iθ) of degree at most Q by induction. Parallel routing through one conditional layer on a single electron counts once. For normalized incident packets at labels 0 and 255 take the matched overlaps with their respective delayed ideal packets, stripping only the known delays. Their product (last times conjugate first) has harmonics at most Q in absolute value. Uniform error e per packet even up to a common unknown global phase implies this product is within 2e<1 of exp(i255θ) by contraction. If Q<255 its 255th Fourier coefficient vanishes, contradicting this uniform bound by integration. Thus 255 layers are necessary for this uniform bank specification, and the conditional sections above suffice in the ideal model. This is not a lower bound for every phase estimator.

The MPR2 schedule requests 90000 banks or 22950000 elementary phase layers at full depth. The 100000-shot limit counts preparations, not elementary layers. Absorption, phase noise, stability of millions of delay stages and the cost of physical replication remain unverified. Next test whether a smaller code or a different interaction can reduce those costs while retaining a matched equal-marginal claim.
