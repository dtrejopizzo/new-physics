# Phase 037 · Cost of tolerating a small marginal error

## Question

With nine messages and .08 contrast, how large is the unavoidable worst-case error in the energy or time marginal, and can a finite set of detector bins certify it?

## Closing criterion

At the fixed .08 visibility and independently fixed raw calibration uncertainty of .0005, decide whether a uniform .0005 **output** error is attainable. Give an achievable upper bound and an explicit positive lower bound on a finite partition under the same quantifiers, with physical scales and a comparison on the specified interface. A positive answer requires normalized nonnegative samplers at or below the threshold on both full axes. A negative answer requires a lower bound strictly above threshold against all encoders, including stochastic and singular ones. A bracket crossing the threshold, a pointwise negative inverse or a nominal-only simulation leaves this question OPEN. Record the remaining precision on the optimum separately.

## Starting point

13 December 2026. [Phase 036](../phase-036-early-request/FINAL-MEMO.md) proves a strict unquantified gap. Reopen routes 036-17 and 036-20 through 036-22 under an approximate loss in place of exact simulation. A decision changes whether a tenth message is needed at a stated output accuracy.

## Status

CLOSED

**Outcome** At .08 contrast nine messages are minimal for .0005 marginal error, with an exact calibrated 204-bin time histogram plus exterior and a continuous error below 0.000000435.

**CONDITIONAL XMQ1.** At eight reports the lower bound is .00439. The calibrated nine-report optimum lies between 10⁻³⁸ and 4.35 × 10⁻⁷, and the frozen reader reaches .000494 or better. Exact continuous sampling still requires ten.

## Reading order

Read the [design](DESIGN.md), [source comparisons](bibliography/), [checks](checks/) and [outputs](experiments/) in that order. The physical inputs come from the preceding three-packet study.

1. [Accuracy lemmas](ERROR.md) give the general inequalities and a convergent refinement.
2. [Nine reports](CERTIFICATE.md) achieve small uniform error and an exact time histogram.
3. [Eight reports](EIGHT.md) already fail on a finite partition.
4. [Finite positive lower bound](LOWER.md) extends the [036 exclusion](../phase-036-early-request/ET.md) to an explicit nonzero tolerance.
5. [Electronic comparison](TRIAL.md) separates specific readers.
6. [Final memo](FINAL-MEMO.md) contrasts the continuous and finite tasks.
