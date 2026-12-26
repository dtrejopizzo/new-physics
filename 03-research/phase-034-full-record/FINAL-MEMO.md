# Decision · Phase 034 CLOSED

13 December 2026. Program OPEN.

## Record check

Checked the [question](README.md), [design and post-inspection extension](DESIGN.md), [033 decision](../phase-033-single-shot/FINAL-MEMO.md), [brief](../../01-context/RESEARCH-BRIEF.md), [routes 034-1 through 034-26](../../05-meta-and-planning/ROUTES-INDEX.md), [claims](../../05-meta-and-planning/CLAIMS.md), [comparison precedents](bibliography/PRIORITY.md), [channel precedents](bibliography/CHANNEL.md), [scripts](checks/) and [receipts](experiments/). No independent priority decision or experimental counts.

## Answer

**PROVED ROA1–3.** On the three-packet signal span, the sharp value is attained. [Convex order](ORDER.md) with the actual report masses is necessary and sufficient. Finite linear programs converge from both sides for each continuous pair, including the Fourier tails. At visibility λ, each marginal has law λ times its ideal input law plus (1−λ) times its law on the maximally mixed state of the span. Contrasts between any two incident states scale by λ. This defines neither a success probability nor an underlying pair of sharp values.

| Nominal single-shot visibility | Energy and incident Fourier profile | Positive momentum and position |
|---|---:|---:|
| **NUMERICAL SVC1** Specified nine reports | .04229429–.04229434 | .04235222–.04235227 |
| **NUMERICAL RCH3** Full record with one response state per report for all POVMs | .08741578–.08741630 | .08741578–.08741630 |
| **NUMERICAL RPA3, RU2** Full record, arbitrary conditional sampling | .08761578–.228871 | .08761578–.228871 |
| **PROVED SF1**, **NUMERICAL SF2a** Free choice of joint measurement | .640388–.688904 | .640388–.692244 |

**NUMERICAL RPA3, RU2.** [The sampler](PAIR.md) and [spectral test](UPPER.md) separate three resources. At fixed quantum controls, preserving all 8625 bright cells and the common rejection more than doubles the previous nominal contrast. Even the full record is strictly below the [free measurement](../phase-033-single-shot/FREE.md) guarantee. The two intervals with identical endpoints use common witnesses. Equality of the two optimal values remains open.

**PROVED RPA1–2.** A row adjustment antisymmetric in two target directions preserves normalization and permits higher contrast when a uniform matrix condition holds. **NUMERICAL RPA3.** For this receiver, allowing dependence on the requested POVM beats every [single state per label](CHANNEL.md) required to answer *all* measurements by at least .00019948 in visibility. This secondary comparison imposes a stronger benchmark than answering just two prescribed POVMs with arbitrary postprocessing. A [qualitative separation](bibliography/CHANNEL.md) was already known for a continuous parent.

**NUMERICAL RPA4.** A [direct supplementary test](checks/README.md#supplementary-comparison-of-one-shared-effect) uses two measurements sharing one projector. The conditional responses can differ by more than .0036 even though their integrated affine coefficients agree within 1e-12.

**CONDITIONAL RCH4, RU3.** For a known fixed linear reader within .0005 total variation on every raw input law, recalibration gives .0837 to .230561 as valid outer endpoints of the optimum interval. Error only on the old nine probabilities is insufficient. No claim that the small secondary gap survives this perturbation.

## Independent discrimination and limits

**NUMERICAL RTE1.** The [trial](TRIAL.md) tests .08 with two 20-bit draws per incident signal, one reference and the same LF4 controls. Its intermediate record needs 14 fixed-width bits against four for the previous grouping. There is no postselection. **CONDITIONAL RTE3.** The two conjugate scores are below −.108 against a grouped floor above −.013 under the stated assumptions. The common −.06 cutoff has family error below .0000022 with 500000 launches per probe per pair. The test excludes the specified grouping at this performance, subject to the controls. It cannot certify the full continuum or the smaller secondary gain.

**NO-GO ROA4.** An erasure control preserves direction containment while destroying the usable contrast. The unshifted tensor test failed, and reduced searches understated the full decision cost. See [the attempts](../../05-meta-and-planning/ROUTES-INDEX.md). **OPEN.** Sharp numerical optima, implementation, priority and a broader law remain unresolved. All gains here occur with fixed spin and the same orbital states. They require no additional electron degree of freedom and provide no evidence of constituents.

## Next dependency

**OPEN.** What is the smallest output alphabet that preserves .08 single-shot visibility for both pairs with the same coherent controls, separate rejection and calibrated raw error allowance? The previous comparison changes access to classical data alone. Optimize a common compression over the full raw alphabet and test the best candidate against all admissible smaller encoders. Separate decoder calibration from encoder choice and charge any shared side information.
