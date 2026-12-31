# Post-training response drift

## Question

Can the finite comparison survive arbitrarily fast exogenous changes if only the two aggregate character vectors stay aligned?

## Closing criterion

Prove a sufficient aggregate drift budget and attack a modulus-only substitute, or show the risk bounds overlap.

## Starting point

AMK1–3 and BI1.

## Status

CLOSED

**Outcome** Exogenous within-window drift allows risk below 0.00085 with aggregate alignment, but a phase step defeats fixed compensation.

## Reading order

[Design](DESIGN.md), [sources](bibliography/), [proof](FINAL-MEMO.md), [checks](checks/), [experiments](experiments/).
