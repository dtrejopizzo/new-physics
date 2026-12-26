# Phase 011 · Temporal aperture

## Question

Does a finite detection aperture select a rotor energy observable, and which boundary, loss and scaling assumptions give a controlled limit on the line?

## Closing criterion

A positive answer needs uniqueness from the aperture, with an actual detection map, loss and controlled contraction. A negative answer needs inequivalent normalized measurements with comparable access to the same inputs. In that case identify sufficient extra calibration, distinguish two losses and give an explicit large-window test including a failure regime. If only formal commutators, unmatched resources or uncontrolled limits are available, leave the question OPEN.

## Starting point

Decision on 2026-12-12. [Phase 010](../phase-010-oriented-calibration/FINAL-MEMO.md) started from a given record. The E1 implication from physical support to observable algebra in the [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md) is now decisive. [Phase 001](../phase-001-fermi-leakage/) separates compression from truncation. [Phase 005](../phase-005-detector-response/) supplies a causal capture model. This phase investigates the selection of a measurement, distinct from the two-counter discrimination task.

## Status

CLOSED

**Outcome** The aperture alone leaves the energy record undetermined, and the minimum noise erasing this ambiguity depends on the calibrated class and the packet duration.

**PROVED TA5–TA10, TA14.** The full response function controls exact equivalence and the large-aperture limit. **NUMERICAL ET3.** A matched electronic cell gives a predicted excess difference of 0.03945418. **OPEN.** Realizing a joint record is a distinct task.

## What can the detector distinguish?

The following probes have different targets. Their numbers cannot be added or read as a single success probability.

| Target | Input and comparison | Conclusion |
|---|---|---|
| Which analyzer was used? | Interior smooth pulse, exact energy labels | **NO-GO TA3** for identification from moments. Perfect separation of one fixed grid and the line by the residue. |
| How much noise makes every analyzer in a class indistinguishable? | Every supported pulse with duration at most w, independent additive response | **PROVED TA14**. At $w/T=1/3$ both classes require standard deviation $3h/(4T)$. At $1/4$ the twist class admits strictly less than $2h/(3T)$. |
| How much charge is captured? | One projected electron and sea, 100 ps, 50 GHz fixed versus a 45–55 GHz uniform scan, common pole 60 GHz | **NUMERICAL ET3**. Expected excess is 39.9972% versus 36.0518%. These frequencies label energy divided by h except for the separately priced pole. |

For the existing sign-identification probability with two counters, read [phase 004](../phase-004-global-modes/FINAL-MEMO.md) and its [response test](../phase-005-detector-response/FINAL-MEMO.md). It uses different incident states and a different loss.

## Reading order

1. [Design and dated scope refinements](DESIGN.md), then [source reviews](bibliography/).
2. [Boundary conditions and calibration](BOUNDARIES.md), [circular loss](CIRCULAR-LOSS.md).
3. [Exact erasure](EXACT-RESOLUTION.md), [arithmetic refinement](TWIST-PRICE.md), [large-window contraction](CONTRACTION.md).
4. [Electronic cell](ELECTRON-TEST.md), [checks](checks/) and [receipts](experiments/).
5. [Final decision and remaining dependency](FINAL-MEMO.md).
