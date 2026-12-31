# CLOSED · A paid logical standard

## Record check

[FMG1–3](../phase-138-finite-memory-gap/FINAL-MEMO.md), [sources](bibliography/), [arithmetic](checks/). Route 138-1 reopens with unknown real coherence. Priority OPEN.

## PMS1 · NO-GO · Direct records cannot determine the loss

Use the unrotated SQM3 logical encoding, ideal flags, no other pilot or alternative settings before the dephasing channel, and only cross inputs. With fixed transmission the output state depends on g and h through gh alone, since unmatched sectors are diagonal. The points (g,h)=(0.95,1) and (1,0.95) agree on every such record even for collective final measurements. Averaging squared errors gives worst risk at least 0.05²/4. This limits consistency for that restricted experiment. It does not exclude other encodings.

## PMS2 · CONDITIONAL · Joint budget with transmission calibration

Assume the same unknown real multiplier g∈[0.95,1] independently on every storage interval, exact logical X eigenstate preparation and X readout, and the FMG input and gate assumptions. Interleave 5000 pilot intervals and 45000 data intervals by a fixed schedule. Charge each pilot a full pair slot including preparation and delay, leaving the second input unused. This totals 90000 source preparations and 5000 independent logical preparations within 100000 slots. A logical standard need not have the same production cost as an electron pair. This ledger counts slots, not joules.

Initialize each pilot at +X and read X after identical storage. Clip the mean sign to [0.95,1] giving G with mean squared error ≤(1−0.95²)/5000. On data pairs use FMG3 with 22500 shots per quadrature and scale each sign mean by six alone, obtaining V with mean gD²h and total variance ≤24/45000. Recompute the charge estimate B on 22500 data groups. By FMG2 the root mean squared error of B² is below 0.0027.

Project V/(G B²) onto the unit disk. In V−G B²h split off the charge term G(D²−B²)h. The remaining centered data fluctuation and pilot error are orthogonal in expectation by independence even with clipping bias. Their combined root mean square is at most

    √(24/45000 + (1−0.95²)/5000) < 0.0236.

Hence the squared risk is below ((0.0236+0.0027)/(0.95·0.99⁴))² < 0.00084. FMG1 gives over 0.00087 even granting the separable receiver all 50000 data pairs, perfect channel knowledge and independent local standards. A standard that supplies entanglement across inputs is outside that benchmark.

## Boundary

A controller that treats pilot and data differently can preserve all pilot results in PMS1 while changing the data coherence. The uniform gap relies on exchangeable calibration in the stated independent model. Next test whether redundant readout settings on the unknown input can replace trusted pilot preparation and tolerate an unknown complex multiplier.
