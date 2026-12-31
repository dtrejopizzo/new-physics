# CLOSED · Exact extinction versus approximate suppression

## Record check

[886](../phase-886-finite-clock-support/FINAL-MEMO.md) FCS1 gives the unrestricted optimum |a_g| B F_N. FCS2 uses discontinuous amplitudes with infinite rms time. Here fix |a_g| B>0 and price only the incoming Fourier width. [Sources](bibliography/), [check](checks/width.py), [receipt](experiments/width.txt).

## DCT1 · PROVED · Exact zero threshold

Use the synchronized pure kinetic packet of FCS1 with unit amplitude ψ in H¹(R) supported in a compact positive energy band (unit means L² norm one). Let τ be the standard deviation under the squared modulus of the unitary Fourier transform with kernel exp(−iEt/ℏ). Plancherel gives τ/ℏ as the derivative norm after linear rephasing to center time. Thus f=|ψ| has derivative norm at most τ/ℏ by the modulus inequality (differentiate off zeros, where the derivative of the modulus is a real projection, and use zero derivative a.e. on the zero set). This width is neither a hard gate nor a Hamiltonian time operator. Set u=δτ/ℏ.

If F_N=0 then u≥π N. Indeed the continuous f is positive on a union of open intervals. Any component of length L yields a strictly positive convolution density inside its N-fold interval by integrating over a neighborhood of equal summands. If NL>δ it overlaps its translate. Hence every component has length at most δ/N. The zero boundary values give derivative energy at least (π/L)² times mass on each component by sine expansion (first sine alone attains equality). Sum over components.

The bound is sharp. Take a real amplitude √(2/L) cos(πx/L) for |x|≤L/2 and zero outside, translated to positive energy, with L=δ/N. Its weak derivative has norm π/L and mean time vanishes by reality. The sum intervals touch only at an endpoint. The paired construction below preserves this threshold at a prescribed variance for N≥3. This is a threshold for the existence of extinction under a width cap, not extinction of every long packet.

## DCT2 · PROVED · Uniform protection at shorter widths

The square-root affinity cannot decrease under summation: at fixed sum integrate the two product densities in the first N−1 coordinates and apply Cauchy–Schwarz to the square roots, then integrate the sum. Translating every factor by δ/N therefore gives

    F_N ≥ (∫ f(x) f(x+δ/N) dx)^N
        ≥ max(0,1−u²/(2N²))^N ≥ 1−u²/(2N).

The middle inequality uses the squared L² translation difference bounded by (δ/N)² times derivative energy by integration and Cauchy–Schwarz. Thus suppressing the unrestricted optimum to fraction ε<1 of |a_g|B requires u≥√(2N(1−ε)). This does not guarantee independent errors from the optimal collective measurement.

## DCT3 · PROVED · Matched packets on the square-root scale

Use δ as unit, N≥3 and 0<L≤1/3. Replace each box in FCS2 by the normalized cosine above of full width L. Use real amplitudes weighted by square roots of the two masses on disjoint supports. The within-lobe energy variance c is the second moment of the centered cosine density and is strictly below L²/4. For d=1,2 choose the smaller root q of q(1−q)=(1/16−c)/d² and centers 4−dq and 4+d(1−q). Both packets have mean 4, variance 1/16, support in [1,7] and u=π/L. The resonant d=1 independent readout gives F_1=√(1/16−c). The detuned d=2 sum has centers on a translate of the even integers. At L=1/N it gives exact extinction.

More generally classify sums by the nearer of that lattice and its unit translate. Under either hypothesis the error probability is at most p=2 exp(−1/(2NL²)). Indeed an error requires the sum of the centered within-lobe offsets to reach absolute value 1/2. Symmetry bounds each exponential moment by cosh(tL/2)≤exp(t²L²/8) by the power series. Apply exponential Markov to each tail at t=2/(NL²). Splitting affinity over the two decision regions and applying Cauchy–Schwarz yields

    F_N ≤ 2√2 exp(−1/(4NL²)).

Thus for any fixed 0<ε<1 take L=1/√(4N log(2√2/ε)) for sufficiently large N. Together with DCT2 this matches the order √N for worst-case approximate suppression at fixed ε, even at fixed mean and variance. The constants need not be sharp.

## DCT4 · PROVED · Budget example

After the derivation choose N=100000, L=1/(6√N), four equally weighted consecutive marks, first harmonic and no blur. Then B=3/4. At identical u=6π√N the detuned optimum is below 0.00027 while the resonant independent score exceeds 0.18749. The [rational check](checks/width.py) uses a lower Taylor sum for exp(9) and 2√2<17/6. The former upper bound applies even allowing correlated errors. The separation therefore also holds under an independence requirement. It compares sources, not receivers on the same source.

## OPEN

A Fourier rms cap leaves infinite tails in time. Price actual causal emission, synchronization, finite capture and readout calibration before inferring laboratory feasibility. The protection bound concerns unrestricted errors. No universal uncertainty or priority claim. All gates remain open.
