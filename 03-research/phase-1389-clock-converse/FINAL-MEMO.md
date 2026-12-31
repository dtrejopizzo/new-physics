# CLOSED · Diffusion versus unsampled stretches
## Record check
[Coverage](bibliography/). DERIVED. Post-design extension from deterministic to history-dependent timing. Use [CU1388](../phase-1388-clock-unwrapping/FINAL-MEMO.md) with the same transfer, independent hazard 1/n and immediate transverse signs. The register has D consecutive momentum levels. Permit arbitrary initial state, diagonal momentum phases controlled by the transferred Z label, and adaptive timing based on all prior classical data including signs and independent randomness. Readouts are the paired probes of CU1388 with a band test after each pair, abort on overflow. No recentering or other momentum changes. Allow any measurement of the outgoing pair with the same unconditioned channel. Only this clock persists quantum mechanically. On abort no more signal data are acquired. At an early cut allow arbitrary final clock decoding. The objective is both expected deficits O(√n), equivalent to the prior fractional target. This proof only needs the Z direction.

## DC1389A · PROVED · Expected reading budget
Follow the schedule without a cut through h=floor(n/2) slots, stopping on abort. Number the band 0,...,D−1 and center J at (D−1)/2. Coupling and sign readout preserve expected J² when averaged, since the spin interaction is diagonal in momentum. Conditional on every history, a completed pair increases expected J² by 1/2 before band testing: the nonselective channel shifts by −1,0,1 with probabilities 1/4,1/2,1/4. Keep the outside second moment on a frozen failure branch for bookkeeping. Projection into inside and outside does not change this moment on average and the outside is at most one step beyond the band. Therefore the number N of pairs attempted obeys

E N ≤ (D+1)²/2.

Indeed stop also at any finite pair cap and telescope conditional increments, then use monotone convergence. This does not assume a classical path for selective momentum states. The calculation is at the null and includes schedules changing after the measured signs.

## DC1389B · PROVED · A gap requires quantum dimension
Let r=4(D+1)². If r>h/2 then D=Ω(√n) already. Otherwise take r disjoint deterministic blocks of length b=floor(h/r) in the first h slots, assigning readings to their slot after its sign. One block has probability at most 1/8 of any pair attempt by A. Fix it. Select an early stop t≥h with Z deficit ≤12C√n when expected deficit ≤C√n, using probabilities ≥1/(4n) for t<n. The selected block still has probability at least 7/8 of no attempt because the cut is independent and announced only after processing.

Work with the original independent fair Z labels at the null. Reveal every label outside this block to the decoder. On the event of no attempt in the block, the history through its end, including this event, is independent of the block labels conditional on the outside labels. Indeed the corrected transfer maps each Z eigenstate to a diagonal mixture. Each X sign is a fresh fair bit conditional even on the diagonal string and previous clock state, since the controlled phase leaves that eigenstate unchanged. Until the first attempt the schedule depends only on these bits and past data. On an earlier abort use dummy bits. This argument uses no conditioning on later outcomes.

Given outside labels and this history the only remaining dependence of the future data on block labels passes through a D-dimensional state at the block end. Even with later feedback the final estimator thus induces a POVM there. The block sum has a fair binomial law. For any estimate of the total and radius a, conditional success on the no-attempt event is at most

D (floor(a)+1) √(2/b),

by [SP1387B](../phase-1387-streaming-pointer/FINAL-MEMO.md): bound each density by identity, integrate POVM trace, and shift the interval by the known outside sum. Take the posterior mean based on the original data, ignoring the genie. Its mean square error equals the Z deficit, so with a=√(48C+1) n^(1/4) its success is at least 3/4 before conditioning. Thus 3/4 ≤ 1/8 + D(a+1)√(2/b). Since b≥h/(2r), this forces D²=Ω_C(n^(1/4)).

## DC1389C · PROVED · Leading coefficient and its boundary
Combining with the deterministic CU1388 construction, the minimum persistent protected qubits in this family equal

(log₂ n)/8 + O(log log n).

The lower side loses only a constant. Arbitrary changes of timing, even adaptive ones, cannot improve this coefficient. This is a restricted instrument theorem. For instance a channel that replaces the clock by its center after each pair can attempt arbitrarily many pairs in a three-level band starting at center, with no overflow. That channel invalidates A and erases phase memory. It gives no performance counterexample. Next test whether recentering can preserve the required score while violating the diffusion budget. This result leaves the unrestricted memory cost and all four project gates open.
