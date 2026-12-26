# When knowing the requested pair saves one message

CLOSED · 13 December 2026 · Program OPEN

## Record check

Rechecked the [design and later control](DESIGN.md), [sources](bibliography/PRIORITY.md), [search log](checks/SEARCH.md), [context](../../01-context/), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [prior comparison](../phase-035-alphabet/FINAL-MEMO.md), [full-record comparison](../phase-034-full-record/FINAL-MEMO.md) and [state family](../phase-032-three-packets/MARGINALS.md). Route 035-35 permits disclosing the request first. Keep the calibrated raw apparatus and the code fixed. The early table can depend only on which pair is requested. Its entries cannot adapt to the realized drift.

## Answer

**CONDITIONAL EQR1 · DERIVED.** On the full three-packet state space with LF4, one incident trial, fixed spin, the matching reference, a dedicated rejection symbol and the specified linear calibrations, the minimum numbers of transmitted messages are as follows. These counts apply throughout $[.08,1/12.46]$.

| Request available when choosing the table | Minimum including rejection | Reason |
|---|---:|---|
| Energy and incident Fourier time | 10 | [ER1–4](ET.md) exclude nine and [ALT6](../phase-035-alphabet/ASSIGNMENT.md) supplies ten |
| Positive momentum and position | 9 | [QM2](../phase-032-three-packets/MARGINALS.md) requires nine and [EX1–2](PX.md) supply nine |
| One table, request arrives later | 10 | [ALR5](../phase-035-alphabet/FINAL-MEMO.md), already through $1/12$ |

The two separate minima answer the closing question negatively. The harder request alone fixes the worst-case count. Disclosing the easier one early saves one symbol. Both sizes still require four fixed-width bits. No corresponding reduction in circuit speed, table memory or channel capacity has been derived.

The calibration set allows up to .0005 total variation from the nominal raw law on every input. The decoder knows the actual linear measurement. The per-trial rule draws two numbers from normalized, nonnegative conditional laws, even on rejection. Each axis must reproduce $\lambda A_a(\rho)+(1-\lambda)A_a(I/3)$ for every input. At .08 the difference between two input distributions on that axis is multiplied by .08. No particular joint correlation is promised. Estimating a state from many trials, guessing the covariance sign in Paper 02 and recovering sharp values on a trial are separate tasks.

## What decides the count

**PROVED EY1.** The positive spectral axis can be relabeled from energy to momentum. The conjugate effects change with it in a way that changes the task. Neither dimension nor the ability to reconstruct from unlimited repetitions determines the required alphabet. The [invariance check](STABILITY.md) rules out an equivalence preserving the stated costs, given the two certificates. Spin, preparations and microscopic coupling are identical. This comparison provides no evidence for hidden constituents. See also [the indistinguishability argument](../../02-foundations/INTERNAL-RECORDS.md).

**NUMERICAL ER4.** The [energy–time receipt](experiments/et.txt) verifies the integer bounds for 1260 cuts on energy and time alone. Even a stochastic nine-message encoder with recalibrated decoders would require a normalized trace of one while the price bound at zero randomization is below .9999050446. The loss in the upper bound from randomization exceeds its possible benefit in the lower bound by [ER2–3](ET.md).

**NUMERICAL EX1.** The [other receipt](experiments/px.txt) verifies a deterministic eight-way grouping of the 8625 accepted outcomes, the ninth rejection label and positivity on the complete PX domain including tails. **CONDITIONAL EX2.** The recalibrated cost stays below 12.46. Additional mixed-state sampling reduces the visibility to any smaller target.

## Failed alternatives and controls

**ARGUED ES1–3.** [Sampled optimizers](checks/SEARCH.md), direct rounding, scalar prices and sparse clipping did not establish both counts. Only the frozen certificates are used. **NO-GO EX3.** One dual of the PX table gives a negative temporal density near $2\pi t/T=-69/8$ already for nominal readout. This example alone would exclude just that table.

**CONDITIONAL EX4.** For the [specified position event](PX.md), fifteen probes with 500000 independent launches each could distinguish the old and proposed nine-message groupings at the preselected score threshold of −.06. The conditional bound on either decision error combined is below .0000011. This is a comparison of specified readers at the same incident budget. It cannot exclude every conceivable reader. No laboratory data have been taken.

## Scope and next dependency

**PROVED EY2–3.** Given the preceding exclusion, the [best uniform marginal error](STABILITY.md) for nine ET messages is strictly positive even after optimizing the encoder. Some finite partition retains a positive separation. The proof gives a uniform approximation estimate with explicit tail and bin errors. The numerical trace gap has no direct interpretation as a probability error. Nothing here decides the best drift-free alphabet, the optimal visibility, priority, the feasibility of the calibrated family in a particular device or a universal uncertainty law.

**OPEN.** With nine messages and .08 contrast, how large is the unavoidable worst-case error in the energy or time marginal, and can a finite set of detector bins certify it? Hold the raw calibration radius fixed. Compare the output error to .0005 as a separate benchmark, and give explicit events, a physical resolution and a trial budget if the lower bound permits. A sampler with a smaller error would limit the practical significance of exact separation.
