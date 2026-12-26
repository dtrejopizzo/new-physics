# Phase 005 — Finite detector response

## Question

How fast must a calibrated passive two-level receiver respond to beat optimal retention and to preserve half the ideal gain for the fixed electron pair?

## Closing criterion

Give a controlled continuum comparison for the two derivative budgets, including the meaning of strict crossing. Derive necessary and sufficient response bounds in a specified causal model or prove a scoped obstruction and supply explicit conditional bounds. A positive decision requires realizable gates and calibrated control costs. A negative decision requires ruling out the proposed response class at the declared resources. Give quantitative consequences for a 100 ps window, including a matched control and error budget. An optimizer on one finite basis, a plotted waveform or an inverse energy scale alone leaves the question open.

## Starting point

12 December 2026. The [active goal](../../05-meta-and-planning/05-GOAL.md) supplies the finite-speed trigger in [004-9](../../05-meta-and-planning/ROUTES-INDEX.md). [Paper 02](../../04-papers/02-optimal-capture-modes/main.pdf) resolves the full aperture, with no electronics response constraint. Fixing a coupling, command budget and response before analysis tests whether that advantage survives.

## Status

CLOSED

**Outcome** The calibrated single-pole model admits finite gain with convergent threshold bounds and no universal response speed.

**PROVED DR7.** The strict threshold is an infimum and the weak threshold is achieved. **NUMERICAL DR11a and DR10b.** See the [final brackets](FINAL-MEMO.md). **NO-GO DR14.** The unpriced invariant fails with a fixed clock.

## Reading order

Read the [design](DESIGN.md), [background](bibliography/), [checks](checks/) and [outputs](experiments/). The initial asymmetric benchmarks come from [phase 004](../phase-004-global-modes/FINAL-MEMO.md).

1. [Causal inverse and control costs](CAPTURE.md) and [boundary and reality tests](ENDPOINT.md).
2. [Threshold theorems and convergent bounds](THRESHOLDS.md).
3. [Sine pulse search](PULSES.md), [independent quadrature](INDEPENDENT.md) and [two-sided pricing](PRICE.md).

4. [Global derivative dual and numerical floors](CONVERSE.md), [electronics test and invariant counterexample](ELECTRONIC-TEST.md).
