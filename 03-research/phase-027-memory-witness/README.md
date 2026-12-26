# Phase 027 · A calibrated test for memory beyond spin

## Question

Can a finite sequence of measurements distinguish a memory beyond spin from correlations with the known orbital and detector modes under a calibrated charge and leakage budget?

## Closing criterion

**Positive.** Prove a score bound covering arbitrary correlations in a declared, calibrated external class and give an explicit finite experiment that can separate a higher effective dimension with positive margins. Identify exactly what has been excluded.

**Negative.** Construct operationally identical external simulations for all the allowed tests under the same budget. Name the missing intervention.

**Inconclusive.** Leave OPEN if the bound assumes the intended dimension by discarding possible carriers without a test or an explicit trust boundary, the controls alter the cost, or the experiment needs perfect statistics.

## Starting point

[026](../phase-026-shared-standard/FINAL-MEMO.md) and [internal records](../../02-foundations/INTERNAL-RECORDS.md) isolated the ambiguity. Joint access to a spectator can invalidate a spin-only score even with unchanged spectator statistics. This decision addresses U, C and D of the [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md). A test of operational dimension has no automatic microscopic interpretation.

## Status

CLOSED

**Outcome** A finite calibrated test can reject spin plus the monitored external modes, while any omitted register with matching charges can mimic an internal one.

Opened and closed on 12 December 2026.

## Reading order

1. [Design](DESIGN.md) and [source review](bibliography/PRIORITY.md) with [bibliography index](bibliography/).
2. [Communication cut](CUT.md) and [interleaved decision](TEST.md) for the main experiment.
3. [Orbital calibration](MOTION.md) and [energy reference](CLOCK.md) for the operating assumptions.
4. [Charge windows](CHARGE.md) and [unequal populations](ASYMMETRY.md) for correctly pricing a constrained alternative.
5. [Programs](checks/) and [outputs](experiments/) for the numerical controls.
6. [Decision](FINAL-MEMO.md) and [the interactive comparison](../../05-meta-and-planning/13-ORBITAL.html).

## Findings

**PROVED YD2–YD3 and WM1–WM2, WM4.** A trusted calibration can bound external leakage even for correlated signals. A single delay can mimic an internal record in a test with identical energy densities. **PROVED YH2–YH5.** Maximal correlation of target and total energy determines the optimal ideal pure-reference rejection power.

**PROVED YQ1–YQ3 and YA1–YA4.** A fixed charge population in every encoding and a fixed mean over the ensemble lead to different achievable communication scores. **NUMERICAL YA5.** Nine budget intervals have certified width below 0.003. **CONDITIONAL YT2.** The proposed decision separates a specified third-level model with measured inputs still required.
