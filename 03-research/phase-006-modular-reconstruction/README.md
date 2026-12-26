# Phase 006 — Modular position and momentum

## Question

How stably can one compatible modular position–momentum setting reconstruct an adjacent-cell electron qubit with two position pixels and three phase bins per pixel?

## Closing criterion

A positive answer needs an explicit normalizable code, a one-setting compatible parent, an achievable reconstruction map, a full-class upper bound on the prescribed stability and a discriminating reference or alias test. A negative answer requires an indistinguishable pair for all settings of the class. A rank test without stability, an unpriced choice of measurement or a singular lattice state leaves the question open.

## Starting point

12 December 2026. [DR14](../phase-005-detector-response/ELECTRONIC-TEST.md) exposed the price of ignoring the clock. Test a different task under [the active goal](../../05-meta-and-planning/05-GOAL.md). Prediction before evaluation — the compressed measurement effects with the reference included determine the least visible signal direction. Compatibility alone will not decide it.

## Status

CLOSED

**Outcome** One compatible six-record setting attains a sharp stability limit on a finite-energy two-orbital code, and a quarter-period offset erases all information.

See [decision and scope](FINAL-MEMO.md). **PROVED Z2.** The Fisher bound is attained. **PROVED Z4.** The same receiver loses all contrast under a calibrated reference displacement.

## Reading order

Start with [design](DESIGN.md), [prior art](bibliography/), [checks](checks/) and [outputs](experiments/).

1. [Compression, optimality and inversion](RECONSTRUCTION.md).
2. [Shared contrast, scalar counterexample, electronic test and numerical check](TRANSFER-TEST.md).
