# CLOSED · A growing non-Gaussian supply bypasses the Slater obstruction

## Record check

[Design](DESIGN.md), [literature leads](bibliography/), [check](checks/teleport.py), [receipt](experiments/teleport.txt). Reopen [1070](../phase-1070-passive-covariance-martingale/FINAL-MEMO.md) route 2 by growing both the charge and the support of a supplied resource. The prefix/suffix idea follows optical gate teleportation. The calculation here uses fermionic minors and tracks record timing. Priority OPEN.

## FGT1071A · PROVED · A heralded density phase

Fix n≥1. Write |j⟩ for the determinant on two n-rail banks A,B filling A positions 1 through j and B positions j+1 through n. Use two such blocks and supply the state

    (n+1)^−1 Σ_{j,k=0}^n (−1)^(jk) |j⟩ |k⟩.

It is normalized by orthogonality and has exactly 2n electrons. It is not a Slater determinant: each block has fixed number, so the one-particle matrix has no cross-block terms. A determinant would therefore have a block diagonal occupied projector and factor across blocks. The displayed coefficient matrix has a nonzero two-by-two minor already on indices 0,1.

For targets X,Y place modes in the order X,A,B,Y,C,D, followed by spectators, where C,D denote the second resource block. Moving Y past the first resource from adjacent target order incurs (−1)^(n y) for occupation y, removable by a mode phase. More generally all reorderings are physical orbital permutations with their exterior signs. For each block mix its target (index zero) and first bank by the normalized Fourier matrix with entries ω^(rs)/√(n+1), ω=exp(2πi/(n+1)), then count those n+1 modes individually.

Suppose the first count set is R of size p in 1,...,n. For target bit x the unique contributing prefix length is j=p−x. The occupied Fourier columns are 1,...,p for x=0 and 0,...,p−1 for x=1. Their ordered determinants differ by exactly ω^(ΣR), since each row acquires its own phase with no column permutation. The output B has positions below p empty, above p filled, and bit x at p. The second count set similarly fixes k=q−y and places y at D position q. The resource sign is

    (−1)^((p−x)(q−y)) = (−1)^(pq) (−1)^(qx+py) (−1)^(xy).

The Fourier ratios and middle sign are known single-mode phases. Bring the two outputs to the target positions preserving their order: every crossing is with a known occupied or empty rail, hence only further known single-bit signs arise. One may keep measured strings parked until this permutation and then discard their fixed occupations. Each successful string therefore induces a scalar times the desired density phase on the entire target Fock space, also with entangled spectators. No qubit tensor convention is needed. The probability for each fixed interior pair p,q summed over rows is 1/(n+1)² by normalization of the two exterior Fourier columns. Total heralded success is (n/(n+1))², independent of input. Endpoints are failures, not postselected data.

## FGT1071B · PROVED · Perfect-reuse separation depends on the resource class

Replace the at most 432 density phases of [1062](../phase-1062-passive-readout-obstruction/FINAL-MEMO.md) by independent packets. Pad unused gates by independent classical coins with the same success probability. On first failure abandon the pair with zero score. The 24 first-stage gates only touch available modes before the second grant. If this stage fails, never grant the second direction. On a successful first stage use the original decision. No density gate acts on the signal online. The ancilla preparation is an input assumption, not a free passive synthesis.

The complete successful transcript is the ideal joint law multiplied by P_n=(n/(n+1))^864, including branches shortened by the stop. This follows by composing scalar successful maps and padding after any early stop. The one-grant probability is at least its ideal value since first-stage failure can only save access. The classical information matrix including a distinct failure symbol is P_n times the ideal matrix (coarsen all failures to one constant-probability flag). Thus for d=4/5 the nominal mean rank is at most 1.64 and the full projected two-coordinate information is approached as n grows. This does not use recycling. Exact finite saturation remains excluded by 1063. Together with 1067 and 1070, this distinguishes growing non-Gaussian charge from unlimited determinant supplies. It does not resolve perfect reuse with bounded charge on growing entangled support.

## FGT1071C · CONDITIONAL · Finite thermal comparison with all failures counted

Use [1061](../phase-1061-joint-classical-phase-record/FINAL-MEMO.md) with its two unknown coordinates and 85000 partner cap. Choose n=100000. Bernoulli's inequality gives P_n≥1−864/(n+1)>0.99. Randomly replace a completed success by a zero report with probability 1−0.99/P_n. In the projected product experiment the first and second score moments per pair are now exactly 0.99 times the ideal ones. The probability of requesting the second partner cannot increase, so the same overflow bound holds. An implementation may abort before exceeding the cap. Discard the partially accumulated estimate on abort. This keeps every attempted pair and prices failures without conditioning the risk on success.

The check uses J=0.99·60000 with the old conservative derivative bounds and divides both sums by J+40000 before clipping. The whole-input transfer bound remains valid by adjoining the same independent packets. The receipt reports Fourier terms checked for n≤6, charge per attempted pair and outward endpoints in trillionths. The minor checks test the row shift term by term, not resource preparation.

| Coordinate | Passive with supplied packets, MSE below | Fresh with other coordinate disclosed, MSE above |
|---|---:|---:|
| Common | 0.000010097065 | 0.000010494752 |
| Differential | 0.000010097065 | 0.000010263929 |

The fresh lower bounds already allow unrestricted processing of the granted modes. At most 86,400,001 ancillary electrons per pair including the occupied flag are budgeted, or 4,320,000,050,000 over the experiment. The supplied coherent states, Fourier mixing, storage and precision requirements are not hardware priced. This is an existence result with a very large resource cost. It does not pass gate IV. The next issue is whether charge growth is necessary with perfect recycling or whether growing orbital support alone suffices.
