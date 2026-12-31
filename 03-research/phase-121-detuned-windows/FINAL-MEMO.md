# CLOSED · Four drive intervals on one continuum stream

## Record check

[Design](DESIGN.md), [GS comparison](bibliography/), [CPS1](../phase-110-causal-phase-swap/FINAL-MEMO.md), [UCR1](../phase-116-uncertain-register/FINAL-MEMO.md), [WGC2–3](../phase-111-weak-gain-calibration/FINAL-MEMO.md). The gate and score task are retained. Replace the prescribed four-cycle row by two temporally separated modes. This changes the energy and storage resources.

## DTW1 · PROVED · Stationary detuning under a two-level drive

Use two adjacent windows of duration T on one chiral temporal input. Each register orbital couples in just one window. On its own unit interval write the passive Markov row equation

    z' = (−i2πm−β²/2)z + β y,     p β' + β = u.

Here m is a signed detuning in cycles per window, p=1/(4 log 2), and the initial coupling is zero. All mode signs below refer to the Fourier transform with negative exponential. Use u=8 on the first half and −2 on the second. Since the decay per half is 1/4, β goes from zero to six and back to zero, staying nonnegative. No constant nonzero command can do this in one interval. The negative command brakes the coupling and requires a bipolar control input. The physical peak tunneling rate is 36/T, the drive unit is T^(−1/2) and |β'|<23 in normalized time.

The terminal input row is, up to a constant phase, the inner product against the mode

    g(x) exp(−i2πm x),   g(x)=β(x) exp(−∫_x^1 β²/2).

Thus the positive detuning in this differential-equation convention collects negative Fourier frequencies. Label by collected frequency from here on. The two modes are orthogonal by disjoint support even if the sea correlates their occupations. The free phase of an already stored level can be retained. The remaining initial-register intensity is exp(−A) for A=∫β². Direct integration gives ∫β'²=60/p and A=∫u²−p²∫β'²=34−60p, with zero boundary term. Thus ||g||²=1−exp(−A)=λ.

In particular the derivative identity

    ∫ |g'|² = ∫ exp(−∫_x^1 β²) β'² ≤ 60/p

holds by expanding the square and integrating the derivative of β⁴/4 against the exponential. Its boundary term vanishes and the derivative of the exponential cancels the sixth-power term. Piecewise differentiability and continuity suffice. The unnormalized spectral variance about the carrier is at most V=60/(4π²p) by Plancherel. The centered spectral first moment vanishes by reality of g.

## DTW2 · PROVED · Thermal envelope and interference control

Take collected frequencies ±M. For any centered thermal multiplier at dimensionless temperature from zero through t, its value at frequency ν is bounded above by F_t(ν)+1_{ν<0}/2. Here F_t is the logistic occupation with scale t. Its second derivative has modulus at most 1/(6 sqrt(3) t²)<1/(10 t²), by maximizing |q(1−q)(1−2q)|. Taylor expansion at M, symmetry of the envelope and the second-moment tail bound give a positive-carrier occupation contribution at most

    δ=exp(−M/t)+V/(20t²)+V/(2M²).

Reflection gives at least λ−δ on the negative carrier. This uses the incident one-body multiplier only. With independent arbitrary even initial and leakage ports and integrated matrix damping deviation d from zero through both windows, the actual difference of mean stored occupations is at least

    L=1−2 exp(−A)−2δ−2d.

Indeed the two-row nominal map obeys KK*=λI. Apply the energy and centered-noise proof of UCR1 over both intervals with the same internal Hermitian terms, testing the traceless difference. No independent-bin approximation was made.

Isolate the levels and bring them into resonance before mixing. A diagonal energy ramp while isolated preserves both populations regardless of its accumulated phase. In each shot choose an independent fair sign s and couple the signal by a density phase π+u on the balanced orbital (a_−+s a_+)/sqrt(2), with |u|≤0.08 common to both choices. This can be done by a balanced register rotation, conditional pulse and inverse rotation for the branch readout. The two choices differ by a register phase reversal. In the single-particle register sector the pulse is, up to scalar phase, a rotation around the signed horizontal Pauli axis. Conjugating the population difference gives a cosine term and a sine term odd in s. Both empty and full sectors have zero imbalance. Averaging cancels the sine term for any input coherence fixed before this coin. Thus the ideal branch score is at least L cos²(u/2) for L≥0. In phase readout multiply the parity by the sign of occupation of the chosen balanced orbital, meaning +1 for empty and −1 for occupied. UCR2's phase bound holds for every such occupation. The random sign is independent of signal tags and setting and can be included in the common channel. The discarded comparator receives no auxiliary flag, including s. Under exact π and known s a nonzero off-diagonal input correlation could change the comparator if the flag were supplied.

## DTW3 · CONDITIONAL · Scale receipt

The [rational certificate](checks/) sets T=1 ns, M=40, physical temperature at most 300 mK (t=6.26 suffices), d≤1/400 and UCR2 post-pulse intensity 0.99, symmetric readout error at most 0.002, signal coherence ≥0.95 and combined phase offset at most 0.10 radian. It gives exp(−A)<0.000005, δ<0.0086, observed branch score above 0.9588 and real phase gain above 0.9048. Thus WGC2–3 apply under the same trusted stationary conditions and private auxiliary randomization. For the branch test WGC1 applies to the averaged controlled channel with a hidden independent sign. The boundaries on the later pulse, mixers and readout are separate assumptions.

Capture now takes 2 ns, four hold cells in sequence at 2 GS/s, with analog pole below 443 MHz. The physical frequencies ±40 GHz are static level offsets relative to the Fermi edge, not oscillations programmed at that update rate. This is consistent with the [thermal lower bound](../phase-115-thermal-rate-floor/FINAL-MEMO.md). It requires independent access to two levels, wide-band behavior across the offsets, coherent mixing after detuning removal, charge survival, and subsequent fast gates. A full-register schedule must also price the later rotations, the 80 GHz splitting change and storage. The reference waveform generator alone does not validate these assumptions.

## Next dependency

Test whether the comparison survives disclosing the randomization, and whether an ordinary stored reference independent of the incident stream reproduces the same two scores. A preexisting occupation imbalance is a resource even when it comes from a passive sea.
