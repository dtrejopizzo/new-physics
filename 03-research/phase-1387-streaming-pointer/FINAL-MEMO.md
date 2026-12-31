# CLOSED · One accumulating pointer instead of product recovery
## Record check
[Coverage](bibliography/). DERIVED. Use the [PT1386](../phase-1386-pointer-transfer/FINAL-MEMO.md) first run with hazard 1/n, n≥2, and K=(n−1)log n. Before an early cut only a D-dimensional protected register and classical history persist. No uncharged quantum side channel. Instantaneous updates and ideal gates are assumed. Count the maximum persistent protected qubits, excluding workspace. A blind history means its conditional law given any Z eigenstring of arrived input spins at the null is independent of that string, before final decoding. This is stronger than zero classical Fisher information.

## SP1387A · PROVED · Two scores with one clock
Use PT1386B on each arrival to obtain independent qubits (I+gxX+gzZ)/2 with g²=1−1/√n. Discard correction labels. At planned end attenuate the last spin likewise. Set L=8√(n log(2n)), M=ceil(L/n^(1/4)), D=2M+1. Prepare a register on integers −M through M with real amplitudes proportional to M+1−|j|. Couple each qubit by exp(2πi J Z/L), J diagonal with entries j. Measure that qubit immediately in X, retaining the sign. For Z eigenstring inputs the transferred spins are diagonal, so all signs are fair independent even given the diagonal labels. Thus the history is blind. The pointer is measured only upon stopping.

At any t, ignoring the final pointer, the sign law is a mixture over fixed j with weights equal to squared amplitudes. Conditional mean per sign is gx cos(4πj/L). The null variance of their sum is t. Hence X deficit is at most t(1−g²)+t(4πM/L)² by the mean derivative bound and 1−cos u≤u²/2. This is O(√n) uniformly.

Along Z, ignore the signs. For the transferred Z sum S the register amplitudes acquire phases exp(2πijS/L). Read the phase θ in [−π,π) with density of effects |θ⟩⟨θ|/(2π), components exp(ijθ), normalized by Fourier orthogonality. If δ is the wrapped phase error, E[2−2cos δ] equals the squared first differences of the normalized amplitudes extended by zero, summed over all integers by Fourier expansion. This equals 2(M+1) divided by (M+1)²+2Σ_{j=1}^M j², hence O(M⁻²). Since δ²≤π²(2−2cos δ)/4, the wrapped error in sum units has second moment O(L²/M²).

Use the principal estimate Lθ/(2π). For |S|≤L/4 its ordinary error is at most three times the absolute wrapped error (a wrap requires error ≥L/4 and ordinary error ≤3L/4). Otherwise squared error is at most 2n²+L²/2. At zero, E exp(uS)=cosh(u)^t≤exp(tu²/2) by integrating tanh u≤u for u≥0. Exponential Markov with u=L/(4t) and symmetry give tail ≤2 exp(−L²/(32t))≤2/(2n)². Consequently mean squared error is O(√n). The transferred classical score is gS, so the Z deficit is at most t(1−g²) plus g² times this error by conditional expectation projection. Both marginal bounds apply to the same joint record. Reflection of all signs under x→−x follows by conjugating inputs with Z, commuting with the coupling. Thus the cross Fisher term vanishes at zero.

Expected duration is at least n/4. The fractional floor O(1/√n) follows with at most (log₂ n)/4 + (log₂ log(2n))/2 + O(1) protected qubits. This is asymptotic, without a small finite-budget constant guarantee.

## SP1387B · PROVED · Classical side information and necessity
At early stop t let S₀ be the original input Z sum and H the classical history. Define α_t(r)=E_H sup_u Pr(|S₀−u|≤r given H). For any final estimate based on H and the register,

Pr(|estimate−S₀|≤r) ≤ D α_t(r).

Indeed at fixed H each conditional density is bounded by identity. Integrate the decoder POVM trace against the posterior mass within r of each reported value. Total trace is D. This allows arbitrary adaptive earlier processing. For the posterior mean the mean square error is exactly t minus record Fisher information along Z, by the original eigenstring score identity.

Suppose fractional loss ≤C/√n. Some t between n/2 and n−1 has Z deficit ≤12C√n since there are at least n/3 such stops each of probability ≥1/(4n). For r=√(24C) n^(1/4), Markov gives D α_t(r)≥1/2. Under blindness the largest binomial atom is O(1/√t): for 2k spins it equals Π_{j=1}^k(1−1/(2j))≤1/√(k+1) by log and harmonic integration, and another fair sign cannot increase the maximum. An interval of radius r contains at most floor(r)+1 sum values. Thus D=Ω_C(n^(1/4)). The optimal leading qubit coefficient in the blind class is exactly 1/4.

## SP1387C · PROVED · Leakage boundary
If the history has at most R values, the same proof gives α_t(r)≤R times the prior maximum interval mass, so DR=Ω_C(n^(1/4)). More generally any bounded D requires order-one posterior concentration at this scale on average at some late stop. Zero history Fisher alone cannot imply blindness: revealing |S₀| yields zero conditional mean by symmetry yet α_t(0)≥1/2. This example tests the statistical inference only and does not claim simultaneous X performance. A converse for arbitrary leaking histories still needs to charge the conjugate information destroyed by learning magnitude. The smaller additive log-log memory gap also remains open.
