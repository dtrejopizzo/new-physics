# Bounded carrier and a thermal loss port
## Record check
[Screen](bibliography/), [SF2741](../phase-2741-storage-frontier/LAW.md), [CM2740](../phase-2740-causal-memory/LAW.md). Reopen 2741-3 and 2741-6. Replace first derivative spectral bounds and explicitly include a release port. No optimization of the constants claimed.

## LR2742A · CONDITIONAL · Contract
Keep four synchronized independent lanes, the accepted-pair X comparison, source error 0.00001 and the 99 percent readout of SF2741. Use equal capture and release duration T with hold H. Extra vacuum damping during capture and storage has integrated number rate Λ≤0.04. During release one inaccessible parallel port per lane couples simultaneously with amplitudes √(1−ε)k to destination and √ε k to the lost port. Both incoming fields are independent with the same positive-temperature Fermi multiplier, ε≤10⁻⁸. This models a constant branching fraction throughout the pulse, not arbitrary intrinsic dissipation. All pulse bounds below are design choices.

## LR2742B · PROVED · Finite band
Use the unit envelope f(u)=C sin³²(πu) for 0<u<1, zero elsewhere, C²=2⁶⁴/binom(64,32)<16. Its weak derivative of order 32 has norm ≤(32π)³² by the finite Fourier series on the unit interval and vanishing boundary traces through order 31. After scaling by T and modulation at 34/T cycles per time, the spectral norm outside detuning 32/T is at most 2⁻³² by Plancherel. Smoothly taper to zero by detuning 33/T and normalize. Error is ≤2⁻³¹. Input and intended destination packets now have positive band [1,67]/T in ordinary frequency. The strictly compact temporal functions are control shapes; the positive-band packets have tails. Align the carrier sign with each branch. The sufficient angular detuning at the start of taper is 64π/T rather than the 10¹⁰/T estimate in SF2741, with different control caps.

## LR2742C · PROVED · Rates and slew
Use CM2740B's inverse pulses with residual exp(−6) and exp(−32). In dimensionless time write s=sin(πu), b=|k|√T. For s≥1/2 each one-sided integral of f² contains an interval of length s/(64π) adjacent to u on which sine is at least 63s/64 by Lipschitz continuity. Thus b²≤256π/s since (63/64)^64>1/4. Also |b'|≤32π b/s+b³/2 by logarithmic differentiation. For s<1/2 use b≤4 exp(16)s³² and bound the numerator derivative term by 128π exp(16)s³¹. Together b≤41 and |b'|≤43000. Hence peak amplitude ≤41/√T, peak number rate ≤1681/T, rotating slew ≤43000/T^(3/2) and modulated slew ≤52000/T^(3/2). Integrated total coupling action remains 38 per lane. For given amplitude and laboratory slew caps K,S one sufficient choice meets T≥max{(41/K)²,(52000/S)^(2/3)} as well as λ(T+H)≤0.04 for constant pre-release damping λ. These are not laboratory power estimates.

## LR2742D · PROVED · Thermal cost and column
Rotate destination and loss fields to the coupled combination and its orthogonal complement. Equal thermal multipliers leave the rotated inputs independent. Only the coupled field sees the lossless CM2740 evolution. Therefore the covariance excess on the destination is the coupled excess times 1−ε, including the contribution from the initial level. The CM2740C trace-class and first moment proof still works: the extended controls are C³¹. Integrating by parts 16 times in the simultaneous direction yields decay of order 16 in frequency difference for all needed frequency derivatives. After multiplication by the Fermi difference, applying two harmonic oscillator powers per variable and one frequency factor still leaves an L² kernel (polynomial degree at most nine). The resulting Hermite coefficient bound with exponent two on each index is summable. The emitted finite-rank terms have finite first moment. This controls destination one-body excess, not total drive energy.

By SF2741C the pre-release survival u≥0.96(1−exp(−6))−2·2⁻³¹>0.95. The initial memory column has real overlap at least √[(1−ε)(1−exp(−32))] × (1−2⁻⁶³) with the desired destination packet, using a real nonnegative spectral taper. Its vector displacement is below 0.000101 by the rational check. The four rotations of LT2739C and the source error therefore cost D≤0.000414 in half dual norm, with no access to the lost ports. Per-lane phase symmetry keeps success constant on the disk.

## LR2742E · PROVED · Ratio
With b₀=1−u/2 use t_±=b₀²/2 ± u⁴/(64b₀²) and P=12D/(1/4−D). By SF2741E the directional plus-to-minus ratio is at least

    [0.99⁴ t_+²/(t_++0.04)−P]/[t_−+P].

The [interval certificate](checks/) bounds this from below by 1.12 throughout 0.95≤u≤1, with the thermal loss port active. This is per accepted pair for independent rounds. It excludes the memory and unused fields from both receivers.

## LR2742F · PROVED · Scope
The certificate is continuous in the branching fraction, but the comparison by vector displacement pays a square-root penalty. It gives no necessity threshold. The carrier choice does not enforce a strict band limit on the coupling waveform. The pulse peak and slew caps differ from SF2741 and must not be combined with its smaller caps. Fixed losses unrelated to the programmed envelope, finite dispersion and a measured apparatus remain outside this test.

## LR2742G · NUMERICAL · Checks
[Exact arithmetic](checks/) verifies conservative pulse bounds, overlap and interval ratios. B–F DERIVED. Priority open.
