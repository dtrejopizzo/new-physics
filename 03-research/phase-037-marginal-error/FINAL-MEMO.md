# Decision · Nine messages suffice at the specified accuracy

CLOSED · 13 December 2026 · Program OPEN

## Record check

Reviewed the [original criterion and dated extensions](DESIGN.md), [search and failures](checks/SEARCH.md), [sources and priority limits](bibliography/), [inputs](../phase-032-three-packets/NINE.md), [exact comparison](../phase-036-early-request/FINAL-MEMO.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) and [claims](../../05-meta-and-planning/CLAIMS.md). The change from route 036-22 is a permitted output discrepancy. The .0005 raw calibration ball, order of decisions, fixed spin, matching reference, LF4 apparatus, three-packet mixed states, one trial, explicit rejection and .08 marginal contrast are unchanged.

## Answer

**CONDITIONAL XMQ1 · DERIVED.** Nine transmitted values, counting rejection, are necessary and sufficient at .0005 worst-state marginal TV error for the requested energy and incident Fourier time pair. The target on either axis is .08 of its incident ideal law plus .92 of the law for the maximally mixed packet state. The guarantee concerns each marginal on every state. It does not set a joint sharp distribution or a probability of guessing the sign in Paper 02.

| Requirement under the stated resources | Minimum messages | Decisive evidence |
|---|---:|---|
| Exact continuous energy and time, calibrated | 10 | [036](../phase-036-early-request/ET.md) and the [matching table](../phase-035-alphabet/ASSIGNMENT.md) |
| Exact energy and 204 bins of width T/12 plus one exterior value, calibrated | 9 | [XMC1–4](CERTIFICATE.md) and [XME1](EIGHT.md) |
| Both full laws within .0005 TV, calibrated or frozen | 9 | [XMC4–6](CERTIFICATE.md) and [XME1](EIGHT.md) |
| Positive momentum and position, exact, calibrated, request known in advance | 9 | [EX2](../phase-036-early-request/PX.md), using its own encoder |

Eight values would suffice for a three-bit word. The 16 energy bins and two unions of time bins of XME1 already force **more than .00439** error with eight messages, even allowing a freely chosen eight-effect single-trial reader without a side channel. Nine or ten require four fixed-width bits. The exact difference between the two pairs in 036 disappears at the stated tolerance when each may use its own table. No common nine-message solution follows.

For the calibrated continuous optimization of [EY1](../phase-036-early-request/STABILITY.md), [XML4](LOWER.md) and [XMC4](CERTIFICATE.md) give

$$
 10^{-38}\le d_9(\mathrm{ET},.08)<4.35\cdot10^{-7}.
$$

The interval is wide. Its upper endpoint is more than a thousand times below the decision scale. The finite partition proving the positive lower bound needs extreme resolution, including events in opposite remote tails. It is distinct from the 204-bin histogram, which incurs zero theoretical error when calibrated. The [refinement proof](ERROR.md) supplies converging finite bounds in principle. The exact optimum and the first resolution at which nine fails are unknown.

## Why the conclusion changed with the task

**PROVED XMA1–3.** A negative conditional density rules out exact sampling by an invertible minimal reader. Its integrated negative mass controls how expensive it is to turn the conditional law into a probability. Keeping whole bin probabilities when correcting this defect can be exact. The residual cost depends on how often the detector produces the corresponding labels. These facts are compatible with the trace obstruction of 036. A change in tolerated error can change the information requirement even with fixed observable algebra, preparations and interaction. No particle-structure hypothesis is needed.

**ARGUED XMS1–4.** Optimizing peak errors, treating direct rounding as harmless and relying on sampled extrema were insufficient. The reported bounds come from rational inverse checks, analytic enclosures, a fixed-point obstruction, and a finite rank witness. No search score was used as a guarantee.

## Physical interpretation and next decision

**CONDITIONAL XMT1–2.** The [implementation and comparison](TRIAL.md) give a finite-bit specification and two binary lookup tables. A comparison on 3.75 million independent incident launches could distinguish the two specified nine-message readers under the preparation and calibration assumptions. It would not validate the full TV bound. The 8.33 ps widths refer to the desired histogram. Hardware speed, clock control and injection remain the separate conditions of QN1–3 and LF4. No experiment, priority clearance, general uncertainty principle or evidence of electron constituents is claimed.

**CONDITIONAL XMT4.** The [exported full digital lookup](experiments/digital.txt) requires no calibration input. Its 16 energy outcomes and 205 time outcomes have TV error below .000234531 and .000281145 respectively even after the allowed raw drift. This rounded implementation is separate from exact real-arithmetic sampling.

**CONDITIONAL XMT5.** In [one directly observable control](TRIAL.md), the reported time falls in [50,150) ps with nominal probability .30315731 on the original packet and .37959533 on its delayed copy. Both have the same ideal energy law. Each prediction carries a drift and rounding allowance below .000249. This is a model comparison with no measured counts.

**OPEN.** Can the same nine-message table, fixed before learning which pair is requested, keep both energy–time and positive momentum–position within .0005 marginal TV at .08 contrast? This tests a single fixed reader in the regime where both separate counts agree. Keep calibration, counting and accuracy fixed. Either answer would distinguish the cost of a shared readout from the cost of either request alone.
