# CLOSED · Strength and memory are distinct resources
## Record check
[Coverage](bibliography/). DERIVED. Use [PB1385](../phase-1385-probe-budget/FINAL-MEMO.md) with n≥2. Each independent unit-variance Gaussian pointer couples once to one arrived spin along X or Z with a fixed real coefficient. Charge K as a cap on the sum of squared coefficients before planned end n. A destructive cut in a gap with hazard 1/n removes spins. Compare protected quantum pointer storage with immediate local classical readout. No feedback on couplings. Perfect capture, product inputs (I+xX+zZ)/2 near zero. Let L be the maximum of the two expected Fisher deficits divided by expected duration. Stopping flags carry no information.

## PT1386A · PROVED · Protected lower bound
Set m=n−1. For site i≤m write q_ai for total squared coefficients along axis a. At stop t<n the [flip inequality](../phase-1384-flip-witness/FINAL-MEMO.md) has identity Gram since distinct sites share no momenta. Its overlaps are exp(−q_ai(t)/2), using strength through t. Choosing weights equal to overlaps gives loss ≥Σ_{i≤t} exp(−q_ai), even for a collective pointer POVM. Set w_i=Pr(i≤stop<n)≥(n−i)/(4n). Then

L ≥ (1/(2n)) Σ_{a,i} w_i exp(−q_ai) ≥ (m/n) (Π_i w_i)^(1/m) exp(−K/(2m)).

The geometric mean is at least m/(4en) by summing log j against its integral from 1 to m. The no-cut event has probability ≥1/4. Its complete record is a POVM on n inputs, so [CD1368B](../phase-1368-centralizer-depth/FINAL-MEMO.md) supplies L≥c/√n independently. Both constants are uniform.

## PT1386B · PROVED · Two pointers transfer both directions
Spend q=K/(2m) on each of two successive probes X then Z at every preterminal arrival. The two shifted real Gaussian pointer states have overlap h=exp(−q/2) by completing the square. Choose their normalized even and odd basis so they are c|0⟩±s|1⟩ with c²=(1+h)/2, s²=(1−h)/2. Take nonnegative roots and any orthogonal completion when q=0. Put g=2cs. In that basis the first interaction maps a spin vector to c|0⟩⊗ψ+s|1⟩⊗Xψ.

After the Z probe discard the spin. Its Z eigenvalue b=±1 indexes a classical mixture because the two spin outputs are orthogonal. The second pointer is the corresponding shifted state. The unnormalized first-pointer block is

    [ c²(1+bz)    cs x     ]
    [ cs x        s²(1−bz) ] / 2.

Measure the second pointer in its even/odd superposition basis (Pauli X), obtaining sign r with mean bg given b. Apply X to the first pointer if r is negative. This leaves its X expectation unchanged and multiplies its Z expectation by r. Summing gives the exact first-pointer density (I+gxX+gzZ)/2, since the unnormalized block Z expectation is (h+bz)/2. This correction needs neither a surviving spin nor a parameter estimate. It can run immediately, storing just one logical qubit per site, with no operation between sites before stopping. At planned end the last unprobed spin may be attenuated by replacing it with the maximally mixed state with probability 1−g.

At either stop type use the [UC1381](../phase-1381-unwarned-checkpoints/FINAL-MEMO.md) terminal weak Z sum of variance √t then sharp X sum. At the tracial point the Z reading has variance t+√t and derivative gt. The X reading has variance t and derivative gt exp(−1/(2√t)). Squared derivative divided by variance lower bounds each Fisher diagonal by g²(t−√t). Thus L≤exp(−q)+4/√n, using expected duration ≥n/4. Together with A,

inf L = Θ(max{n^(−1/2), exp(−K/[2(n−1)])}).

In particular reaching O(n^(−1/2)) requires K≥(n−1)log n−O(n), and K=(n−1)log n suffices. Logs are natural. This determines the leading threshold coefficient for local probes. Zero strength gives no early information. Infinite strength transfers this real plane perfectly in the limit, leaving joint readout loss.

## PT1386C · PROVED · Classical obstruction
If every outgoing pointer is immediately measured separately, with only classical communication and no joint spin operations before the cut, any early transcript has a product effect on the t spins, even with classically chosen local measurements. At the null normalize its factors to states with Bloch vectors v_i. The two scores are sums of their X and Z components. All cross-site products average to zero by POVM completeness tested against two-site Pauli products. The Fisher trace is therefore at most t by the Bloch ball. The larger expected fractional deficit is at least Σ_{t<n} t/(8n²)=(n−1)/(16n), regardless of strength or terminal control.

This separation depends on locality. UC1381 already beats a constant loss with collective probes and classical records. Protected storage is an extra resource outside the destructive-memory baseline. No laboratory energy equivalence is assumed. The arbitrary overlapping high-budget frontier is still open. The following compression prices protected memory.

## PT1386D · PROVED · Protected memory suffices logarithmically
Allow processing of the outgoing pointers together between arrivals, without feedback to the spins. The corrected qubits after averaging the signs are identical independent states. Apply [ST1379A](../phase-1379-streaming-calibration/FINAL-MEMO.md) at d=2. At every possible prefix the compressed flag and matrix recover the exact product by restoring mixed multiplicities. Thus with D=binom(n+3,3), ceil(log₂ floor(√D)) protected qubits and ceil(log₂ D) classical bits suffice between arrivals for part B. This excludes transient workspace and assumes instantaneous updates before the hazard. Whether bounded protected dimension suffices at the same strength is open.
