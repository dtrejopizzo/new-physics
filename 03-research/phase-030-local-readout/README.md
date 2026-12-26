# Phase 030 · Local control and orbital verification

## Question

How much local coherent control after free flight is necessary to certify orbital leakage at the finite deadline without an interaction between electrons?

## Closing criterion

**Positive.** Give an independently checkable necessary depth for the whole declared class and a constructive sufficient depth with rigorous margins on the incident continuum. Bound the depth gap explicitly. Seek matching order via an independent scalable test or an exact extremal characterization, distinguish depth from gate count, and state times, additional control assumptions, counterexamples and held-out predictions.

**Negative.** A proof ruling out every reader in the declared deadline and topology, including randomized settings and all permitted count processing, with an explicit way to change the resources.

**Inconclusive.** Remain OPEN for only a search over a few detectors, a code-only sensitivity estimate, uncontrolled errors, or a missed-trial renormalization. A bracket does not identify an exact integer optimum.

## Starting point

[029](../phase-029-finite-collection/FINAL-MEMO.md) leaves a gap between unmodified counting and 687 coherent gates. The [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md) calls for local depth bounds. This phase imposes a finite geometry on the additional operations and reopens 029-17 and 029-18. It addresses U, C and D. The extra controls must preserve the reset boundary in the [three-message test](../phase-027-memory-witness/CUT.md).

## Status

CLOSED

**Outcome** The tight incident test needs 18 to 26 local layers, and the same four reports recover each known code but can confuse the two when the label is withheld.

Opened and closed on 13 December 2026. The exact all-circuit integer minimum remains unresolved.

## Reading order

1. [Design and extension](DESIGN.md), [literature](bibliography/) and [apparatus](MODEL.md).
2. [Scalable examples](SEPARATION.md) give the exact separated-site threshold. [Physical lower bounds](NECESSITY.md) cover the prescribed tilted signals.
3. [Randomized local reflections](FILTER.md) give a sufficient 26-layer verifier. [Four reports](REPORTS.md) give both code inverses and the withheld-label obstruction. [Explore the coincident laws](../../05-meta-and-planning/15-AMBIGUITY.html).
4. Review [programs](checks/), [receipts](experiments/) and the [decision](FINAL-MEMO.md) before continuing.
