# Phase 028 · An orbital test that ignores internal labels

## Question

Can an energy-conserving electronic circuit test the traveling orbital with a positive certified rejection probability for wrong modes while remaining insensitive to every internal label?

## Closing criterion

**Positive.** Specify the resources, dynamics, readout and calibration statistic of a conserving circuit with a strictly positive uniform separation between the target and orthogonal orbitals on a declared band, for an arbitrary spectator. Include a quantitative finite error budget, its meaning for the three-message decision and a control that could fail. Separate any ideal scattering limit from a finite physical implementation.

**Negative.** Prove an obstruction covering the entire declared passive class, with equal resources for the target and alternative and a concrete hidden-label counterexample. Identify the required change of interaction or control. A no-go for a restricted class does not exclude a different implementation.

**Inconclusive.** Keep OPEN if only a finite grid, uncontrolled device approximation, unknown normalization or a comparison that measures a presumed internal basis is available, with no class-wide obstruction.

## Starting point

The [027 decision](../phase-027-memory-witness/FINAL-MEMO.md) calls for a test of orbital error that leaves every internal label alone. The decision addresses U, C and D in the [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md). It reopens 027-15, 027-17, 027-18 and 027-21 under explicit circuit restrictions.

## Status

CLOSED

**Outcome** Passive references have a sharp label cost, and a finite two-guide interaction gives a one-sided orbital test and two conditional reconstructions.

Opened and closed on 12 December 2026.

## Reading order

1. [Design](DESIGN.md), [bibliography](bibliography/), [passive sources](bibliography/PRIORITY.md) and [interacting guides](bibliography/GUIDES.md).
2. [Hidden labels](PASSIVE.md) and [the finite alphabet](KNOWN.md).
3. [Continuum barrier and truncation failure](RANGE.md).
4. [Collision and readout](COLLISION.md), [finite-length proof](LENGTH.md) and [prospective trial](TRIAL.md).
5. [Four-report recovery](RECOVERY.md), [programs](checks/), [outputs](experiments/) and [decision](FINAL-MEMO.md).

## Findings

**PROVED GD2, GK2–GK4, GL2–GL3, GL5–GL6.** [Phase 028](../../03-research/phase-028-orbital-readout/FINAL-MEMO.md) gives a sharp passive cost at zero false rejection. With no false rejections, testing all d known internal labels for positive uniform power requires at least d reference electrons as a hard cap. At that cap the best uniform power is 1/(d+1). A [two-guide collision](../../03-research/phase-028-orbital-readout/COLLISION.md) with one independent reference detects at least one quarter of orbital leakage for arbitrary spectator labels. The [finite bound](../../03-research/phase-028-orbital-readout/LENGTH.md) controls false rejection on the prescribed packet. It assumes asymptotic collection.

**PROVED GX2–GX3.** [Four reports](../../03-research/phase-028-orbital-readout/RECOVERY.md) suffice to reconstruct the orbital state on each of two specified spans, one formed by time delay and the other by spatial translation. The continuum interpretation assumes a calibrated energy-preserving interface. **NUMERICAL GT3 and GX4.** A much shorter 81-site model gives estimates without a certified remainder. [Explore the four-report inversion](../../05-meta-and-planning/14-RECOVERY.html).
