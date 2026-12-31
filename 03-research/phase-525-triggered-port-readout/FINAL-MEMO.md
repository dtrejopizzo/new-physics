# CLOSED · A reference-triggered causal measurement

## Record check

[524-1](../phase-524-windowed-exchange/FINAL-MEMO.md) reopens by changing the resource. Keep [CEC1](../phase-523-coded-energy-comb/FINAL-MEMO.md) inputs, units, offsets, survival model and passive comparator. [Search](bibliography/). Delay, digital budgets and estimates selected after design. Priority OPEN.

## TPRD1 · PROVED · Measurement and delay budget

Use the negative Fourier exponent for arrival (reverse the coordinate convention of CEC1). Measure the reference by canonical arrival, with time u. In the signal rail split equally into Q=509 arms indexed by m from −254 through 254, with delays

    D + 8πm,   D=2000000.

All are positive and below 2006387. Compensate constant carrier phases. Inverse discrete Fourier recombination with entries exp(−2πimn/Q)/√Q gives the amplitude factor at port n

    exp(ixD) Q⁻¹ Σ_m exp(im(8πx−2πn/Q)).

Keep the d ports n_j. Count discarded records as failures in lower bounds. The occupied rails remain separate, so the one-per-rail antisymmetric sector permits the tensor-product description.

At signal arrival t use s=t−u. For 0≤s<2D apply a diagonal phase exp(ic_j(s−D)) on retained port j before a Fourier measurement of that port register. Outside the interval guarantee no credit. The reference click starts the controller. No action conditioned on a future click is needed. This defines a causal POVM in the arrival representation. More precisely, embed positive physical energies by zero extension and Fourier transform, apply the time-dependent unitary pointwise on port vectors, then detect time and port, pulling effects back by the isometry. Summing outcomes including misses gives identity. No claim that arbitrary time multiplication is unitary within a semibounded energy band is required. The model grants this ideal time-resolved measurement interface. It uses no absolute launch origin.

## TPRD2 · PROVED · Full-time comparison

First grant the exact phase for all real s and the continuous label POVM of CEC2. At fixed u the modulation shifts energy x to x−c_j. The correctly routed components all end in the same base interval with common envelope

    f(r) exp(irD) A(r),   A(r)=Q⁻¹ Σ_m exp(i8πmr),

and label factors exp(ijθ−ic_j u)/√d. Every wrongly routed component ends outside the base interval since distinct centers differ by at least δ>w. Integration over all signal times thus removes correct/wrong cross terms by Plancherel, including after label mixing. Wrong components contribute nonnegative score. The mathematical full-time comparison uses the extended Fourier line. Integrating the correct part over reference time with density equal to its arrival intensity produces exactly the reference autocorrelation of CEC2 (Fourier translation), with the same real lower bound for either offset sign.

The correct mass is at least 1−ρ. Indeed 1−|A|² is the variance of the arm phase factors, at most their mean squared distance from one. Uniform m has second moment (Q²−1)/12. Direct integration of the cosine packet gives mean r² = w²(1/12−1/(2π²)) < w²/30. Hence

    ρ = π²/(3·32²·30)

suffices since 8πQw=2π/32. This bound uses the common envelope and would fail for arbitrary cell-dependent phases within packets.

## TPRD3 · PROVED · Causal truncation and digital error

Remove the two outside intervals only after the full-time comparison. Their combined probability is at most

    b = ((65152π+40)/D)².

Indeed the rms of t−D across all ports is at most 65152π plus the arm rms delay by the triangle inequality. More precisely its square is (65152π)²+(8π)²(Q²−1)/12 by summing the shifted intensities before recombination. The signal has mean zero before delays by the real cell envelopes with constant phase, and the arm mean shift is zero. Reference second moment is ≤1/100+5/9 by the derivative calculation of WEX2. Independence and zero centered signal mean give the claimed bound since (8π)²(Q²−1)/12+1 < 80·65152π.

Choose a uniform 12-bit integer l. Use a d-port Fourier detector with reported angles 2π(k+l/4096)/d for k=0,...,d−1 by including the offset phase −2πjl/(4096d) at port j. Averaging implements the M=4096d point phase grid. The successful half-open arc contains exactly 4096 nodes. Pair them in order with equal subintervals starting at the left arc endpoint. Each node lies in its paired subinterval up to endpoint conventions. The mean distance to that node on the subinterval is ≤π/M. Thus each entry of the integrated success effect changes by at most (d−1)π/(Md) by differentiating its harmonic. The maximum absolute row sum bounds operator error by π/4096, uniformly in the unknown angle. Closed arcs can only improve the lower bound.

Use 16000000 ticks of length 1/4, indexed by a 24-bit counter with a terminal state. Evaluate s at the tick midpoint and round the combined diagonal angle to the nearest of 512 phases. The phase errors are at most 1/32 and π/512 < 1/128 respectively. The vector error, hence any probability error, is bounded by their sum for normalized input, by the diagonal operator norm. The schedule is finite, for example by a lookup indexed by tick, l and port. The counter size excludes this potentially enormous table, optical or electronic paths, and detector resources. Assume zero response latency and instantaneous switching at tick boundaries.

With flagged independent 80 percent survival and uniform fallback on loss the [check](checks/trigger.py) yields

    success ≥ 0.446005 − (16/25)(ρ+b+π/4096+1/32+1/128) > 0.413734.

The [receipt](experiments/trigger.txt) gives over 18.66 percentage points above the ideal stationary passive ceiling. A classical decoder after fixed port measurement cannot generally implement this time-dependent choice of interference basis. The bound compares two different control classes, without assigning the gain to a many-body effect.

## OPEN · Remaining costs

This construction needs no separate coherent register across clicks. It still stores the signal in long propagation paths, assumes a triggered classical timer, and grants abrupt port operations. It does not combine the smooth Hamiltonian of WEX2 with this causal scheme. Next bound latency and slew together with delay-line loss and dispersion. No claim of hardware feasibility, strict bandwidth, or a lower bound on minimum memory.
