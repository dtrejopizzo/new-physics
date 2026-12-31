# CLOSED · Quantum memory and fabricated records

## Record check

[Design](DESIGN.md), [screen](bibliography/), [three effects](../phase-1227-quantum-axis-leakage/FINAL-MEMO.md), [late probe](../phase-1223-late-probe-encoding/FINAL-MEMO.md), [input randomization](../phase-1222-occupied-port-twirl/FINAL-MEMO.md). Use the affine report of MW1225D. A single channel from the program now supplies the ten-mode input and arbitrary detector memory jointly. Include any preparation-side or detector-side advance information in the program. The local promise is on the active reduction only. After the fixed network, implement **fresh independent uniform signs on all ten output modes** and the independent uniform output permutation before the detector. These are in addition to the earlier input operations. The detector can implement any POVM on these modes and its memory, reporting any subset, with malformed outputs scored zero. No knowledge of current coins, axis or sign except via the program and received modes. No communication back to change the prepared input. The trusted processor undoes the permutation. The theorem is conditional on this causal interface, not device independent.

## UM1228A · PROVED · Operator-valued routing reduction

Average the detector POVM over the output signs. In the occupation basis independent signs annihilate every matrix element between distinct strings, even with operator coefficients on memory. Thus conditional on physical occupied set C, reported subsets have memory effects F_{C,D}≥0 summing to identity including any invalid output. For a logical occupied set of size n, average over permutations. The memory effects for a reported triple are constant on each orbit indexed by r, its intersection size with the logical input. Indeed permutation signs on determinants cancel on diagonal blocks. Write E_{nr} for the sum on that orbit; it is independent of the logical input subset of size n. Each logical triple of overlap r gets effect

    E_{nr} / [binomial(n,r) binomial(10−n,3−r)].

These positive operators sum over feasible r to at most identity. They need not commute. Equivalently for calculating a mean we may consider the individual uniform overlap rules tensored with their effects. This argument permits correlated false positives, missed clicks and coherent attacks with memory.

## UM1228B · PROVED · Two response coefficients

For a plus signal, active charge k and auxiliary charge l put n=1+k+l. For a fixed overlap rule define

    C_d(n,r) = Σ_{j=0}^d (−1)^(d−j) binomial(d,j)
          · [binomial(r,j)/binomial(n,j)]
          · [binomial(3−r,d−j)/binomial(10−n,d−j)].

Use this expression when d≤n≤10−d. It is the leading coefficient sum for the probability of including d specified labels grouped by their input membership. For triples it is also the third forward difference of the probability of reporting one specified triple as a function of its overlap with the input. A minus signal reverses both responses. Vacuum and double signals give zero by the fresh fair sign and LP1223A dephasing.

The X-axis score after sign averaging is x/5 times identity, with

    x=(k−l) C₂(n,r)/2     for 2≤n≤8,   x=0 otherwise.

Indeed the real report on a triple is minus its number of matched pairs (same position in opposite halves), either zero or one. For a fixed matched pair with j occupied endpoints the inclusion probability is the product of the two ratios in C₂. Summing the resulting quadratic polynomial over the five pairs gives a constant at fixed n plus C₂ times the original matched count. At n=1 or 9 the matched count and membership histogram are fixed. To evaluate its harmonic, write each pair in symmetric and antisymmetric coordinates. Double occupation is invariant under this two-port rotation. The encoded plus probe on X occupies the symmetric signal for the positive sign and the antisymmetric one for the negative sign. In the symmetric coordinates the other columns are V on A, and in the antisymmetric coordinates V on B. The difference of the matched-count expectations is (l−k)/5 since the signal has uniform intensities, and terms involving a lone signal operator vanish at fixed signal occupation. The remaining product of the two background occupations cancels. Sign averaging and the negative report give the formula as an operator on the charge block.

The Y-axis score vanishes unless k=2. At k=2 it is

    (2/5) y (Π−Π'),       y=C₃(n,r).

To verify, let f(T) be the imaginary report of a triple: +1 for two left and one right with three distinct position labels, −1 for the reversed split, zero otherwise. The sum over all triples is zero. Summing f over triples containing a fixed label gives +6 for left and −6 for right. For a fixed pair it gives +3 for two left, −3 for two right and zero for opposite sides. Therefore the zeroth, first and second terms of the overlap polynomial summed against f depend only on total left and right counts. These counts have no signal phase dependence: the left signal orbital is entirely on the left, orthogonal to all ancillary columns, so the total counts commute with the signal phase rotation. The third term is C₃ times the sum of f over all occupied triples. For n<3 or n>7 there are at most three possible overlap values; interpolation of degree at most two suffices and the response vanishes. For the remaining n the occupied-triple sum is the unnormalized lift of FP1221A. By OP1222A and QL1227A at pure Y its mixed and auxiliary blocks vanish and the active pair operator is (2/5)(Π−Π'). Its three-particle lift vanishes by the equal one-body matrices and its four-particle lift by trace zero. This proves the claim. The input randomizations remove all inter-block coherences as in LP1223A, also when the detector has memory.

## UM1228C · PROVED · The program game is unchanged

For all 92 feasible (k,l,r) the rational inequalities are

    |x|≤1,    and when k=2,   |y|≤1,   sign(y)x≥2|y|−1.

The [exhaustive rational calculation](checks/overlap.py) enumerates k,l from 0 to 4 and max(0,n−7)≤r≤min(n,3). The [receipt](experiments/overlap.txt) lists all nontrivial y cases. The n=7,r=0 case has x=y=−1, so an argument assuming nonnegative effective transmission would fail.

For k=2 and each r with nonzero y place weight |y| E_{nr} on the signal sign sign(y) with Π to define P, and on the opposite signal sign with Π' to define M. Sum over auxiliary sectors and r. Both effects are bounded by their respective active projectors tensored with identity and their sum is at most identity. Pull back through the joint preparation channel. Then Y reward is bounded by (2/5)(P+M). On the M branch the scaled X response is −sign(y)x≤1−2|y|. Elsewhere it is at most one. Adding these inequalities tensored with each positive memory effect and allowing zero-scored records gives X reward at most (I−2M)/5. No simultaneous diagonalization of memory effects is required.

Thus every upper bound and effect cap of QL1227A holds with this enlarged adversary. Honest occupation counting is still admissible and output signs preserve its law, so the exact mean optima in QL1227A–D are unchanged. In particular with no advance information the sharp null ceiling remains 1/5. With the channel promise and fair axes it is 1/5+T/10. With only the actual-input promise the exact three-effect optimization is necessary. The full-record replica of QL1227C still works for the honest counter. This does not assert indistinguishability under arbitrary alternative measurements of the incident state.

## Scope and controls

No detector response guarantee is possible for power without additional assumptions: reporting the empty set always gives zero for any target. The proof gives soundness against an arbitrary final POVM under trusted routing and encoding. It does not tolerate leakage of those keys, additional unrandomized signal paths or a program that omits detector-side advance information. The bound is a one-round conditional statement. For sequential confidence one must impose the corresponding program promises after each history. Hardware cost, optimized alternative networks and priority remain OPEN.
