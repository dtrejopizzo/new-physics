# A compact receiver for a dispersive channel
## Record check
[Design](DESIGN.md), [search](bibliography/), [unshaped precedent](../phase-1561-dispersive-link/FINAL-MEMO.md), [source](../phase-2242-causal-loading/LAW.md). The order, width, timing budget and actuator inequalities were chosen analytically after design.

## AF2243A · CONDITIONAL · Contract
Take CL2242, retain its emitter, losses, path and noise assumptions. Insert one stationary filter and pure delay per rail between emitter and collector. Work in carrier coordinates with dimensionless time t/T, carrier 320 cycles per T. Permit calibrated nonnegative delay lines bringing all known latencies to their maximum, and static carrier phase trims. They add a common latency, not extra trials. Residual envelope delays h_j are constant per rail, |h_j|≤4·10^−20 in units T. Assume carrier phases aligned separately or a fixed exchange differential phase absorbed in the fitted common offset. No additional unknown rail-dependent drift is covered. Use the same transfer on both sides. No microscopic realization of the compensators is assumed.

## AF2243B · PROVED · Passive link
Let P be the constant-one real polynomial whose roots are the sixteen left-half-plane roots of 1+s^32. They are conjugate paired and unit modulus, so P(s)P(−s)=1+s^32. For s the Laplace variable divided by 2πW, take the two-port matrix
[[1,s^16],[−s^16,1]]/P(s).
Properness and strictly stable poles yield a causal impulse response (direct term plus decaying exponentials). On the imaginary axis s^16 is real and columns are orthonormal. Thus the full-line field transformation is CAR preserving. The auxiliary input is independent of the source registers and jointly gauge invariant with the residual field. The signal arm H=1/P has half-power detuning W cycles per T, not a brick-wall cutoff.

## AF2243C · PROVED · Exact cancellation
With f the real unit sine-power envelope of CL2242 extended by zero, put D=(2πW)^−1 d/du, g=P(−D)f/L with L the positive normalizer. Endpoint zeros through derivative 31 prevent boundary deltas. The Hilbert adjoint of H satisfies H* g=f/L by Fourier multiplication on the whole line. Therefore the receiver probes the emitted aperture without truncating the filter tail. It implements a precomputed compact test, not an inverse acting online on arbitrary signals. Auxiliary noise remains.

Parseval gives L²=1+μ_32/W^32, where μ_k=sum over j=0,...,32 of binom(32,j)²(j−16)^k divided by binom(64,32). This follows by expanding the sine power on the unit interval and using the derivative norm. The same argument gives ||f′||²=(2π)²μ_2. For any unit test probing precisely a scalar multiple of f through H*, that scalar has modulus 1/L by injectivity. This optimality concerns exact input-arm matching only.

## AF2243D · PROVED · Timing and transfer
Translations commute with the link. Since T=.8Δ, residual shifts below .25T leave other emitted apertures disjoint from the adjoint test. The diagonal signal coefficients are (1−r)〈f,f(·−h_j)〉/L. By the fundamental theorem of calculus the squared translation difference is at most h_j²||f′||². The overlaps are positive and their squares at least 1−h_j²||f′||². Thus the squared block dominates (1−d)I for
d=2r+μ_32/W^32+(2π)²μ_2 max_j h_j².
All residual rows remain gauge invariant and independent as a group of the original sources. With d<2.4·10^−36, the CL2242E–F proof uses e=400000d/(1−d), e+fault<10^−30, and the same isometry allowance 10^−15. Thus efficient information ≥2511.336, matched comparator ≤2160.018577, enlarged comparator ≤2500.000001, and failure ≤.124422+10^−30. The emitter charge estimate is upstream of this link.

## AF2243E · PROVED · Receiver slew
Use K=√(1−r)g/√A, A=r+(1−r)∫₀ᵘ g², allowing signed coupling. Integration gives the desired capture row since A′/A=K². For u≤.02, coefficients of P are bounded by binom(16,j). The jth derivative of the product of 32 sines is at most (32π)^j (π/50)^(32−j) in modulus for j≤17 by assigning each derivative to one factor. Hence |g|≤4a^32 and |g′|≤128πa^31 with a=π/50+16/W. Divide by √r for the early bounds.

For u≥.02 write x=tan(π(u−v)) on the preceding .02 interval, l=tan(π/50) between .06 and .07. The trigonometric polynomial g(v) equals Q(x)/(1+x²)^16 with degree ≤32 by the angle addition formulas. Then ||Q||² on [0,l] is at most π(1+l²)^33 times the past integral of g². At x=0,
|Q(0)|≤33||Q||/√l,  |Q′(0)|≤32·33·33||Q||/(l√l).
Indeed the shifted orthonormal Legendre basis has endpoint magnitudes √((2j+1)/l) and derivative magnitudes j(j+1)/l times these. These follow by expanding the Rodrigues polynomial (d/dx)^j[x^j(x−l)^j]/(j! l^j) at zero, with orthogonality by integration by parts and squared norm l/(2j+1) by the beta integral. Sum squares and apply Schwarz. The rational bounds give |K|<300. Since K′=√(1−r)g′/√A−K³/2, adding the carrier derivative costs at most another 2π·320·300. The resulting physical slew is below 40000000/T^(3/2). The bound is conservative and does not certify hardware availability.

## AF2243F · PROVED · Resource distinction
Each capture integral remains log(1/r) by integrating A′/A. Increasing W decreases the exact matching loss monotonically. The first integer W meeting the selected squared-normalizer excess target 10^−37 is 97. This does not minimize bandwidth among arbitrary receivers or prove necessity of the chosen timing tolerance.

## AF2243G · NO-GO · Uncalibrated shifts
Without timing alignment even an ideal unit-transmission pure delay of one slot gives zero same-slot overlap and, for consecutive active cells, maps the preceding signal into the current collector. Thus magnitude bandwidth alone cannot imply a positive diagonal block. This counterexample does not preclude time relabeling with known delay.

## AF2243H · NUMERICAL · Decision
[Exact bounds](checks/control.py) and [output](experiments/control.txt) give d below 2336·10^−39. At T=80 ps, W/T is 1.2125 THz and the sufficient residual tolerance is 3.2·10^−30 s. The latter makes the perturbative certificate unfit as a practical synchronization specification. The model admits unequal known delays but has not established robustness at realistic mismatch. Next test partial occupation leakage with finite timing errors directly in the likelihood.
