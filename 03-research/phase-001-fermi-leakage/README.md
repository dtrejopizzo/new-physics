# Phase 001 — Fermi leakage through a finite aperture

## Question

When does a positive rotor band uniformly suppress filled-sea overlap for finite gates with controlled endpoint smoothness?

Fix a positive integer N, a width W of consecutive modes starting at N, and an endpoint order p with 0 ≤ p < W. For normalized gates in this band whose first p endpoint traces vanish, classify when the supremum of the negative continuous frequency weight tends to zero as N tends to infinity. Allow W and p to vary. The diagnostic is uniform validity of discarding filled modes on this specific band.

## Closing criterion

- Positive closure of the classification requires a necessary and sufficient criterion in N, W, p, with explicit upper bounds and matching nonvanishing witnesses whenever the criterion fails. Treat varying smoothness, including p close to W, and give the physical scale of each witness.
- Negative closure of the proposed scaling rule in [DESIGN](DESIGN.md) requires a rigorous countersequence, certified on the actual gate class, and a statement of which direction fails and which regimes survive.
- Keep OPEN for fixed-order results alone, a pointwise argument, numerical indications, an unbounded-energy artifact passed off as a finite-resource test, or unresolved uniformity.

## Starting point

Decision on 2026-12-12. Open 001 at the intersection of E1 and E2 of the [brief](../../01-context/RESEARCH-BRIEF.md). The [route register](../../05-meta-and-planning/ROUTES-INDEX.md) was empty. No earlier phase or experimental input. A failure here would limit the use of a unilateral rotor before optimizing a detector or asserting an electron-specific uncertainty principle. The task concerns a detection mode during an aperture, without a model for arrival at a surface.

## Status

CLOSED

The initial status on 2026-12-12 was OPEN. The variable-order test met the closing criterion on the same date.

**Outcome** Uniform suppression holds exactly when W/[N(p+1)²] tends to zero in the ideal aperture model.

## Results

- **NO-GO H0** — The high carrier fails even with zero endpoint values and bounded energy second moment.
- **PROVED H1 and H2** — Fixed and variable endpoint orders obey the classification in the outcome.
- **NUMERICAL N1** — The finite coefficient, Fourier and weight checks pass at their stated settings.
- **OPEN P1** — A bound specific to a physical fermionic instrument has yet to be established. The next dependency is E2b. No earlier or later phase is assumed.

## Reading order

[Design](DESIGN.md), [literature](bibliography/), [carrier counterexample](COHERENT-BANDS.md), [uniform proof](UNIFORM-THRESHOLD.md), [checks](checks/), [experiments](experiments/), [final memo](FINAL-MEMO.md). No associated paper.
