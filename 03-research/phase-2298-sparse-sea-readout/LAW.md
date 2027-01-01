# Rare coherent readout of leakage directions

## Record check
[2297 A–F](../phase-2297-modular-memory/LAW.md) concern one amplitude-preserving projection. [2296 A–C](../phase-2296-sea-contrast/LAW.md) price matched blanks. [Screen](bibliography/) is preliminary. The schedule exponent below is a sufficient analytic choice.

## SR2298A · CONDITIONAL · Receiver class
Use the positive pair, energy budget B≥200, pair transmission at least half and independent quasifree negative-frequency backgrounds of 2295–96. Uniform known efficiency η, n matched blocks (2n windows), N=nη². Permit two predetermined local memory settings, each an orthogonal aperture projection followed by a lossless number-preserving isometry into temporal output modes before the same randomized delay analyzer. Keep every count. A unitary change of temporal modes may require work, storage and arbitrarily fast control. None is priced here. Occupation means expected accepted sea particles per rail before detection loss, averaged over the schedule.

## SR2298B · PROVED · Joint guarantee
As N grows there is a schedule with expected half trace loss for the gated orbital target at most

    C min(1, B^(3/5) N^(−1/5))

and average occupation O(N^(−1/20) log²(eN)), even for the filled negative half-line. Thus a logarithmic multiplier in the previous sufficient risk bound is avoidable in A. This does not identify the optimal exponent of A. For B³≥N the trivial estimate and closed ports suffice. Below assume B³<N and sufficiently large N.

## SR2298C · PROVED · Low-dimensional leakage
Use the one-rail memory P of 2297B with ε=1/N, M comparable to N² and r=ceil(2 log₂ N)+C₂. Split P=G+D orthogonally. Put in D the zero mode, all retained negative directions and, on each positive dyadic block a≤k<2a, the span of coefficient polynomials of degree below r. Its rank d is O(log²(eN)). Then

    Tr G A G ≤ C 3^(−2r) log(eM) ≤ C/N,

where A is the aperture sea. Indeed for a negative incident frequency −ω the column restricted to positive k has entries proportional to (exp(−iω)−1)/(ω+2πk). The r-term geometric expansion of 2297B lies in D. Integrating its squared residual over ω≥0 and summing k bounds the squared Hilbert-Schmidt norm after projection onto G, exactly the trace on the left. Every allowed background is dominated by A. The full P costs at most d+C/N.

## SR2298D · PROVED · Two settings preserve all mixed terms
For X=G,D Gram-Schmidt the projected Neumann cosines X c_k in increasing index, skipping dependencies. The first 2i input cosines after X lie in the first min(2i,rank X) resulting directions. Encode the G and D orthonormal lists into disjoint sets of normalized output cosines (even and odd indices respectively). The frequent setting admits G only. The rare setting admits both coherently without a label measurement. The delay weights of 2296B now read matrix entries in this encoded basis, since the accepted covariance is pushed forward by the same local isometry and pulled back by the signed weights. The Wick bound of 2296C uses only the output sup norms and admitted trace. It is independent of cosine index.

Write R for the unnormalized gated pair density and let F_i denote the two-rail shell of 2295B. Expand the block F_i(P⊗P)R(P⊗P)F_j into 16 terms indexed by G or D on each of four legs. In a row sector X⊗Y the needed coordinates have count at most 4i² and at most 2id when either letter is D. Indeed the shell lies in the tensor square of the first 2i cosines. Coordinate conversion back to the shell on either side is a contraction, being a composition of projections and isometries. The analogous column bound holds for j. Only retained blocks need to be encoded. Truncating both lists to the largest required prefix preserves these entries exactly and can only decrease admitted trace.

## SR2298E · PROVED · Budget and risk
Take f=N^(−1/20)/4 and floor(nf) rare matched blocks, the rest frequent. For large N these counts are at least nf/2 and n/2 respectively. C proves the asserted average occupation, including blanks. For dyadic i≤j retain blocks satisfying

    i³ j² ≤ B √N.

In particular j≤(B√N)^(1/2), so O((B√N)^(1/2)) modes per rail suffice after prefix truncation. Use frequent samples for the all-G term and rare samples for all other terms. There is no per-block sample splitting because the same event list supplies every coefficient for that setting.

The all-G term has expected block trace error ≤C i²j/√N by 2296C, summing entry mean squares, multiplying by square root of row dimension and applying the contractions of D. The projection bias of the *sum* versus R is bounded by 4√(1+B)/N in trace norm by 2297F, hence at most C/√N per entry. This contributes at most the same block order. For omitted blocks use C B/(ij) from the original R, not a regularity assumption on projected states. Summing these terms gives C B^(3/5) N^(−1/5) by the geometric sum of 2294C.

For any remaining term the number of entries is at most C i²j² d/i, since a D on the column gives the smaller factor d/j. The trace to Hilbert-Schmidt conversion still costs at most 2i. Its expected block trace error is therefore bounded by

    C (1+d) √d i^(3/2) j / √(N f)
    ≤ C (1+d) √d B^(1/2) N^(−1/4) f^(−1/2).

Here the last step is exactly the retention rule. At most C log²(eN) blocks are retained since B³<N. Including the fifteen terms and mirrors gives O(log⁵(eN) B^(1/2) N^(−9/40)). Relative to the target this is O(log⁵(eN) B^(−1/10) N^(−1/40)), tending to zero. Correlation among coefficient estimates does not affect any sum of entry mean squares. Hermitize, take positive part and normalize as in 2296D using the original transmission floor. This proves B. The slow asymptotic comparison gives no useful crossover guarantee at 100000 shots.

## SR2298F · NO-GO · Why coherent access matters
For abstract accepted normalized modes g in G and h in D, the orthogonal states (g±h)/√2 have identical outputs after dephasing the two sectors. Thus replacing the rare coherent setting by a classical choice between the sectors does not implement the cross-entry identity on general memory inputs. This is not a lower bound for the energy-constrained source family.

## SR2298G · NUMERICAL · Finite controls
The [script](checks/control.py) checks the retention inequality, dimension saving for each of fifteen patterns and exact power arithmetic. It does not establish hardware feasibility.

## SR2298H · OPEN · Physical resource
The two isometries are formal. Can one realize the same risk with finite response and bounded conversion energy, or does suppressing sea occupation move a necessary cost into the control? No result here bounds peak occupancy by its average or equates vanishing average background with vanishing sample cost.
