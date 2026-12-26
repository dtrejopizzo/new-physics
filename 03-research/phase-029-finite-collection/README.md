# Phase 029 · Readout at a finite deadline

## Question

Can a short interacting guide certify both orbital rejection and four-report reconstruction with finite observation time, including uncollected outputs and interface errors?

## Closing criterion

**Positive.** Give a controlled finite-time, finite-lead example with the specified 81-site interaction or a separately priced short alternative. Prove an orbital leakage coefficient and target false rejection low enough for a prospective finite test, include preparation and missed arrivals, and bound the inverse for both phase templates under declared interface and readout tolerances. State the error on the compressed effects, timings and controls. Separate the mathematical circuit from a hardware claim.

**Negative.** Prove a class-wide obstruction for the proposed resources and name the assumption or missing control needed to evade it. Distinguish unrestricted delays from the two promised families.

**Inconclusive.** Remain OPEN for uncontrolled time discretization, empirical convergence alone, postselected successes or a finite idealization without stated implementation assumptions.

## Starting point

[028](../phase-028-orbital-readout/FINAL-MEMO.md) gave only numerical support for a short guide with asymptotic outputs. Routes 028-28, 028-31 and 028-34 call for a certified short length and finite time. This addresses U, C and D in the [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md).

## Status

CLOSED

**Outcome** A clocked 81-site contact passes both tests in the finite model, and free site groups already recover both orbital codes.

Opened on 12 December 2026. Closed on 13 December 2026 under the finite circuit and error assumptions.

## Reading order

1. [Design](DESIGN.md) and [literature](bibliography/) set the question and controls.
2. [Capture](CAPTURE.md) and [propagation](ERROR.md) give NC2 and NE4, the incident guarantee and conditional finite threshold.
3. [Phase readout](INTERFACE.md) adds the finite phase template. [Free controls](PASSIVE.md) test the interaction claim.
4. [Decision](DECISION.md) gives the inverse, margins, counterexamples and calibration limits. See [programs](checks/) and [receipts](experiments/).
5. [Final memo](FINAL-MEMO.md) states the answer and next dependency.
