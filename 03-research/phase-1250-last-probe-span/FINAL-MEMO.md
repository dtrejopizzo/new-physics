# CLOSED · A future erasure forces charge coverage

## Record check

[Design](DESIGN.md), [screen](bibliography/), [terminal classical record](../phase-1249-terminal-observable/FINAL-MEMO.md), [shared optimum](../phase-1241-shared-reference-risk/FINAL-MEMO.md). Return to noiseless storage to separate a symmetry obstruction from diffusion. Condition on n surviving equatorial probes before the cut. One independent d-level sine reference, d≥2, is already available. A final probe survives with probability strictly between zero and one. Its flag is unavailable before compression. Use one fixed phase throughout. All retained resources count as memory. Instruments are covariant for simultaneous second-rail rotations, records neutral, final POVMs invariant. No other reference, phase-bearing control or correlated bypass. Count distinct integer weights, allowing arbitrary finite degeneracies and classical branching.

## LS1250A · PROVED · Exact minimum of n+d consecutive weights

Index the prefix by normalized symmetric weights j=0,…,n and reference weights l=0,…,d−1. Any pre-cut protocol is a covariant channel on that input. Resolve it into homogeneous Kraus operators K mapping input total q to output weight q+s for a fixed shift s per Kraus operator. Indeed covariance makes its positive Choi matrix block diagonal in output minus input weight, so diagonalize each block. Classical outcomes may be included in the output. For general classical outcomes with finite quantum registers use the Choi measure's trace as dominating measure and columns of the positive square root of each block density, with sums replaced by integrals. The argument then holds almost everywhere.

The collective uniform-prior cosine optimum for each flag equals the corresponding binomial affinity times the reference affinity by SR1241. Both are attainable by carrying the full input. A minimax optimum must attain both average optima since both flags have positive probability and the collective rule has constant risk. In each total sector the adjacent signal-weight coefficients of the first harmonic are strictly positive on every existing edge. Consequently the real first-moment matrix element on each such edge must equal one: each is at most one by contraction, and a direct sum of ladder shifts attains all bounds at once.

For any such edge between unit input vectors u,v the pulled-back element has modulus bounded by

    Σ_K ||Ku|| ||Kv|| ≤ 1,

including identity on a future system where appropriate. This follows by applying the output contraction separately to each Kraus term. Equality requires identical norm profiles for u and v by Cauchy-Schwarz. For the erased flag this proves, for each K,

    ||K |j,l⟩||² = g_{j+l}

for nonnegative numbers g depending on K. Even singleton sectors define such a number. For the surviving flag the weight-j symmetric vector of n+1 probes splits into prefix weights j and j−1 with squared coefficients (n+1−j)/(n+1) and j/(n+1), tensored with orthogonal final bits. Therefore its squared norm after K on the prefix and reference, in total sector q=j+l, is

    [(n+1−j) g_q + j g_{q−1}]/(n+1).

For every q=1,…,n+d−1 the allowed j from max(0,q−d+1) to min(q,n+1) include two neighbors. Equality along their edge forces g_q=g_{q−1}. Each nonzero Kraus branch on the promised span must thus carry every q from 0 to n+d−1 at the same nonzero norm. Its output contains an entire translated interval of n+d weights. Keeping the symmetric prefix and reference realizes that many, with degeneracies. This proves sharp weight count, not minimum Hilbert dimension or minimum energy. For 100000 launches, d=1391, exact equality across all flags requires 101390 weights on the all-surviving prefix, however rare. Random timing of the last loss is essential to this proof. It does not establish the same necessity if the last flag is given in advance.

## LS1250B · PROVED · Exact threshold for a neutral cut

Suppose instead the memory after m fixed launches transforms trivially as an observable algebra, including all retained classical records and neutral quantum memory. A block-diagonal mixture of sharp weights also suffices. The remaining probes rotate together by θ, so invariance makes every later outcome independent of their common phase for each fixed prefix memory state. Equivalently replace those probes by their phase average. The overall decision then induces an invariant prefix POVM. This argument requires fresh independent probes given θ. The prefix optimum is attainable by measuring immediately and retaining the report. Thus even arbitrary neutral storage cannot improve on stopping at m. Here the record size is unrestricted.

With p=4/5, d=1391 and squared chord target 0.0000176, the first sufficient m is 99949. To certify it let n be binomial(m,p), h=n+1, X the mean of h independent fair signs as in SR1241B. The signal-only risk is E 2(1−√(1−X²)). For u in [0,1] this function of u=X² lies between u+u²/4 and u+u²/4+u³: the excess above u is u²/(1+√(1−u))², and subtracting u²/4 leaves u³ times (3+√(1−u))/(4(1+√(1−u))³). Conditional second and fourth moments are 1/h and 3/h²−2/h³. The sixth is ≤15/h³ by pairing sign indices (all even multiplicities admit a pairing).

Let a,b,c be the reciprocals of (m+1)p, (m+1)(m+2)p² and (m+1)(m+2)(m+3)p³ respectively. The expectation of 1/[h⋯(h+k−1)] is the corresponding reciprocal times Pr{Bin(m+k,p)≥k}, by shifting indices. Also 1/h³≤6/[h(h+1)(h+2)] and 0≤1/h²−1/[h(h+1)]≤3/[h(h+1)(h+2)]. Hence the signal risk lies between

    a(1−5⁻³⁰) + 3b(1−10⁻¹⁸)/4 − 3c
    a + 3(b+3c)/4 + 90c

at the two tested m, using the elementary zero-or-one success tail. Apply the shared reference product law with the alternating Machin and cosine bounds of SR1241B (upper cosine-loss expansion through order six). The [rational check](checks/span.py) gives [disjoint enclosures](experiments/span.txt) for m=99948 and 99949. More launches cannot worsen optimal risk since they can be ignored. The adjacent test counts were chosen after a local arithmetic scan.

## OPEN

The terminal one-bit construction still applies after the decision to stop. Exact collective equality before an unknown final flag is much stronger than meeting a finite risk target. Quantify the deficit of limited charged spans without relying on rare histories, and include diffusion before inferring hardware requirements. Priority remains open.
