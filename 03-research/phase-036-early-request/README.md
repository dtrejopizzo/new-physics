# Phase 036 · Disclosing the requested pair before compression

## Question

If the requested pair is known before compression, do nine messages suffice for each pair separately at .08 with the same calibration guarantee?

## Closing criterion

Determine the ordered pair of minimum alphabet sizes including rejection for energy and Fourier time (ET) and for positive momentum and position (PX). Close positively for both nines with two certified, possibly different encoders. Close negatively for the joint assertion if at least one pair requires ten, reporting which. In either case settle both counts before closing this phase. Require positive normalized one-trial samplers, full-line bounds, robustness and an experimental comparison. A gap, a local search or an obstruction involving unrequested directions leaves the affected count open.

## Starting point

13 December 2026. In [035](../phase-035-alphabet/FINAL-MEMO.md) a single encoder serving both requests requires ten messages and works up to 1/12. [QM2](../phase-032-three-packets/MARGINALS.md) forces at least nine separately. Reopen 035-35 by moving the pair announcement across the classical compression step. This isolates a possible information cost at fixed coherent resources.

## Status

CLOSED

**Outcome** With the pair specified in advance, energy and Fourier time need ten messages, positive momentum and position nine, including rejection at .08 contrast under the calibrated model.

**CONDITIONAL EQR1.** Both minima hold from .08 through 1/12.46 for a fixed encoder per request and known .0005 raw calibration uncertainty. **PROVED EY2–3.** Given the certificates, the nine-message ET approximation error is strictly positive even for some finite partition. Its practical size remains OPEN.

## Reading order

Start with the [design](DESIGN.md) and [prior work](bibliography/). Use the [checks](checks/) and [experiments](experiments/) for calculation details. The inputs are the original LF4 model and three packets of phases 030–035.

1. [Energy and time](ET.md) develops the individual obstruction.
2. [Position and positive momentum](PX.md) supplies the nine-message reader and a controlled comparison.
3. [Stability](STABILITY.md) checks the effect of relabeling, approximation and finite resolution.
4. [Final decision](FINAL-MEMO.md) compares both counts with [035](../phase-035-alphabet/FINAL-MEMO.md) and states the next test.
