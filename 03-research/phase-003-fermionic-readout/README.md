# Phase 003 — Two fermionic readouts

## Question

Can two compatible occupation readouts strictly outperform every measurement on the two signal modes for finite-window electron pairs with identical time and energy densities?

Compare measurements on the same single preparation at each trial. Determine the optimum when the individually best occupation is kept and a second orthogonal occupation may be chosen freely inside the same aperture.

## Closing criterion

- Positive if a strict gain is proved for every distinct pair in the stated model, with a sharp expression for the optimized second mode, an independent finite check, a matched-marginal example and a quantitative protocol including finite efficiency and an error test.
- Negative if a counterexample in the declared class rules out the strict statement. Classify the obstruction and retain the strongest valid comparison. 
- Keep OPEN for an unconstrained comparison with extra counters, a numerical optimum without a converse, an implicit postselection, an inaccessible mode prescription without a controlled approximation, or an unresolved degeneracy. The [milestone](../../05-meta-and-planning/03-GOAL.md) also requires a dedicated priority audit.

## Starting point

Decision on 2026-12-12. [Phase 002](../phase-002-excess-contrast/FINAL-MEMO.md) left a time-only rival. The new comparison fixes both marginal densities and changes the question from the overlap of one input with two settings to decoding a binary preparation from joint occupation counts. Choose a two-mode benchmark to avoid credit for simply adding a detector. The [literature check](bibliography/) includes the earlier practice of retaining large differences of fermionic correlations.

## Status

CLOSED

**Outcome** For every matched pair in the filled-channel model two occupations can beat all signal-space measurements at fixed positive efficiency.

**PROVED M1–M4.** [The retention criterion](TWO-MODE-SUFFICIENCY.md) gives the exact comparison and the optimum with one individually best counter. **NUMERICAL M18.** The example gains about 0.142 percentage points at 80 percent efficiency. **NO-GO M11.** The gain alone cannot identify exchange. **CONDITIONAL M15.** The [count protocol](CAPTURE.md) needs calibrated coherent capture. No experimental data.

## Reading order

1. [Design and post-analysis decisions](DESIGN.md), [literature register](bibliography/) and [priority audit](bibliography/PRIORITY.md).
2. [Theorem and commutator counterexample](TWO-MODE-SUFFICIENCY.md), using the [001 aperture convention](../phase-001-fermi-leakage/COHERENT-BANDS.md).
3. [Matched pair and rival](ELECTRON-TEST.md), [capture and sampling](CAPTURE.md), [error enclosure](ENCLOSURE.md).
4. [Reproduction](checks/), [outputs](experiments/) and [final memo](FINAL-MEMO.md).

The phase follows [002](../phase-002-excess-contrast/FINAL-MEMO.md). [Paper 01](../../04-papers/01-two-mode-discrimination/) develops the theorem, example and protocol. See the [PDF](../../04-papers/01-two-mode-discrimination/main.pdf).

Discussed in [Paper 04](../../04-papers/04-shared-records/).
