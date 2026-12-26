# An operational constraint on simultaneous information

26 December 2026 · [Objective](20-GOAL.md) · [Proof](../03-research/phase-051-access-kernel/FINAL-MEMO.md) · [Priority comparison](../03-research/phase-051-access-kernel/bibliography/)

## Decision

**PROVED, scoped to the stated model.** One invariant feasibility condition inside ordinary quantum mechanics accounts for preparation uncertainty, simultaneous classical decisions and loss under restriction of the observable algebra. It applies to finite decision lists on a single copy with no quantum memory after the measurement. We have not established a new physical axiom, a violation of canonical uncertainty, evidence for electron constituents or a universal scalar replacing all task-specific bounds.

## The condition

Before choosing a detector, specify a represented unital observable algebra N, the preparation vectors and their relative phases, the questions, allowed outcomes and costs. Include reference systems explicitly. A hidden reference is acted on trivially by N. Let G be the Gram kernel of vectors spanning the representation, including the fluctuation vectors of interest and the orbit under the commutant. The same classical record must answer every requested question. Index its outcomes by strings j of prospective answers.

**PROVED · AK1.** The permitted partitions of G are exactly
$$
 \sum_j K_j=G,\qquad K_j\succeq0,\qquad
 K_j(Tx,y)=K_j(x,T^*y)\quad (T\in N').
$$
Each diagonal gives an outcome probability on a unit vector. Finite lists of matrix elements are approximable for C*-access and attained for von Neumann access. This is a characterization independent of the objective function, preserving all scores under simultaneous unitary transport. Less access means more commutant identities to satisfy. The positivity constraints can be tested before constructing a physical measurement. Conversely the dominated forms reconstruct the effects. Admissible ideal effects need not be realizable by a particular passive circuit.

## What is coupled

1. **PROVED · AK2–3.** Summing outcomes gives the Robertson–Schrödinger determinant on centered preparation vectors. For the coherent binary tests formed from those very vectors, the imaginary entry of the same normalized minor determines the full-access two-request support. For canonical variables on Schwartz preparations and two equal-weight delayed requests, the best success is
$$
 \frac{1}{2}\left(1+\sqrt{\frac{1+\sqrt{1-(\hbar/(2\Delta X\Delta P))^2}}{2}}\right).
$$
The task is to recognize the sign of a coherent superposition of the reference packet with its normalized position or momentum fluctuation. A larger preparation product can make the encoding axes closer and the signs easier to read. It does not improve the preparation precision. With maximal imaginary overlap the achievable advantage boundary is the sharp qubit joint-measurement disk. [SG1–2](../03-research/phase-041-signal-geometry/FINAL-MEMO.md) and [CG3](../03-research/phase-042-conditional-gram/FINAL-MEMO.md) show why neither the average state alone nor a few moments suffice under access restrictions.
2. **PROVED · PW1–3.** For fixed payoffs a measurement is optimal exactly when its supporting residual forms remain positive on every finite Gram list. Enlarging the algebra can violate this condition. In the [rank-two fermionic experiment](../03-research/phase-045-positive-witness/FINAL-MEMO.md) two null-row tests identify the two off-block columns of the midpoint covariance. Each nonzero column yields a strict gain with two counters by changing the capture plane. If both vanish a common spectator slice recovers all tests. The finite-aperture [M4 proof](../04-papers/01-two-mode-discrimination/main.tex) excludes this reduction for the specified compact positive-band pair above the ideal sea. This uses the sign of the Fermi projector and the endpoint obstruction, not a periodic time postulate.
3. **PROVED · TVB1–3.** A measured coherence between the complementary outcomes of a projection lower-bounds the full score through a Gram inequality on the normalized Jordan parts. Two opposite-angle responses through one spectator yield a lower bound on recovery error. Conversely [PA1–2](../03-research/phase-040-publication-audit/RECOVERY.md) bound the two-input recovery error from above using a calibrated residual direction. Full quantum modes and a known spectator state are needed for that reconstruction. [CT1–3](../03-research/phase-050-charge-transfer/FINAL-MEMO.md) delimit what three modes see and exhibit failure of single-spectator exhaustion.
4. **PROVED · RS1 and ST1–2.** The marginal value of another question is the least price restoring positivity of every combined residual. The [finite-sector classification](../03-research/phase-047-sector-transition/FINAL-MEMO.md) distinguishes a finite price from a square-root response for an invertible primary contrast. [TL1–3](../03-research/phase-048-spectral-tail/FINAL-MEMO.md) refute unrestricted extrapolation even with a finite second energy moment. Every exponent strictly between zero and one occurs. These examples vary the encoded contrast, not the canonical commutator.

## Matched tests

**CONDITIONAL · AK5–6.** For a free electron on the line, the Gaussian width schedule in [the protocol](../03-research/phase-051-access-kernel/FINAL-MEMO.md) preserves the entire kinetic-energy law of every sign preparation. With the same two-mode readout budget, common RMS width ceiling and equal sign and task weights, the ideal balanced success changes from 85.3553% at zero chirp to 96.1940% at unit chirp. Within each arm, a strategy choosing one sharp marginal before disclosure reaches only 69.9471% or 84.0519%, respectively. Energy alone gives 50%. Spatial widths and encoded questions change between the chirps. The optimal reader is fixed before each arm, not switched after the question. Opposite chirps with relabeling predict equal optima. With 100,000 independent trials per main arm and independently guaranteed systematic error at most 0.005 per success rate, a discrepancy in the difference exceeding 0.020 rejects the calibrated prediction with false rejection probability below 0.027. No experimental data are claimed.

**CONDITIONAL · FW2.** For a separate fixed-input comparison, [FW1–2](../03-research/phase-044-finite-witness/FINAL-MEMO.md) hold the aperture, signals and capture fixed. The three-effect test beats every recorded projective-basis mixture on the specified box. The basis comparator leaves the third output idle. [RS4–6](../03-research/phase-046-residual-slope/FINAL-MEMO.md) give a second finite comparison with the same capture and different incident axes. Neither is a claim of optimality under arbitrary hardware redesign.

## Priority and publication

**DERIVED ·** The positive-partition representation uses standard Hilbert-space forms and operator closure. The support test has quantum decision-theory antecedents, including [Holevo's 1973 work](https://doi.org/10.1016/0047-259X%2873%2990028-6). The two-sign arc is independently obtainable from [Branciard's same-spectrum relation](https://arxiv.org/pdf/1312.1857) and [GNX1](../02-foundations/SIGN-LAW.md). The expectation disk has a [Clifford precedent](../03-research/phase-050-charge-transfer/bibliography/). [Ha, Kim and Kwon](https://doi.org/10.1007/s11128-022-03414-y) give a directly competing qubit optimization. The new research record does not establish first discovery of a universal principle. The scoped [Paper 01 priority decision](19-CLOSURE.md) is unchanged.

**OPEN ·** Independent priority of the finite-sector classification, tail construction and experimental specializations remains unresolved. The searches used the Google Storage archive and public primary comparisons linked by each phase. Index screens do not exclude equivalent results under other language. No new formal manuscript passes the standalone novelty and editorial gate yet. Do not submit or circulate. Next publication decision should compare ST1–2 specifically to perturbation theory for semidefinite programs and delayed discrimination. Keep phase 039 independent.

## Audit

Separate internal adversarial checks covered CG1, PW1/3, RS1–6, ST1–3, TL1–3, TVB1–3 and AK1–4. They are not external peer review. Challenges led to the exact near-tie segment, the four-mode counterexample and the energy-law control. The [corrected vacuum sign](../03-research/phase-042-conditional-gram/FINAL-MEMO.md) agrees with the independent PW3 calculation and existing manuscript. The phase 043, 044 and 051 embedded examples were additionally replayed in empty temporary directories using isolated Python with only the reviewed phase 003 dependency for 043. All three matched the stored stdout exactly. These are additional to the program verifier. Analytic proofs are not machine-checked.

On 26 December 2026 the full invocation `python3 -I -S -B -u 05-meta-and-planning/verify.py` exited zero with 179 identical clean replays. During the replay only Markdown records were added or updated. The complete non-replay verification was repeated on the final records, including 283 indexed directories, 780 Markdown files, 1,268 routes, 1,473 claim rows, and 1,219 SHA-256 receipts. This checks structure and computational consistency, not the novelty of the results.
