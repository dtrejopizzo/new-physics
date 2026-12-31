# CLOSED · Estimation-only cost of parallel Schur memory
## Record check
[Coverage](bibliography/). DERIVED. Reopen [SC1395C](../phase-1395-schur-correction/FINAL-MEMO.md). Use n independent tracial spin inputs with X,Z scores and total deficit l=2n−F_X−F_Z. Permit arbitrary local instruments, noiseless classical history and a fresh independent parallel bank at every gap. All quantum carry crosses that bank, without preshared entanglement across the boundary. Width m_i is any finite nonnegative integer chosen before transmission using history and randomization. Zero width retains only classical data. No Bell-pair fidelity is required.

## EW1396A · PROVED · Hidden hazard and a peak-width converse
For a Schur channel with positive definite correlation matrix G let q be its smallest eigenvalue. For 0<q<1 the channel mixes complete dephasing with weight q and the Schur channel (G−qI)/(1−q) otherwise. Indeed both correlation matrices have diagonal one and are positive. The bank has a hidden complete classical branch of probability q^{m_i} conditional on the past. This weight is maximal for a convex measure-and-prepare component: Choi support in the diagonal span forces every product vector there onto one coordinate, and trace preservation then forces complete dephasing. The largest removable diagonal multiple is the least eigenvalue, which multiplies under tensor products. Reveal the flags and preparation labels only to a comparison decoder as in [IB1392A](../phase-1392-imperfect-boundaries/FINAL-MEMO.md). This leaves the allocation law unchanged.

For a deterministic width cap M, two slots distance j apart are in the same uninterrupted segment with probability at most (1−q^M)^j by successive conditioning. Thus E Σ T_k²≤n(2/q^M−1) by counting ordered pairs. [SC1391C](../phase-1391-stopped-centralizer/FINAL-MEMO.md) implies

l ≥ c n / √(2/q^M−1).

In particular l≤K√n requires M≥(log n−O_K(1))/log(1/q), with the input scores fixed. The proof also works with bounded noncommuting centralizer scores. At q=1 every gap is classical and l is linear regardless of width.

## EW1396B · PROVED · Adaptive total spending
Suppose l≤K√n. By SC1391C the refined process has probability ≥b of a segment of length ≥an for constants a,b>0 depending only on K and the input. Divide the gaps into full deterministic windows of length L=floor(an/4) and a remainder. For large n at least one of at most J=ceil(8/a) full windows is then free of hidden complete branches.

For any fixed window let Q_i=q^{m_i}. The product of the survival indicator through gap i and exp(Σ Q_j) from the window start through i is a nonnegative supermartingale starting at one: the conditional multiplier has expectation (1−Q_i)exp(Q_i)≤1 after choosing the width. Consequently the probability of survival with cumulative hazard ≥H is at most exp(−H), even though the widths on surviving paths may be biased. Set H=log(2J/b). By union bound with probability ≥b/2 a full window has Σ Q_i≤H. Jensen gives on that path

Σ_window m_i ≥ L log(L/H)/log(1/q).

In fact at most H n^β gaps there have m_i≤β log n/log(1/q) for each fixed 0<β<1. Dropping the hidden flags preserves the event that some window has this spending profile. Thus **expected total uses are Ω(n log n)**, with a positive probability of spending that order even in one macroscopic interval. This does not assert a high probability guarantee on every path.

By SC1395C a fixed nonorthogonal pair suffices for O(n log n) total uses and O(log n) peak width, including streaming compression and the failure cost. Every positive definite G other than identity has such a pair. Hence both orders match for that class, even when only the two scores are requested. If a reported independent cut freezes the record at a random prefix as in PT1386, select a late prefix with O(√n) deficit by the gap weights. Its allocation law up to the preceding gap is shared by all longer surviving runs, whose total probability is bounded below. This extension assumes the decoder can read the protected register at the stop.

## EW1396C · PROVED · Nonuniform banks and the singular limit
For distinct independent channels selected before the gap replace m_i log(1/q) by the sum of negative log minimum eigenvalues in that bank. The same product hazard and Jensen argument force order n log n of this weighted resource. Converting to physical uses requires a uniform positive eigenvalue floor. For the trine G₀ from PD1394, take G_δ=(1−δ)G₀+δI. Its minimum eigenvalue is δ and nonzero overlaps have magnitude (1−δ)/2. For 0<δ≤1/2 the upper coding order is uniform, but the lower peak coefficient 1/log(1/δ) vanishes as δ decreases. At δ=0 no positive complete branch exists even at finite tensor width (the least eigenvalue is zero and the same diagonal Choi argument applies). Thus the argument cannot settle the trine by continuity. The independent environmental projectors there exclude a perfect code, but the Bell converse alone gives no estimation lower bound.

## Next dependency
Test a genuinely singular trine bank via local information loss, without assuming a conditional density floor or identifying a Bell test with score estimation. All hardware and priority gates remain open.
