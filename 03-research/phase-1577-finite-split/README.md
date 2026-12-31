# Finite split risk
## Question
Can a hard query budget retain near-full disk precision at 100000 supplied shots when the split bath law is unknown?
## Starting point
[1576](../phase-1576-disk-efficiency/FINAL-MEMO.md) gives only first-order risk with uniform split words.
## Closing criterion
Prove a finite risk sandwich and budget under explicit background variation, or identify a loss of identifiability. Compare against a complete-record lower bound.
## Status
CLOSED

**Outcome** A 338000-probe cap on 100000 split slots gives disk risk at most .109188 under exogenous split-word drift.

## Reading order
[Design](DESIGN.md), [coverage](bibliography/). [Proof](FINAL-MEMO.md), [checks](checks/), [output](experiments/).
