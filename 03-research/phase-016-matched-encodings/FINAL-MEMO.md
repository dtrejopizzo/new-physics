# Matched information, different detector costs

**CLOSED** · 12 December 2026 · [Question](README.md) · [Design and revisions](DESIGN.md)

## Answer

**PROVED MO1–MO2, MT1–MT3.** Yes. Two electron codes can give exactly the same separate modular position and momentum statistics for every logical input and the same compressed kinetic form. Their classical Fisher matrices at the mixed input, one-copy minimax squared Bloch risks and optimal single-copy identification probabilities for **every** equiprobable pair also agree at any common report mass. Yet a single fixed three-level receiver can have different feasible yields and different minimum source-off probabilities for their complete joint laws.

The distinction is operational. With equal priors the optimal decision sees the average absolute projection of the measurement direction. Opposite directions contribute equally. With an unequal prior the likelihood threshold moves away from the centre. The probability mass beyond it, weighted by distance from the threshold, can change. [Two such tests](SIGNATURE.md) recover the entire minimum-cost curve for the specified mean-zero, y-reflected laws. The axes and priors are fixed by the detector calibration. The statement concerns pricing. Recovering the entire measurement from two numbers is a different question.

**NO-GO MT4.** Matching any prescribed finite number of derivatives of the central Fisher matrix cannot determine this price, even with the other summaries fixed. The witnesses can depend on that order. **PROVED MT3.** A two-dimensional family of price curves survives these matches at common kinetic form. One additional continuous real summary cannot distinguish them all.

## Two independent constructions

**PROVED MC1.** The [finite-cell example](ORBITALS.md) uses a uniform direction law and a degree-seven angular perturbation. Their [optimal costs cross](CROSSING.md) exactly once at positive demand. The momentum marginal carries coherence in both codes. The control uses two cells and the modified code four in the common five-cell window.

**NUMERICAL MC2–MC3.** At 44% reporting per incident electron the modified code costs about 135 extra reports per million source-off trials. At 55% it costs about 1.39 fewer. The switch occurs at approximately 50.770063% reporting. Their respective maxima are 60.202067% and 60.207705% for control and modified code. The late difference is small. [Interactive curves and zoom](experiments/crossing.html) · [Enclosures](experiments/matched.txt) · [Separate quadrature](experiments/azimuth.txt).

**PROVED MS1–MS3, MS6.** The [sector example](SECTORS.md) makes both marginals completely blind and matches the whole position second-moment matrix as well as kinetic energy. It uses infinite spatial tails with finite second moment. For any prescribed finite moment order the higher-harmonic family retains a strict separation with an explicit inverse-cube scale in the harmonic index.

**NUMERICAL MS4.** At 44% incident reporting and visibility 0.133 the two sector laws require source-off probabilities 0.4092076540 and 0.4079748137. In this example the more expensive code puts *fewer* mixed-input reports inside the active cap. What matters is the weighted contrast there. The off probability refers to a control without the extra electron. It is neither error rate nor an estimate of contamination among on-source reports.

## Falsification and limits

**PROVED MD1.** Grouping the sector labels into the calibrated cap, the other successes and failure preserves the exact optimum at the selected rate. **NUMERICAL MD2.** [Twenty-bit settings](DIGITAL.md) approximate both event probabilities within $2^{-21}$. **CONDITIONAL MD3, MS5.** The same-word electronic comparison and a common spatial mask provide distinct tests given independently validated preparation, response and sampling budgets. No laboratory trial was run.

All comparisons fix the BR2 temporal register, its ideal sea, drive, word veto and calibration. The two spatial isometries are independent realizations of the target qubit laws. Simulation of these logical probabilities does not demonstrate a spatial-to-temporal converter, equal preparation complexity, joint sharp canonical values, a universal uncertainty relation or a new detector. The two existing articles are unchanged.

## Record check

Reviewed the [ledger](../../05-meta-and-planning/CLAIMS.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) and [priority review](bibliography/PRIORITY.md). Routes 016-1 through 016-5 cover the precedent, rotation trap, construction and loose energy bound. Routes 016-6 through 016-9 resolve the summaries, operational tests and local dimension. Routes 016-10 through 016-16 cover the crossover, sectors, corrected cap sign and independent checks. Routes 016-17 through 016-20 give the spatial mask, higher harmonics and electronic trial. **CITED MP0.** Finite common-marginal examples and statistical ingredients have precedents. **PROVED MP1.** Their simple two-label reformulation already defeats the unrestricted abstract claim. Priority of the physical combination remains open.

## Next dependency

**OPEN.** At the same finite receiver, do the total effect and two calibrated binary tests still predict feasibility and minimum background for both energy–time and modular position–momentum records when reflection symmetry is removed? [Plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md) · [Ongoing objective](../../05-meta-and-planning/05-GOAL.md).
