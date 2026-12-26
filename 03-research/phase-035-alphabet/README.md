# Phase 035 · Minimum reporting alphabet

## Question

What is the smallest output alphabet that preserves .08 single-shot visibility for both pairs with the same coherent controls, separate rejection and calibrated raw error allowance?

## Closing criterion

Close positively at the smallest certified alphabet with one common code and normalized continuous samplers plus a proof excluding every smaller admissible alphabet. A negative answer requires proof that no code within the complete record budget can meet the target under the stated calibration convention. A bracket, a single failed table, an uncertified optimizer or sampled target directions alone leaves this phase open. Give a finite discriminating electronic test, stated resource accounting and limits.

## Starting point

13 December 2026. The trigger of [034-25](../../05-meta-and-planning/ROUTES-INDEX.md) holds. The bottleneck is now a variable classical interface, with the same physical LF4 device and state domain. [Phase 034](../phase-034-full-record/FINAL-MEMO.md) shows feasibility at the full alphabet. [Phase 033](../phase-033-single-shot/FINAL-MEMO.md) rules out the old table at the requested visibility. [Phase 032](../phase-032-three-packets/FINAL-MEMO.md) supplies a reconstruction lower bound.

## Status

CLOSED

**Outcome** Ten messages including rejection are necessary and sufficient for .08 visibility with the same encoder fixed before the request and calibration drift.

## Current decision

**CONDITIONAL ALR5.** Ten messages are minimal from .08 through 1/12, with known recalibration. The table precedes both the request and drift. This strengthens the earlier ALB1 interval. Four transmitted bits suffice. The minimum for ideal calibration alone at .08 remains unresolved.

| Total messages including rejection | Guaranteed common visibility | Ceiling on any guarantee |
|---|---:|---:|
| At most 8 | 0 | 0 by QM2 |
| 9 | 1/14 by ALN2 | At most 1/12.500001 by ALR3 |
| 10 | 1/12 by ALT6 | No sharp ceiling obtained |

**OPEN.** If the requested pair is known before compression, do nine messages suffice for each pair separately at .08 with the same calibration guarantee?

## Reading order

Start with the [design](DESIGN.md) and [sources](bibliography/). Follow the arguments below with the [checks](checks/) and [receipts](experiments/). Original work on the three-packet comparison.

1. [A ceiling for any nine reports](LOWER.md)
2. [Ten-message construction and calibration proof](ASSIGNMENT.md)
3. [Direction and tail certificates](SPECTRA.md)
4. [Finite experimental control](TRIAL.md)
5. [Independent nine-message lower guarantee](NINE.md) and [its replay](checks/NINE-AUDIT.md)
6. [Full inverse constraint and sign test](ORIENTATION.md)
7. [Binary replacements and the decisive trace contradiction](ROBUST.md)
8. [Final memo](FINAL-MEMO.md)
