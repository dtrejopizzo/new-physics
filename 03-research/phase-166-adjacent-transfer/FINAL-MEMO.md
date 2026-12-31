# CLOSED · A transition at half the available boundaries

## Record check

[Six masks](../phase-162-phase-demodulation/FINAL-MEMO.md), [single jump](../phase-165-jump-guard/FINAL-MEMO.md), [known blocks](../phase-136-block-phase-rate/FINAL-MEMO.md), [sources](bibliography/). Route 165-1 reopens without spacing information. Priority OPEN.

## ATO1 · PROVED · Adjacent products without detecting jumps

Use n≥2 independent ordered pair trials (2n source slots) conditional on a fixed exogenous schedule. Use the PDMX2 model and randomize the same six masks, with a fair choice of a pilot pair or a signal pair. Each trial has its own complex three-vector u_i of phase responses. The two raw PDMX2 vectors U_i,V_i, respectively pilot and signal, are mutually exclusive and have expectations u_i,h u_i. Define

    L = Σ u_{i−1}* u_i / [3(n−1)],
    B = Σ U_{i−1}* U_i / [3(n−1)],
    A = Σ U_{i−1}* V_i / [3(n−1)],     i=2,...,n,

where * denotes conjugate transpose. Then E B=L and E A=hL. The phase can change within each adjacent pair. The same unknown complex multiplier enters both moments. The statistic uses only recorded numbers across trials.

For completeness the raw second moment matrices are bounded by 38 I and 48 I respectively. Conditional on the Fourier setting, sign squares are mask independent. Orthogonality of the three rows averages the outer product of the unit-modulus vector to identity. Multiply by 16²·0.29/2 and 24²/(2·6) using PDMX2. Thus a summand of B including division by three has second moment at most 38²/3. For A−hB the bound is 38(48+38)/3 by independence of neighbors and exclusivity within each trial. Centered summands at distance greater than one are independent. Splitting into even and odd edges and using squared triangle gives variance of the average at most twice the respective bound divided by n−1.

When |L|≥b>0 report the disk projection of A/B for |B|≥b/2 and zero otherwise. On the first branch squared error is at most 4|A−hB|²/b², and on the second at most 4|B−L|²/b². Hence the risk is at most

    8·38·(48+76) / [3(n−1)b²].

The zero estimator caps minimax risk at one. This conservative bound is a rate guarantee, not a competitive 100000-slot precision certificate.

## ATO2 · PROVED · Unknown sign schedule

Fix a stationary baseline u with ||u||²/3≥κ>0 and let an unreported extra rail-one π shift multiply it by s_i∈{−1,1} on trial i, after pilot mixing. Use a common rail twirl on every signal pair. Only cross pairs or target-independent calibration pairs are permitted, no target-dependent bypass. With at most J changes among N=n−1 possible boundaries,

    L=(||u||²/3)(1−2·number_of_changes/N).

For δ=max(0,1−2J/N)>0 take b=κδ. The upper rate is therefore min(1,1/(nδ²)) up to constants depending on κ, with value one at δ=0. No lower bound on the distance between jumps is used.

## ATO3 · PROVED · Matching minimax lower rate

Consider the class above including the perfect baseline (κ≤1) and real h. The worst case ranges over deterministic schedules with at most J changes. Permit adaptive selection of pilot or signal, and even collective readout of the resulting states. Assume no alteration of the prescribed signal inputs before the hidden shift, except known phase masks, simultaneous rail permutations that leave the extra sign common to all characters, or source reversal. Pilot inputs are independent of h. The sign is imposed on a single rail in one packet so it multiplies every opposite flip by the same sign.

A more informative experiment returns the true sign s_i on a pilot and on a signal returns Y_i=±1 with conditional mean h s_i, independently given the signs. Indeed on a pilot the known sign suffices to prepare the corresponding output. On a signal the twirled pair state is affine in h s_i, hence the mixture of the two endpoint states with probabilities (1±h s_i)/2. Preparing the sampled state simulates a stored quantum input, including subsequent collective detection. This argument assumes the fixed paired preparation interface, without coherent superpositions of pilot and signal choices.

For N≥256 and δ≤1/4 use a stationary symmetric Markov sign prior with independent increments of mean ρ=δ+4/√N≤1/2. Its number of changes has mean at most J−2√N and variance at most N/4. By Chebyshev it exceeds J with probability ≤1/16. Compare h=0 with h=t=1/(16ρ√n)≤1/64. Before each choice the predictive sign means m_t,m_0 for a given history have magnitude at most ρ (initially zero). After a pilot both posterior means equal the observed sign. After a data value y, posterior means are

    (m_t+t y)/(1+t y m_t),     m_0.

The first differs from m_t by at most 2t. Multiplication by ρ for prediction and induction give |m_t−m_0|≤2ρt/(1−ρ)≤4ρt. Consequently on either choice the conditional output sign means differ by at most 4ρt, with null mean at most 1/2 in magnitude. This includes adaptive choices by conditioning on the common policy randomness. The conditional second moment of the one-step likelihood ratio under the null is one plus squared mean difference divided by one minus squared null mean, hence ≤1+22ρ²t². Iteration bounds the total second moment by exp(22/256)<5/4. Total variation is at most 1/4 by Cauchy–Schwarz. Conditioning each prior on admissible schedules costs at most 1/16 in total variation per hypothesis by mixture decomposition, leaving distance at most 3/8. Nearest-target testing gives worst squared error at least 5t²/64. Since ρ=δ+4/√N this has the claimed order, including for J≥N/2.

For δ>1/4 use the constant sign +1 and t=1/(4√n). The same likelihood argument has second moment ≤exp(1/16) since pilots agree and only signal trials contribute 1+t². This gives order 1/n, sufficient on that range. The finitely many smaller n can use the same constant-sign bound with an adjusted absolute constant.

## Interpretation

Uniform consistency over this schedule class holds precisely when √n·max(0,1−2J/(n−1)) diverges for fixed κ. This is an ensemble minimax statement. A known perfectly alternating sign sequence can be undone. Only an upper bound on the number of changes was supplied here. Next improve the finite constants using the distribution of flagged events and localize the comparison with the classical receiver.
