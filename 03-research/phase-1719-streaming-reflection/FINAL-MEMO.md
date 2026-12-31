# CLOSED · Alternating banks and a finite coherent register
## Record check
[Coverage](bibliography/). [1718 D](../phase-1718-collective-balance/FINAL-MEMO.md) left finite depth open. After design replace the Gaussian by a cyclic register as in the spirit of [1387](../phase-1387-streaming-pointer/FINAL-MEMO.md) and [387](../phase-387-streaming-pointer/FINAL-MEMO.md). Constants chosen during analysis. Priority OPEN.

## SR1719A · PROVED · Remove the common drift exactly
Use N=100000 fresh disk inputs (I+xX+yY)/2 at zero grouped into b=N/2 independent two-input banks with the same known finite output channel. Swap rails by Pauli X on both inputs of every other bank. The central state ρ stays fixed, the x derivative stays fixed and the y derivative alternates sign ε_l. Write A,B for the two unsigned central symmetric logarithmic derivatives on the support, zero off it. The input derivatives are Pauli sums divided by four, bounded in order between ±2 times the central input. This survives the channel and the inverse half-anticommutator on support is positive by its integral 2∫₀^∞ exp(−tρ)(·)exp(−tρ) dt. Thus both scores have norm ≤2 and zero mean.

Use a common momentum register p. On arrival apply exp(−ipA_l) controlled by the register, then immediately measure ε_l B_l sharply. Finally measure the register. Before reading the register the pulled-back sum of second outcomes differs from the y score by Σ ε_l Δ_l(p), Δ=exp(ipA)B exp(−ipA)−B. Later couplings commute with previous local readings. At every p the means cancel exactly, even when the central channel is noisy. The squared residual on a purification is b times the variance of Δ averaged over momentum, at most 64b E p² by differentiating the conjugation. This removes the quadratic-in-b term without any symmetry of the output channel.

## SR1719B · PROVED · Finite memory bound
Take M=8192, h=1/65536, j=0,...,M−1, p=h(j−M/2) and amplitudes √(2/M) sin(πj/M). With S the cyclic forward shift |j⟩→|j+1⟩ read (S−S*)/(2ih). For a spectral value a of T=Σ A_l the register picks up exp(−ipa). Its shift expectation is exp(iha) cos(π/M) by the sine recurrence and zero endpoint. Hence the residual norm relative to sin(ha)/h is at most π/(Mh) by bounding both shift differences from their ideal phases using 2−2cos(π/M). The intervening local readings can be deferred because they commute with later gates and final register measurement.

Since |sin u−u|≤u²/2 by integration and E T⁴≤16b+48b(b−1) by independence and centering, the first squared residual per input is at most
    [π/(Mh√N)+(h/2)√(12N+8)]².
Also E p²=h²[(M²+2)/12−1/(2 sin²(π/M))] by expanding sine squared and applying (z∂_z)² to (1−z^M)/(1−z) at z=exp(2πi/M). This is ≤(Mh)²/24 using π²<10 and M²≥20. Thus the second squared residual per input is ≤32(Mh)²/24.

By [1718 B](../phase-1718-collective-balance/FINAL-MEMO.md) or simply completing the square against the two outcome statistics, the sum of these residual bounds bounds the per-input Fisher trace deficit. Only thirteen persistent qubits are used, plus the current bank and classical storage. This counts register dimension, not gate synthesis, coherence time or bandwidth.

## SR1719C · CONDITIONAL · Loss, temperature and storage envelope
Assume the implemented iid bank differs from the [adjacent Fourier channel](../phase-1715-charge-deficit/FINAL-MEMO.md) by at most δ in trace norm on every input density, with common output embedding. For either derivative the trace norm perturbation is ≤δ by Jordan decomposition since the input tangent has trace norm one. Testing the ideal score L in the noisy variational energy 2 Tr(ρ' L)−Tr(ρ L²) loses at most 8δ per direction per bank. The supremum is the noisy energy by completing the square. Thus with the actual calibrated scores the per-input trace exceeds
    1.39 − 8δ − [π/(Mh√N)+(h/2)√(12N+8)]² − 32(Mh)²/24.
For example a bank replacement probability q and independent thermal environment occupations f_i replacing ideal vacuum modes before a fixed dilation suffice with δ=2(q+Σ f_i), by conditioning on no replacement and all modes empty. For positive gaps E_i and temperature Θ assume f_i=1/(1+exp(E_i/(k_B Θ))). This example does not model arbitrary attenuation or a gapless sea. With additional independent flagged register failure probability u per coupling, discard failed runs and multiply the bound by at least 1−bu. The [1712 C](../phase-1712-charge-rigidity/FINAL-MEMO.md) separate-bank bound 4/3 still applies by pullback.

## SR1719D · NUMERICAL · Strict comparison
[Exact replay](experiments/local.txt) certifies >1.34 for δ≤0.001 and u≤10⁻⁸. This is local Fisher trace, not finite-risk dominance. All inputs count, including failed runs. No pilot allocation or implementation of controlled many-body scores is supplied. OPEN — determine whether the advantage persists for calibrated, bandwidth-limited counters with realistic unflagged memory noise and competing collective signal benchmarks. All pillars remain open.
