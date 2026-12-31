# CLOSED · Random scale versus remote aliases

## Record check

[561-2](../phase-561-finite-spectral-pointer/FINAL-MEMO.md) reopens for a scale drawn after commitment. [Search limits](bibliography/README.md). Scale range, grid, taper and margins selected after design. Priority OPEN.

## RDA1 · PROVED · A finite pointer for each scale

Use the FSP2 first-label variant with centers q·2⁻²⁰ for q=0,…,255, nominal width w=2⁻²³ and g=w/800. Independently after source commitment choose s uniform on [8,16]. The pointer dimension is N=2³⁴. Put m=N/8 and initialize its jth amplitude proportional to the coefficient of zʲ in

    [(1+z+…+z^(m−1))/m]^8.

The degree is below N. Apply exp(−2πi s j u) conditional on energy u and Fourier analyze at frequencies l/N with opposite sign. This is a controlled delay of at most 2π·16(N−1)<101N normalized time units. As in FSP1 the real diagonal multiplication generator with maximal square-integrable product domain is self-adjoint. The preparation and Fourier readout costs are additional. Accept if l/N lies in the image modulo one of s times any cell of width 1.0025w. The same physical scale must determine both interaction and acceptance.

Let y=N dist(su−l/N, integers). Each outcome probability is bounded by (4/y)^16 for y>0. Indeed the normalized geometric sum has modulus ≤1/(2m dist) by the sine formula. The Fourier probability divides its sixteenth power by N times the squared coefficient norm, at least one by Cauchy–Schwarz since coefficients sum to one. At most two outcomes occupy each half-open unit shell in y. Thus the probability of circular error ≥sg is at most

    τ = 2(4/20)^16(1+20/15) < 10⁻⁹,

by Nsg≥20 and the decreasing integral bound. Every nominal cell therefore passes except for this tail.

## RDA2 · PROVED · Uniform rejection after commitment

Outside the outer cells of width 1.005w, acceptance within the good error event requires |s(u−v)−n|≤sg for some accepted cell energy v and nonzero integer n. Zero is excluded by the guard, using closed outer cells. Equivalently su belongs to n plus the scaled outer union. Every scaled union lies inside the fixed interval [−16w,16(1/4096+w)] of length below 0.004, with absolute endpoints below 0.004. Thus |u| must exceed 0.06. For fixed u the variable su sweeps length D=8|u| uniformly, meeting at most D+1.008 relevant translates by integer counting. Their combined probability is at most

    0.004 (1+1.008/D) ≤ 0.0124.

The argument integrates the acceptance probability for each fixed energy, hence also for arbitrary coherent input independent of the scale by diagonality. It is not a simultaneous statement for all energies at a revealed setting.

With 65536 equiprobable scale midpoints instead, each interval adds at most 1/65536 discretization error. Under an independent |u|≤16 promise there are fewer than 130 intervals, giving total collision probability below 0.015. This counts 16 random bits per spectral attempt, or 640000 over the audit. Exact control at grid values is assumed. The spectral promise does not follow from this audit.

## RDA3 · CONDITIONAL · Retaining the 121-sector test

Use either valid setting model. For outside mass e the spectral flag probability is at least (1−0.015−τ)e−ξ with uniform absolute implementation discrepancy ξ≤4·10⁻⁷ on the binary probability. On the coherent alternative it is at most τ+ξ. If e≥0.000204 the flag probability exceeds 8/40000. Otherwise √e<0.01429. Under the compressed null and a passing population pilot rate as defined by [CSW2](../phase-560-calibrated-sector-witness/FINAL-MEMO.md), the direct mean is bounded by (0.243+0.01429)²+0.0008. This comparison is by population cases, without conditioning on observed flags. The [exact check](checks/randomscale.py) verifies the direct tail below 0.005 at 3550/50000 using CSW3. The two audit tails, alternative and projection argument of FSP2 remain unchanged. Thus both errors stay below 0.005 in 100000 trials under the remaining contracts. This is a 34-qubit dimension equivalent, not a gate synthesis or a bandwidth certificate.

## RDA4 · NO-GO · Digital randomness and advance disclosure

For any countably supported distribution over finite fixed-delay circuits of FSP3 type, keep finitely many settings of total mass above 1−ε. Apply FSP3 simultaneously to the union of their finite delay lists. A common arbitrarily large translation of a clean packet then changes acceptance by at most ε for each retained setting, and at most one on the remainder. Averaged acceptance recurs within 2ε. Hence no such law can uniformly reject all remote inputs while accepting a clean one on an unbounded half-line. This does not exclude continuous uncontrolled jitter.

If the scale is revealed before preparation, translating the clean packet by n/s for a positive integer n leaves every pointer phase unchanged and can move its entire support beyond the cells. This defeats the spectral audit, without proving a forgery of the separate direct test. The continuous construction relies on independent analog randomness and matching the decoder to the coupling.

## OPEN

Can the continuous scale be measured only coarsely, or generated by a calibrated analog distribution without exact scale readback? Quantify errors in the decoder separately from physical randomness and from the remaining pilot assumption.
