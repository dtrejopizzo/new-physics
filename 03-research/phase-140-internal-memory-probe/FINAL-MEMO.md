# CLOSED · Internal calibration with a conditional state

## Record check

[Memory experiment](../phase-137-sequential-disk/FINAL-MEMO.md), [finite bound](../phase-138-finite-memory-gap/FINAL-MEMO.md), [earlier calibration](../phase-139-priced-memory-standard/FINAL-MEMO.md), [sources](bibliography/), [check](checks/). Route 139-2 reopens through changed encoding. Priority OPEN.

## IMP1 · PROVED · Probe availability and response

Use the FMG experiment with stationary qubit dephasing that preserves populations and multiplies the upper coherence by complex γ with |γ|≤1. On the first 5000 pairs flag the first charge and logical sector. On charge two, projectively measure logical X and retain the postmeasurement qubit. For either sign s the conditional state is its pure X eigenstate, independent of the unknown disk and uncorrelated with the rest conditional on the label and outcome, by rank one. Send it through exactly the data storage interval and multiply the final X outcome by s. Its mean is Re γ, with no externally prepared logical input. This needs a repeatable first measurement, not merely a destructive sign detector.

Charge two has probability at least 0.96 by the no-flip bound of RDI2. By Hoeffding the probability of fewer than 4500 probes is at most exp(−36). Return zero on that event. Otherwise use the first 4500. Conditional on eligibility their products are independent signs of the stipulated mean because the storage channel acts independently of the flag and history. Both source slots of every pilot pair are charged.

## IMP2 · CONDITIONAL · Uniform risk under a real-part promise

On each of the remaining 45000 pairs independently toss a fair coin to conjugate the storage channel by X before and after storage or leave it alone. The conjugated channel multiplies the coherence by conj(γ), so forgetting the coin gives real g=Re γ. Suppose g≥0.95. Clip the pilot mean to [0.95,1] to obtain G. Use the FMG sign and charge procedure, with V the six-scaled vector of means and B the clipped transmission estimate. Conditional on probe success, V−gD²h and (g−G)D²h are orthogonal in expectation, giving combined root mean square at most

    √(24/45000+(1−0.95²)/4500) < 0.0236.

As in PMS2 the remaining term G(D²−B²)h has root mean square below 0.0027. Project V/(GB²) onto the unit disk. Total squared risk is below (0.0263/(0.95·0.99⁴))²+2^(−36)<0.00084. This beats the FMG1 lower bound without extra preparations. It assumes exact logical operations and probe transferability. A purely imaginary multiplier is erased by this encoding, so a modulus promise alone needs another step.
