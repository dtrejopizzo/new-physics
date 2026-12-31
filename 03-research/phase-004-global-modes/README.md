# Phase 004 — Global two-mode optimization

## Question

For the phase-003 electron pair at efficiency 4/5, what is the global two-occupation score, is it attained, and does it beat the optimum retaining a best single mode?

## Closing criterion

A positive answer requires a global characterization with matched lower and upper bounds converging under explicit control of the infinite complement, a strict separation from the entire constrained optimum, and resolution of attainment. A negative answer requires the same scope, with proof of equality. In either case characterize an optimizer or prove nonattainment and give a maximizing sequence. Include a quantitative electronic consequence, a rival, limitations and independent checks. A local maximum, a grid alone or comparison only with Figure 1 leaves the question open.

## Starting point

On 2026-12-12 the [second goal](../../05-meta-and-planning/04-GOAL.md) changed the admissible set of [003-1](../../05-meta-and-planning/ROUTES-INDEX.md). Both gates can move, with the same input and two counters. [Paper 01](../../04-papers/01-two-mode-discrimination/main.pdf) gives the exact benchmark in Corollary 3 and a distinct illustrative plane. The [phase 003 record](../phase-003-fermionic-readout/) is frozen as the comparison.

## Status

CLOSED

**Outcome** The global two-mode optimum is attained and strictly beats every pair retaining either individually best mode for the stated electron pair.

**PROVED G1–G5.** A positive first variation excludes both retained choices. The maximizing threshold is attained and computable with controlled error. **NUMERICAL G7.** Success rises from about 66.4869% to 66.8734%. **CONDITIONAL G12.** A matched capture test assumes calibrated coherent transfer. **NO-GO G13.** Success alone cannot exclude the independent-count rival.

## Reading order

Start with the [decision and limitations](FINAL-MEMO.md). Then read the [design](DESIGN.md), [bibliography](bibliography/), [checks](checks/), [experiments](experiments/).

[Global theorem](GLOBAL-THEOREM.md) gives the word reduction, strict comparison and proof of attainment.

[Global bounds](GLOBAL-BOUNDS.md) give a convergent characterization and a global residual inequality. [Spectral check](SPECTRAL-CHECK.md) constructs the gates and encloses both scores. [Electronic test](ELECTRONIC-TEST.md) gives the matched protocol and limits.

## Manuscript

[Paper 02](../../04-papers/02-optimal-capture-modes/) presents the global comparison. Read the [PDF](../../04-papers/02-optimal-capture-modes/main.pdf) with its [priority assessment](bibliography/). It extends the receiver class of Paper 01. The earlier manuscript remains fixed.

Discussed in [Paper 04](../../04-papers/04-shared-records/).
