# Phase 002 — Excess occupation contrast

## Question

Can one common above-edge electron give a nonvanishing difference between the two phase-001 occupation increments after equilibrium subtraction?

The class, limit and control are fixed in the [design](DESIGN.md). A common input means identical preparations in the two settings. No single particle is used twice.

## Closing criterion

- Positive if the supremum over the fixed continuous frequency band has strictly positive liminf along all even N, with an explicit family of input states, background subtraction and a control for off-diagonal coherence.
- Negative if that liminf is zero, with a proof and the surviving scope spelled out. Distinguish subsequential failure from uniform decay.
- Leave OPEN for finite examples, unspecified preparation bandwidth, unmatched inputs, or unresolved subtraction. A positive result alone does not meet the [research milestone](../../05-meta-and-planning/03-GOAL.md).

## Starting point

Decision on 2026-12-12. Open this phase to resolve [E2b](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md#order-of-work). The [phase 001 result](../phase-001-fermi-leakage/FINAL-MEMO.md) concerns equilibrium counts. The excess signal requires a state above the edge. Its contrast could disappear, survive through simple time selection, or require a different explanation.

## Status

CLOSED

Opened on 2026-12-12 with status OPEN. Closed on the same date.

**Outcome** The ideal excess contrast can approach one, but timing selectivity alone reproduces that limit.

## Results

**PROVED E2–E3** for squared overlaps. The supremum tends to one and the dephased control is bounded by 1/N. **NO-GO E4.** This contrast cannot eliminate a time-only rival. **NUMERICAL E5.** The finite comparisons passed. The occupation model in E1 is conditional on ideal readout.

## Reading order

[Design](DESIGN.md), [background](bibliography/), [proof and controls](EXCESS-CONTRAST.md), [checks](checks/), [experiments](experiments/), [final memo](FINAL-MEMO.md). No manuscript.
