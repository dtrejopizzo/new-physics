# CLOSED · Trading neutral multiplicity for charge width

## Record check

[Design](DESIGN.md), [screen](bibliography/), [ideal risk](../phase-1241-shared-reference-risk/FINAL-MEMO.md), [single ladder](../phase-1257-single-ladder-efficiency/FINAL-MEMO.md), [prefix test](../phase-1261-prefix-translation/FINAL-MEMO.md). Relative rail charge, equatorial independent survivors, fixed flagged p>0, sine reference of d levels with d/√N→λ in (0,∞). Allow arbitrary invariant instruments and coherent degeneracy within a charge sector. Neither a second phase standard nor access to emitted systems is used. The neutral dimension matters.

## NB1262A · PROVED · Adjacent affinity by random allocation

Take n=Bm, B of order n^(1/5), m even. For a symmetric signal layer J let K be its vector of B block weights, distributed as a uniform size J subset of n places counted in equal blocks. Independently on reference basis index l let A be multinomial from l uniform block draws. Write P(l,J) for the law of Z=K+A. Uniformly in l and |J−n/2|≤√n log n,

    ||√P(l,J)−√P(l+1,J−1)||²₂ = O(log⁴ n / m²) + o(n^−3) = o(1/n).

Indeed first omit the common convolution with l draws, which contracts root distance by Cauchy-Schwarz. Compare the original K with a J−1 subset plus one independent block draw. On the original support the latter to former mass ratio is

    R(k) = (n−J+1)/J · (1/B) Σ_i k_i/(m−k_i+1).

This follows by decrementing each positive coordinate in the product of binomial coefficients. Restrict to |k_i−J/B|≤√m log n for every i. Taylor expand x/(m+1−x) around J/B. The linear sum vanishes, the second derivative is O(m^−2) there, and the constant after scaling is (n−J+1)/(n−J+B). Thus |R−1|=O(log² n/m). The squared root discrepancy there is bounded by the squared ratio error integrated against the first law.

Both tails, including impossible original counts, are superpolynomially small. For clarity, a sample of s positions without replacement from a binary population has count deviation probability ≤2 exp(−2t²/s) at threshold t. Reveal the s positions in order. The conditional expected final count changes between the two possible next answers by (n−s)/(n−i) at reveal i<n, at most one (a final determined step costs zero). A centered variable of range one has log moment generating function ≤u²/8 by integrating twice its tilted variance ≤1/4. Iterate and optimize the exponential bound. Apply with s=m to each block and allow a shift of two in the second law. This proves the estimate including support mismatch.

## NB1262B · PROVED · Streaming attainment with asymptotically minimal input span

Take h=ceil(n^0.46), start at charge 4h+l, and allow 0 through W=d−1+8h. The fixed offset is sharp. In each l sector coherently prepare square roots of the multinomial probabilities with neutral labels A, retaining l. An equivalent online preparation splits the remaining count at each block by the binomial rule with probability reciprocal to the number of blocks left. All splits are controlled isometries in neutral multiplicity. Store incoming bits coherently in neutral labels while transferring their charge to the ladder, less the outgoing bit. For the conceptual uncompressed implementation keep every input label orthogonal. At the end of each block i<B measure only Z_i=K_i+A_i in a neutral register. During block one emit m/2 units. During block i+1 emit Z_i units. For any required count c use cumulative floor(jc/m) through slot j. The last Z_B need not be emitted. This is causal, with one outgoing rail bit per survivor. Each update preserves total charge on each basis vector and retains orthogonal parents. If a scheduled count is infeasible or a next charge would exit the ladder, flag failure before that operation, switch to passing the incoming bit through and report uniformly. The tests are diagonal and invariant. Failure histories may be refined arbitrarily.

Here are explicit overflow estimates. For central J as above require every within-block prefix of length j to have count within h of j/2. Its mean differs by at most m log n/√n=o(h). The preceding tail bound and a union over n prefixes give superpolynomially small failure since h²/m grows as a positive power. Each A_i has mean l/B=O(n^0.3), and P(A_i≥h)≤exp((e−1)l/B−h) by its exponential moment. On this good set all Z_i are feasible. At the start of block i≥2 the charge is

    4h + l − Σ_{r≤i−2} A_r + K_{i−1}−m/2.

During the block the allocation subtraction interpolates linearly to include A_{i−1}. The remaining deviation from 4h plus unallocated charge is the previous count deviation times 1−j/m, plus current prefix deviation and floor error, bounded by 2h+1. Block one has only the current deviation and floor error. Hence all operations succeed. These are probabilities on basis inputs l and symmetric J, since the retained labels prevent interference in diagonal tests.

At the end measure the remaining charge, thereby learning T=l+J from it and the known outputs. Given T the missing Z_B is determined. For a fixed successful record and T, each possible l gives a pure unnormalized vector with squared norm equal to its successful record probability on layer J=T−l. Distinct l are orthogonal and the vectors are known up to the signal phase exp(iJθ). Use a covariant Fourier POVM on their normalized directions with phases indexed by J (density given by the outer product of their sum weighted by exp(iJφ), against normalized Haar measure). This is invariant since all directions have the same charge. Complete arbitrarily on the unused space. It erases the which-layer label in the report.

Writing r_l for sine amplitudes and b_J for fair binomial masses, the first cosine moment sums r_l r_{l+1}√(b_J b_{J−1}) times the successful record affinity for each adjacent pair. This follows by integrating the Fourier density, which selects only adjacent indices. Chord risk is twice one minus twice this moment. Successful laws are subdistributions of Z on each layer, losing superpolynomially small mass centrally. Removing mass ε changes a square-root vector by at most √ε in norm. NB1262A therefore gives affinity 1−o(1/n) uniformly on central edges (shrink the central interval by one). The other edges have superpolynomially small total weight by the independent-bit version of the same concentration argument and Cauchy-Schwarz. The weights sum to at most one. Thus the uniform-in-phase excess over the unrestricted n-probe optimum is o(1/n).

## NB1262C · PROVED · Workspace and survival

Polynomial neutral dimension suffices. Use the online split and keep past Z values classically. In a successful branch after any slot group the virtual orthogonal histories by l, remaining unassigned count after the current split, current allocation, and current block prefix weight. Completed block weights sum to the sum of past Z minus the allocated count in completed blocks, fixed by this tuple and the record. Thus charge and total number of incoming ones are fixed in each group. All histories in a group have a common phase and known relative amplitudes, including after removal of failed paths. Each nonempty group needs just one normalized direction. These directions are orthogonal, and compression to tuple labels is an isometry on their span within each charge. At the next slot compose its inverse on this span with the virtual update and the next compression. The new grouped direction is valid on the physical input family because all contributions have the same total phase, also on symmetric layers with a fixed remaining suffix. Formally compress by projecting onto the new span and flagging its complement, which has zero probability on this family. This gives a finite instrument directly via its compressed matrix elements, with no need to materialize the virtual histories. Splits may be made just after the preceding block measurement. At most d(d+1)²(m+1) neutral directions per sector suffice at slot boundaries, plus classical records and failure flags. No efficient synthesis or small gate count is asserted.

For fixed p choose B=floor(N^0.2), m the largest even integer with Bm≤pN−N^0.7. Use the first n=Bm survivors. Insufficient survivors have superpolynomially small probability by the same bounded increment estimate. Excess survivors can pass through. Since n/N→p, the signal term is 1/(pN)+o(1/N) by SR1241 and the reference term is π²/(λ²N)+o(1/N) by the sine affinity. Therefore

    N · worst chord risk → 1/p + π²/λ²,      W/√N → λ.

The span is minimal to leading order for hosting the stipulated input ladder unchanged. This construction satisfies all cuts of the prefix test by actual causal implementation. It escapes the classical marginal in FR1260 by coherent storage of the allocation and input labels. The comparison concerns charge span, not total Hilbert dimension.

## OPEN

Can bounded multiplicity suffice, in particular multiplicity one with phase feedback? The polynomial upper bound does not settle that. Control bandwidth, continuum electronic synthesis, nuisance calibration and priority remain open. The [exact enumeration](checks/routing.py) tests the finite allocation formula and scheduling identity only.
